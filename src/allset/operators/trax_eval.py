# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's Trax clip evaluation for the kit's clips (operators/trax_clips.py).

Blender's NLA makes a later strip replace (or add its whole value to) the ones below it. Maya's clip scheduler works
per channel with *relative* and *absolute* clip offsets, which the NLA can't express, so the kit evaluates the clips
itself and keeps the result on one generated NLA track per object (``Trax Result``, a hidden action
``.TraxResult.<object>``: a key per frame and at each clip boundary, with the result's own tangents), right above the clip tracks and below the animation layer
tracks. The clip strips stay the editable data (Trax Editor / NLA editor); the result is rebuilt whenever they or
their source keys change (after each shim command, before each frame change and on depsgraph updates; a cheap
signature check decides).

Maya 2027.3's rules, measured through ``getAttr -time`` in mayapy (public cmds only):

- Channels: translate, scale and other numeric channels are relative by default, rotations and boolean / integer
  channels absolute (Maya's docs: ``-defaultAbsolute``, the default at clip creation, and ``-rotationsAbsolute``:
  rotations absolute, the rest relative). ``clipSchedule -allAbsolute`` / ``-allRelative`` change that per clip.
- A clip with weight w gives ``c(s) + w * (c(t) - c(s))`` (``c(s)`` = its value at its source start); a relative clip
  that follows other clips only adds its delta ``w * (c(t) - c(s))``.
- Clips sorted by start form chains: the first clip and every absolute clip start a chain; a relative clip joins the
  chain of the clip that started before it. A chain is live while one of its clips plays (from the start of its
  pre-cycles to the end of its post-cycles plus hold, ends included); a live chain gives the sum of its clips (an
  ended clip holds its last value, one not started yet gives 0). Live chains add up. With no live chain the chain
  that ended last holds; before every clip the first clip's start value holds.
- Cycles: a relative channel carries ``k * (c(end) - c(start))`` on cycle k (pre-cycles negative), an absolute one
  repeats. Hold keeps the clip's last value for ``hold`` frames as if it still played.
- Maya quirk kept: on the exact end frame of a relative clip, while a clip of its chain that started before it still
  plays, the ending clip gives 0 (the next frame has its held delta again).
- Blend (Create Blend, ``clipSchedule -blend``): over the overlap the upper clip fades in (or out) linearly: the
  result is ``(1 - b) * without + b * with`` it.

Known differences: between keys the result is the cubic through the two keys' values and slopes (exact on whole
frames, within ~1e-5 between them on smooth clips); a jump at a clip boundary takes 0.02 frame; a boolean channel
(visibility) is summed in Blender's inverted ``hide_viewport`` space.
"""

import math
import zlib

import bpy
from bpy.app.handlers import persistent

from .. import compat

ATTRS = "allset_trax_clip_attrs"        # scene: {clip instance: {"weight", "hold", "pre", "offset", ...}}
RESULT = "allset_trax_result"           # action mark: the generated result of this object
TRACK_NAME = "Trax Result"
EPS = 1e-6
OFFSETS = ("", "allAbsolute", "allRelative", "defaultAbsolute", "rotationsAbsolute")
DEFAULTS = {"weight": 1.0, "hold": 0.0, "pre": 0.0, "offset": "", "weightStyle": 0, "blendWith": "",
            "offsetXform": None}     # offsetXform: Match Clips' offset (16 floats, Maya row major; trax_match)

_SIGS = {}          # object pointer -> signature of the clips the result was built from
_BUSY = [False]


def _tc():
    from . import trax_clips
    return trax_clips


# --- per-clip Maya attributes --------------------------------------------------------------------------------------

def attrs(scene, name):
    rec = dict(DEFAULTS)
    data = scene.get(ATTRS)
    if data is not None and name in data:
        stored = data[name]
        for k in DEFAULTS:
            if k in stored:
                rec[k] = list(stored[k]) if k == "offsetXform" else stored[k]
    return rec


def set_attr(scene, name, key, value):
    data = {k: dict(v) for k, v in (scene.get(ATTRS) or {}).items()}
    data.setdefault(name, {})[key] = value
    scene[ATTRS] = data


def rename(scene, old, new):
    data = {k: dict(v) for k, v in (scene.get(ATTRS) or {}).items()}
    if old in data:
        data[new] = data.pop(old)
        scene[ATTRS] = data


def _is_rotation(path):
    return path.rsplit(".", 1)[-1].startswith("rotation_")


def _discrete(ob, path, index):
    try:
        v = ob.path_resolve(path)
    except (ValueError, AttributeError, TypeError):
        return False
    if not isinstance(v, (bool, int, float)):
        try:
            v = v[index]
        except (IndexError, TypeError, KeyError):
            return False
    return isinstance(v, (bool, int)) and not isinstance(v, float)


def absolute(ob, path, index, offset=""):
    """Is this channel absolute in a clip with offset mode ``offset`` (Maya's defaults: rotations and boolean /
    integer channels)?"""
    if offset == "allAbsolute":
        return True
    if offset == "allRelative":
        return False
    # defaultAbsolute (Maya's default for new clips) / rotationsAbsolute: rotations absolute, the rest relative;
    # boolean / integer channels (visibility) measured absolute
    return _is_rotation(path) or _discrete(ob, path, index)


# --- the clips of one object --------------------------------------------------------------------------------------

class _Clip:
    __slots__ = ("st", "fc", "order", "s0", "ss", "se", "scale", "post", "core_end", "rs", "re", "w", "absolute",
                 "c_s", "c_e", "warp", "blend_with", "xf", "ob", "chan", "pose", "morder")


def _clips(ob, scene, path, index, ev):
    """The enabled clips of ``ob`` that animate (path, index), sorted by start (then track)."""
    tc = _tc()
    out = []
    for ti, tr in enumerate(tc.clip_tracks(ob)):
        if tr.mute:
            continue
        for st in tr.strips:
            if st.mute or st.action is None:
                continue
            fc = next((f for f in compat.action_fcurves(st.action, st.action_slot)
                       if f.data_path == path and f.array_index == index and not f.mute), None)
            if fc is None:
                continue
            a = attrs(scene, st.name)
            c = _Clip()
            c.st, c.fc = st, fc
            c.s0 = st.frame_start
            c.ss, c.se = st.action_frame_start, st.action_frame_end
            c.scale = st.scale if st.scale > EPS else 1.0
            c.post = max(st.repeat - 1.0, 0.0)
            c.core_end = st.frame_end
            dur = max(c.se - c.ss, 0.0) * c.scale
            c.rs = c.s0 - max(float(a["pre"]), 0.0) * dur
            c.re = c.core_end + max(float(a["hold"]), 0.0)
            c.w = float(a["weight"])
            c.absolute = absolute(ob, path, index, a["offset"])
            c.c_s, c.c_e = ev(fc, c.ss), ev(fc, c.se)
            c.warp = st.fcurves.find("strip_time") if st.use_animated_time else None
            c.blend_with = str(a["blendWith"])
            c.order = (c.rs, ti, c.s0)
            c.xf = None
            if a["offsetXform"] and path in (_tm().LOC, _tm().ROT) and is_offset_object(scene, ob) \
                    and not _tm().is_identity(a["offsetXform"]):
                c.xf, c.ob, c.chan = a["offsetXform"], ob, (path, index)
                c.morder = _tm().maya_order(ob)
                c.pose = {(f.data_path, f.array_index): f for f in compat.action_fcurves(st.action, st.action_slot)
                          if f.data_path in (_tm().LOC, _tm().ROT) and not f.mute}
                c.c_s, c.c_e = _raw(c, c.ss, ev), _raw(c, c.se, ev)
            out.append(c)
    out.sort(key=lambda c: c.order)
    return out


def _tm():
    from . import trax_match
    return trax_match


def is_offset_object(scene, ob):
    """Is ``ob`` a character's clip ghost root (Maya's offset object, Set Clip Ghost Root)?"""
    from ..command_line import cmds_trax_ops
    return ob.name in set((scene.get(cmds_trax_ops.ROOT) or {}).values())


def pose_at(c, s, ev):
    """The offset object's pose (Maya translate, rotate degrees) the clip gives at action time ``s``."""
    vals = {}
    for path in (_tm().LOC, _tm().ROT):
        cur = getattr(c.ob, path)
        vals[path] = [ev(c.pose[(path, i)], s) if (path, i) in c.pose else cur[i] for i in range(3)]
    return _tm().to_maya_pose(vals[_tm().LOC], vals[_tm().ROT])


def _raw(c, s, ev):
    """The clip's curve value at action time ``s``, with its Match Clips offset when it has one."""
    if c.xf is None:
        return ev(c.fc, s)
    t, r = _tm().apply(*pose_at(c, s, ev), c.xf, c.morder)
    loc, rot = _tm().from_maya_pose(t, r)
    path, index = c.chan
    return (loc if path == _tm().LOC else rot)[index]


def _value(c, t, ev):
    """The clip's own value at scene time ``t`` (``t`` inside its range)."""
    if c.warp is not None:
        return _raw(c, c.warp.evaluate(min(max(t, c.s0), c.core_end)), ev)
    span = c.se - c.ss
    if span <= EPS:
        return c.c_s
    u = (min(t, c.core_end) - c.s0) / c.scale
    k = math.floor(u / span + EPS)
    r = u - k * span
    if abs(r) < EPS * span:
        r = 0.0
    if r == 0.0 and k > 0 and u > 0:
        k -= 1
        r = span
    raw = _raw(c, c.ss + r, ev)
    return raw if c.absolute else raw + k * (c.c_e - c.c_s)


def _chains(clips):
    out = []
    for c in clips:
        if c.absolute or not out:
            out.append([c])
        else:
            out[-1].append(c)
    return out


def _live(c, t):
    return c.rs - EPS <= t <= c.re + EPS


def _chain_value(chain, t, ev, plain=()):
    total = 0.0
    for i, c in enumerate(chain):
        root = i == 0
        if t < c.rs - EPS:
            if root:        # before every clip: the first clip's value at its (pre-cycle) start holds
                total += c.c_s + c.w * (_value(c, c.rs, ev) - c.c_s)
            continue
        if not root and c not in plain and abs(t - c.re) <= EPS and any(_live(p, t) and t < p.re - EPS for p in chain[:i]):
            continue        # Maya: a relative clip gives nothing on its end frame while an earlier one plays
        v = _value(c, min(t, c.re), ev)
        d = c.w * (v - c.c_s)
        total += c.c_s + d if root else d
    return total


def _schedule(clips, t, ev, plain=()):
    if not clips:
        return None
    chains = _chains(clips)
    live = [ch for ch in chains if any(_live(c, t) for c in ch)]
    if live:
        return sum(_chain_value(ch, t, ev, plain) for ch in live)
    ended = [(max(c.re for c in ch), n, ch) for n, ch in enumerate(chains) if max(c.re for c in ch) < t]
    if ended:
        return _chain_value(max(ended, key=lambda e: (e[0], e[1]))[2], t, ev, plain)
    return _chain_value(chains[0], t, ev, plain)


def _blend_weight(c, t):
    st = c.st
    w = 1.0
    if st.blend_in > 0 and st.frame_start <= t < st.frame_start + st.blend_in:
        w = (t - st.frame_start) / st.blend_in
    if st.blend_out > 0 and st.frame_end - st.blend_out < t <= st.frame_end:
        w = min(w, (st.frame_end - t) / st.blend_out)
    return max(0.0, min(1.0, w))


def _plain(fc, t):
    return fc.evaluate(t)


def evaluate_clips(clips, t, ev=None):
    ev = ev or _plain
    value = _schedule(clips, t, ev)
    if value is None:
        return None
    for c in clips:
        if not c.blend_with:
            continue
        b = _blend_weight(c, t)
        st = c.st
        if not (st.frame_start <= t <= st.frame_end) or (st.blend_in <= 0 and st.blend_out <= 0):
            continue
        # Maya's animBlendInOut: (1 - b) * the result without the upper clip + b * the result with it, where an
        # absolute upper clip takes the lower clip's place (a relative one adds its change)
        lower = [x for x in clips if x.st.name == c.blend_with]
        without = _schedule([x for x in clips if x is not c], t, ev)
        with_ = _schedule([x for x in clips if not (c.absolute and x in lower)], t, ev, plain=(c,))
        if without is None:
            without = 0.0
        if with_ is None:
            with_ = 0.0
        value = without + b * (with_ - without)
    return value


def evaluate(ob, path, index, t, ev=None, scene=None):
    """Maya's clip result of one channel of ``ob`` at time ``t``, or None when no enabled clip animates it."""
    ev = ev or _plain
    return evaluate_clips(_clips(ob, scene or bpy.context.scene, path, index, ev), t, ev)


def channels(ob):
    """[(path, index)] the object's clip sources animate (first seen order)."""
    out = []
    for tr in _tc().clip_tracks(ob):
        for st in tr.strips:
            if st.action is None:
                continue
            for fc in compat.action_fcurves(st.action, st.action_slot):
                k = (fc.data_path, fc.array_index)
                if k not in out:
                    out.append(k)
    return out


# --- the generated result track -------------------------------------------------------------------------------------

def _result_tracks(ob):
    ad = ob.animation_data
    if ad is None:
        return []
    return [tr for tr in ad.nla_tracks if tr.name.startswith(TRACK_NAME)
            and all(st.action is not None and st.action.get(RESULT) for st in tr.strips)]


def is_result_track(tr):
    return tr.name.startswith(TRACK_NAME) and bool(tr.strips) and all(
        st.action is not None and st.action.get(RESULT) for st in tr.strips)


def _drop_result(ob):
    ad = ob.animation_data
    for tr in _result_tracks(ob):
        acts = [st.action for st in tr.strips]
        ad.nla_tracks.remove(tr)
        for act in acts:
            if act is not None and act.users == 0:
                bpy.data.actions.remove(act)


GAP = 0.02          # keys this close around a clip boundary hold a jump there (Blender merges keys < 0.01 apart)
H = 1e-3            # finite-difference step for the key tangents


def _sample_times(clips_by_channel):
    """Whole frames over the clips' span (one more each side), plus each clip boundary and a key just before and
    after it (a jump at a clip start or end stays within GAP)."""
    lo, hi, edges = None, None, set()
    for clips in clips_by_channel:
        for c in clips:
            edges.update((c.rs, c.re, c.s0, c.core_end))
            st = c.st
            if st.blend_in > 0:
                edges.add(st.frame_start + st.blend_in)
            if st.blend_out > 0:
                edges.add(st.frame_end - st.blend_out)
            lo = c.rs if lo is None else min(lo, c.rs)
            hi = c.re if hi is None else max(hi, c.re)
    if lo is None:
        return []
    times = [float(f) for f in range(int(math.floor(lo)) - 1, int(math.ceil(hi)) + 2)]
    for e in edges:
        times += [e - GAP, e, e + GAP]
    out = []
    for t in sorted(times):
        if not out or t - out[-1] > GAP / 2:
            out.append(t)
        elif abs(t - round(t)) < EPS:
            out[-1] = t         # keep the whole frame
    return out


def _slopes(clips, t):
    """(left, right) derivative of the clip result at ``t`` (one-sided, second order)."""
    v0 = evaluate_clips(clips, t)
    left = (3 * v0 - 4 * evaluate_clips(clips, t - H) + evaluate_clips(clips, t - 2 * H)) / (2 * H)
    right = (-3 * v0 + 4 * evaluate_clips(clips, t + H) - evaluate_clips(clips, t + 2 * H)) / (2 * H)
    return v0, left, right


def _write_curve(fc, clips, times, step):
    """Keys at ``times``: Bezier with the result's own tangents (exact cubic Hermite in time between keys), or
    constant for a boolean / integer channel."""
    n = len(times)
    fc.keyframe_points.add(n)
    co, hl, hr = [], [], []
    for i, t in enumerate(times):
        if step:
            v, dl, dr = evaluate_clips(clips, t), 0.0, 0.0
        else:
            v, dl, dr = _slopes(clips, t)
        gl = (t - times[i - 1]) / 3.0 if i else 1.0 / 3.0
        gr = (times[i + 1] - t) / 3.0 if i + 1 < n else 1.0 / 3.0
        co += (t, v)
        hl += (t - gl, v - dl * gl)
        hr += (t + gr, v + dr * gr)
    pts = fc.keyframe_points
    pts.foreach_set("co", co)
    pts.foreach_set("interpolation", [0 if step else 2] * n)        # CONSTANT / BEZIER
    pts.foreach_set("handle_left_type", [0] * n)                     # FREE
    pts.foreach_set("handle_right_type", [0] * n)
    pts.foreach_set("handle_left", hl)
    pts.foreach_set("handle_right", hr)
    fc.extrapolation = 'CONSTANT'
    fc.update()


def rebuild(ob, scene=None):
    """Write the object's Maya clip result into its result track (or drop the track when it has no clips)."""
    scene = scene or bpy.context.scene
    tc = _tc()
    tracks = tc.clip_tracks(ob)
    chans = channels(ob) if tracks else []
    data = []
    for path, index in chans:
        clips = _clips(ob, scene, path, index, _plain)
        if clips:
            data.append((path, index, clips))
    _drop_result(ob)
    if not data:
        return False
    times = _sample_times([d[2] for d in data])
    now = scene.frame_current + scene.frame_subframe       # exact at a sub-frame current time too (Match Clips
    if times and times[0] < now < times[-1] and all(abs(now - t) > GAP / 2 for t in times):    # ends at one)
        times = sorted(times + [now])
    act = bpy.data.actions.new(".TraxResult." + ob.name)
    act[RESULT] = 1
    act.use_frame_range = True
    act.frame_start, act.frame_end = times[0], times[-1]
    slot = act.slots.new(id_type='OBJECT', name=ob.name)
    bag = act.layers.new("Layer").strips.new(type='KEYFRAME').channelbag(slot, ensure=True)
    for path, index, clips in data:
        fc = bag.fcurves.new(path, index=index)
        _write_curve(fc, clips, times, _discrete(ob, path, index))
    ad = ob.animation_data
    tr = ad.nla_tracks.new(prev=tracks[-1])
    tr.name = TRACK_NAME
    st = tr.strips.new(TRACK_NAME, int(math.floor(times[0])), act)
    st.action_slot = slot
    st.action_frame_start, st.action_frame_end = times[0], times[-1]
    st.frame_start_ui = times[0]
    st.blend_type = 'REPLACE'
    st.extrapolation = 'HOLD'
    st.use_auto_blend = False
    st.blend_in = st.blend_out = 0.0
    st.select = False
    ob.update_tag(refresh={'TIME'})
    return True


# --- keeping the result current ---------------------------------------------------------------------------------------

def _curve_sig(fc):
    n = len(fc.keyframe_points)
    co = [0.0] * (n * 2)
    hl = [0.0] * (n * 2)
    hr = [0.0] * (n * 2)
    ip = [0] * n
    if n:
        fc.keyframe_points.foreach_get("co", co)
        fc.keyframe_points.foreach_get("handle_left", hl)
        fc.keyframe_points.foreach_get("handle_right", hr)
        fc.keyframe_points.foreach_get("interpolation", ip)
    mods = tuple((m.type, m.mute) for m in fc.modifiers)
    return (fc.data_path, fc.array_index, fc.mute, fc.extrapolation, tuple(co), tuple(hl), tuple(hr), tuple(ip), mods)


def signature(ob, scene, light=False):
    """A hash of everything the object's result is built from (``light``: the clip strips only, not their keys)."""
    tc = _tc()
    tracks = tc.clip_tracks(ob)
    if not tracks:
        return None
    parts = [ob.name]
    acts = {}
    for tr in tracks:
        parts.append(("T", tr.name, tr.mute))
        for st in tr.strips:
            warp = st.fcurves.find("strip_time") if st.use_animated_time else None
            parts.append((st.name, st.frame_start, st.frame_end, st.action_frame_start, st.action_frame_end,
                          st.scale, st.repeat, st.mute, st.blend_in, st.blend_out,
                          st.action.name if st.action else "", getattr(st.action_slot, "identifier", ""),
                          tuple(sorted(attrs(scene, st.name).items())),
                          _curve_sig(warp) if warp is not None else None))
            if st.action is not None:
                acts[st.action.name] = st.action
    if not light:
        for name in sorted(acts):
            for fc in compat.action_fcurves(acts[name]):
                parts.append(_curve_sig(fc))
    # the result track must sit right above the clip tracks
    parts.append(("R", tuple(tr.name for tr in ob.animation_data.nla_tracks)))
    return zlib.crc32(repr(parts).encode())


def any_clips():
    """Does the file hold a clip source?"""
    return any(a.get("allset_clip_source") for a in bpy.data.actions)


def _candidates(scene, objects=None):
    if objects is not None:
        return list(objects)
    return [ob for ob in scene.objects if ob.animation_data is not None and len(ob.animation_data.nla_tracks)]


def refresh(scene=None, force=False, objects=None, light=False, before_write=None):
    """Rebuild the result of the objects (default: every object with NLA tracks) whose clips changed; returns the
    objects rebuilt. ``light``: compare the strips only (a frame change; key edits come with a depsgraph update)."""
    if _BUSY[0]:
        return []
    scene = scene or bpy.context.scene
    done = []
    _BUSY[0] = True
    try:
        for ob in _candidates(scene, objects):
            key = ob.as_pointer()
            if ob.animation_data is None:
                _SIGS.pop(key, None)
                continue
            sig = signature(ob, scene, light)
            if sig is None:
                if _result_tracks(ob):
                    if before_write:
                        before_write()
                    _drop_result(ob)
                    done.append(ob)
                _SIGS.pop(key, None)
                continue
            old = _SIGS.get(key)
            if not force and old is not None and old[1 if light else 0] == sig and _placed(ob):
                continue
            if before_write:
                before_write()
            rebuild(ob, scene)
            _SIGS[key] = (signature(ob, scene), signature(ob, scene, True))
            done.append(ob)
    finally:
        _BUSY[0] = False
    return done


def _placed(ob):
    """The result track exists right above the object's last clip track."""
    tc = _tc()
    tracks = list(ob.animation_data.nla_tracks)
    clips = tc.clip_tracks(ob)
    res = _result_tracks(ob)
    if not clips:
        return not res
    if len(res) != 1:
        return False
    return tracks.index(res[0]) == tracks.index(clips[-1]) + 1


def _cleanup(scene, before_write=None):
    """No clip source left: drop the result tracks still built (the last clip was deleted)."""
    if _SIGS:
        refresh(scene, before_write=before_write)
        _SIGS.clear()


@persistent
def _on_frame(scene, *_args):
    if any_clips():
        refresh(scene, light=True)
    else:
        _cleanup(scene)


@persistent
def _on_depsgraph(scene, depsgraph):
    """Rebuild the results of the objects (or clip sources) this update touched; a reporter
    (``update_summary.wrote()`` before writing)."""
    if not (depsgraph.id_type_updated('OBJECT') or depsgraph.id_type_updated('ACTION')):
        return
    from .. import update_summary
    if not any_clips():
        _cleanup(scene, update_summary.wrote)
        return
    obs, acts = [], set()
    for upd in update_summary.updates(depsgraph, _on_depsgraph):
        idb = upd.id
        if isinstance(idb, bpy.types.Object):
            ob = bpy.data.objects.get(idb.name)
            if ob is not None and ob.animation_data is not None and len(ob.animation_data.nla_tracks) \
                    and ob not in obs:
                obs.append(ob)
        elif isinstance(idb, bpy.types.Action):
            acts.add(idb.name)
    if acts:
        for ob in _candidates(scene):
            if ob not in obs and any(st.action is not None and st.action.name in acts
                                     for tr in ob.animation_data.nla_tracks for st in tr.strips):
                obs.append(ob)
    if obs:
        refresh(scene, objects=obs, before_write=update_summary.wrote)


@persistent
def _on_load(*_args):
    _SIGS.clear()


def after_command(_name=None, _kwargs=None):
    """Shim hook: rebuild after each top-level command and let the scene see the new result."""
    if not any_clips():
        if _SIGS:
            _cleanup(bpy.context.scene)
            bpy.context.view_layer.update()
        return
    if refresh():
        try:
            bpy.context.view_layer.update()
        except (AttributeError, RuntimeError):
            pass


def register_handlers():
    for lst, fn in ((bpy.app.handlers.frame_change_pre, _on_frame),
                    (bpy.app.handlers.depsgraph_update_post, _on_depsgraph),
                    (bpy.app.handlers.load_post, _on_load)):
        if fn not in lst:
            lst.append(fn)


def unregister_handlers():
    for lst, fn in ((bpy.app.handlers.frame_change_pre, _on_frame),
                    (bpy.app.handlers.depsgraph_update_post, _on_depsgraph),
                    (bpy.app.handlers.load_post, _on_load)):
        if fn in lst:
            lst.remove(fn)
