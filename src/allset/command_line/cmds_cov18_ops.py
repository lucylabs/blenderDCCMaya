# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity coverage batch 18 (parity scenarios 2900-2922; values from Maya 2027.3): the
Graph Editor, Dope Sheet and Trax Editor menu commands.

- Keys > Remove Key > Ripple Delete (``pythonRunTimeCommand animcurve_tools.cmd.grapheditor.rippledelete 0``, the
  Dope Sheet's ``...dopesheet.rippledelete``): the picked time range runs from the earliest to the latest selected
  key of all curves; on every curve with selected keys the keys in that range go, the later keys move back by its
  length, and two keys close the gap: one at the range start with the curve's value just before it, one a Maya tick
  later (1/141120000 s; the next float frame in Blender) with the value at the range end (selected when the curve's
  key there was). A zero-length range keeps one key with the value just before it. A range holding every key of a
  curve leaves that curve as it is (Maya: "would remove all keys").
- Keys > Remove Key > Redundant Keys (``...removeredundantkeys``): a selected key that isn't a curve's first or last
  and has the value of both keys beside it goes (one pass, in time order).
- Dope Sheet > Channels > Offset Keys / Graph Editor > Curves > Offset Curves (``pythonRunTimeCommandWithArgs
  animcurve_tools.cmd.offsetcurves 0 "commandMode=..."``): the selected keys of all picked curves move one frame
  later as one block; an unselected key of a picked curve inside the block stops the command (nothing changes), and
  the move stops short of the next key. Without selected keys these commands stop with an error, like Maya.
- Graph Editor > Curves > Clamp Curves (``pythonRunTimeCommand animcurve_tools.cmd.clampcurves 0``): the selected
  keys' values clamped to the default limits (0).
- Trax clips are selected with ``select <clip>`` (the clip's NLA strips, listed by ``ls -sl``).
  Edit > Split (``performSplitClip``): each selected clip split at the current time into ``<clip>Start`` /
  ``<clip>End`` on one source ``<clip>StartSource``; ``<clip>Start`` is selected. Edit > Merge
  (``performBakeClip``): the selected clips' channels sampled on every frame of their span into a new source
  ``mergedClip`` and instance ``mergedClipN`` that replace them. Edit > Cut / Copy / Paste (``doCutClipArgList``,
  ``doCopyClipArgList``, ``performPasteClip`` with a character selected): Cut removes the selected clips, Copy keeps
  them (and takes a clip name like Maya's clipboard clip), Paste places a new instance of the copied source at its
  start on a new track; Maya names the shared source after the new instance (``clip3Source``). Edit > Trim Before /
  After (``traxTrim 0|1 {}``) at the current time. Modify > Activate/Deactivate Keys (``doActivateClipArgList``):
  the selected clip's source keys drive the character (NLA tweak mode; ``clip -q -active`` names the source).
  Create > Time Warp (``performCreateClipTimeWarp``): ``<clip>_timeWarp`` (0 to 100 percent of the clip, flat
  ends) as the strip's animated time; ``ls -type animCurve`` / ``keyframe -q`` know it. Edit > Merge Cache Clips
  (``performMergeCacheClip``): the selected cacheFile nodes' frames (later ones win) into ``mergedClipCacheN``
  (cache name ``mergedClip``), the selected caches disabled. ``setCurrentCharacters {"char"}``.
  ``clipSchedule -q`` keeps each clip's index as Maya does once these commands touched the clips (a new clip takes
  the next index; the others keep theirs).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import math
import re
import struct

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten

_WRAPPED = ["select", "ls", "keyframe", "clip", "clipSchedule", "nodeType"]
_PROCS = ["pythonRunTimeCommand", "pythonRunTimeCommandWithArgs", "performSplitClip", "performBakeClip",
          "performMergeCacheClip", "doActivateClipArgList", "performCreateClipTimeWarp", "doCutClipArgList",
          "doCopyClipArgList", "performPasteClip", "traxTrim", "setCurrentCharacters"]
__all__ = _WRAPPED + _PROCS
MEL_PROCS = tuple(_PROCS)

_BASE = {}
INDEX = "allset_cov18_clip_index"       # scene: {clip instance: Maya clip index}
NEXT = "allset_cov18_clip_next"         # scene: the next clip index Maya gives
WARPS = "allset_cov18_time_warps"       # scene: {"<clip>_timeWarp": clip instance}
BOARD = "allset_cov18_clipboard"        # scene: {"source": action, "start": frame, "name": the clipboard clip}
TICK = 24.0 / 141120000.0               # one Maya tick in frames at 24 fps
MERGE_GAP = 0.0101                      # Blender merges keys closer than 0.01 frame
MSG_NO_KEYS = "No keys are selected"
MSG_OFFSET_BLOCKED = "The selected keys can't move past the keys beside them"
# Clamp Curves' default limits: Maya 2027.3 clamps the keys 4 and 9 to 0 (parity 2906); the kit takes 0 for both
CLAMP_LOWER = 0.0
CLAMP_UPPER = 0.0


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _tc():
    from ..operators import trax_clips
    return trax_clips


def _names(args):
    """The quoted names of a MEL string array argument ({"a", "b"})."""
    return re.findall(r'"([^"]*)"', " ".join(str(a) for a in args))


# --- float frames ------------------------------------------------------------------------------------------------------

def _f32_step(t, up):
    """The next (``up``) or previous float32 frame: Blender keeps key times as 32-bit floats."""
    if t == 0.0:
        return math.copysign(1.4e-45, 1.0 if up else -1.0)
    bits = struct.unpack(">I", struct.pack(">f", t))[0]
    bits += 1 if (t > 0) == up else -1
    return struct.unpack(">f", struct.pack(">I", bits))[0]


def _after(t):
    """The time of the key Maya puts one tick after ``t``: Blender merges keys closer than 0.01 frame
    (``FCurve.update``), so the kit's key sits just past that."""
    return t + MERGE_GAP


def _before(t):
    return min(t - TICK, _f32_step(t, False))


# --- Graph Editor / Dope Sheet key commands -------------------------------------------------------------------------

def _picked():
    """[(object, key, F-curve, [selected key times])] of the curves with selected keys."""
    from .cmds_key_ops2 import scene_curves
    out = []
    for ob, k, fc in scene_curves():
        times = [kp.co.x for kp in fc.keyframe_points if kp.select_control_point]
        if times:
            out.append((ob, k, fc, times))
    if not out:
        raise RuntimeError(MSG_NO_KEYS)
    return out


def _add_key(fc, t, v, select=False):
    fc.keyframe_points.add(1)
    kp = fc.keyframe_points[-1]
    kp.co = (t, v)
    kp.handle_left = (t - 1.0, v)
    kp.handle_right = (t + 1.0, v)
    kp.interpolation = 'BEZIER'
    kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'
    kp.select_control_point = kp.select_left_handle = kp.select_right_handle = select
    return kp


def _settle(curves):
    from .cmds_anim import reapply, refresh
    for _ob, _k, fc in curves:
        reapply(fc)
    refresh([(ob, k) for ob, k, _fc in curves])
    bpy.context.view_layer.update()


def _side(fc, t, right, eps=1e-4):
    """The curve's tangent arm at ``t`` on one side, as an offset from the point: the key's own handle, else the
    Bezier segment split at ``t`` (its neighbour's handle on that side is set to the split's, keeping the shape)."""
    from .cmds_anim import _bezier_split
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    for kp in pts:
        if abs(kp.co.x - t) < eps:
            h = kp.handle_right if right else kp.handle_left
            return h[0] - kp.co.x, h[1] - kp.co.y
    for p, q in zip(pts, pts[1:]):
        if p.co.x < t < q.co.x and p.interpolation == 'BEZIER':
            a, d, pt, e, c = _bezier_split(tuple(p.co), tuple(p.handle_right), tuple(q.handle_left), tuple(q.co), t)
            if right:
                q.handle_left_type = 'FREE'
                q.handle_left = c
                return e[0] - pt[0], e[1] - pt[1]
            p.handle_right_type = 'FREE'
            p.handle_right = a
            return d[0] - pt[0], d[1] - pt[1]
    return (MERGE_GAP if right else -MERGE_GAP), 0.0


def _ripple_delete():
    picked = _picked()
    t0 = min(min(ts) for *_r, ts in picked)
    t1 = max(max(ts) for *_r, ts in picked)
    eps = 1e-4
    width = t1 - t0
    done = []
    for ob, k, fc, _ts in picked:
        pts = list(fc.keyframe_points)
        if all(t0 - eps <= kp.co.x <= t1 + eps for kp in pts):
            continue                        # Maya: "The given selection range would remove all keys"
        v0 = fc.evaluate(_before(t0))
        v1 = fc.evaluate(t1)
        end_sel = any(abs(kp.co.x - t1) < eps and kp.select_control_point for kp in pts)
        # Maya keeps the curve's shape on both sides of the gap: the new keys take its tangents there (fixed)
        arm0 = _side(fc, t0, False)
        arm1 = _side(fc, t1, True) if width > eps else None
        for kp in reversed(pts):
            if t0 - eps <= kp.co.x <= t1 + eps:
                fc.keyframe_points.remove(kp, fast=True)
        for kp in fc.keyframe_points:
            if kp.co.x > t1 + eps:
                for attr in ("co", "handle_left", "handle_right"):
                    p = getattr(kp, attr)
                    setattr(kp, attr, (p[0] - width, p[1]))
            kp.select_control_point = kp.select_left_handle = kp.select_right_handle = False
        kp = _add_key(fc, t0, v0)
        kp.handle_left_type = kp.handle_right_type = 'FREE'
        kp.handle_left = (t0 + arm0[0], v0 + arm0[1])
        if arm1 is None:
            kp.handle_right = (t0 + MERGE_GAP / 3.0, v0)
        else:
            kp.handle_right = (t0 + MERGE_GAP / 3.0, v0)
            t = _after(t0)
            kp = _add_key(fc, t, v1, select=end_sel)
            kp.handle_left_type = kp.handle_right_type = 'FREE'
            kp.handle_left = (t - MERGE_GAP / 3.0, v1)
            kp.handle_right = (t + arm1[0], v1 + arm1[1])
        done.append((ob, k, fc))
    _settle(done)
    return 1


def _redundant_keys():
    picked = _picked()
    done = []
    for ob, k, fc, _ts in picked:
        i = 1
        while i < len(fc.keyframe_points) - 1:
            pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
            kp = pts[i]
            if kp.select_control_point and abs(kp.co.y - pts[i - 1].co.y) < 1e-6 and \
                    abs(kp.co.y - pts[i + 1].co.y) < 1e-6:
                fc.keyframe_points.remove(kp, fast=True)
                continue
            i += 1
        done.append((ob, k, fc))
    _settle(done)
    return 1


def _offset_keys(dt=1.0):
    """Offset Keys / Offset Curves: the selected keys of all picked curves move as one block; a key that isn't
    selected may not be passed (Maya: "a selection can't be moved past the keys on either side of it"), so an
    unselected key of a picked curve inside the block stops the command with nothing changed (Maya 2027.3, parity
    2904 / 2905), and the move stops at the nearest key beyond the block."""
    picked = _picked()
    eps = 1e-4
    lo = min(min(ts) for *_r, ts in picked)
    hi = max(max(ts) for *_r, ts in picked)
    room = math.inf
    for _ob, _k, fc, _ts in picked:
        for kp in fc.keyframe_points:
            if kp.select_control_point:
                continue
            t = kp.co.x
            if lo - eps <= t <= hi + eps:
                raise RuntimeError(MSG_OFFSET_BLOCKED)
            gap = t - hi if dt > 0 else lo - t
            if gap > 0:
                room = min(room, gap)
    step = math.copysign(abs(dt) if room > abs(dt) else room - 1.0, dt)
    if abs(step) < eps:
        raise RuntimeError(MSG_OFFSET_BLOCKED)
    done = []
    for ob, k, fc, _ts in picked:
        for kp in fc.keyframe_points:
            if kp.select_control_point:
                for attr in ("co", "handle_left", "handle_right"):
                    p = getattr(kp, attr)
                    setattr(kp, attr, (p[0] + step, p[1]))
        done.append((ob, k, fc))
    _settle(done)
    return 1


def _clamp_keys(lower=CLAMP_LOWER, upper=CLAMP_UPPER):
    """Graph Editor > Curves > Clamp Curves (default options): the selected keys' values held between the lower and
    upper limit."""
    picked = _picked()
    done = []
    for ob, k, fc, _ts in picked:
        for kp in fc.keyframe_points:
            if kp.select_control_point:
                v = min(max(kp.co.y, lower), upper)
                d = v - kp.co.y
                if d:
                    kp.co.y = v
                    kp.handle_left.y += d
                    kp.handle_right.y += d
        done.append((ob, k, fc))
    _settle(done)
    return 1


_PY_COMMANDS = {
    "animcurve_tools.cmd.grapheditor.rippledelete": _ripple_delete,
    "animcurve_tools.cmd.dopesheet.rippledelete": _ripple_delete,
    "animcurve_tools.cmd.grapheditor.removeredundantkeys": _redundant_keys,
    "animcurve_tools.cmd.dopesheet.removeredundantkeys": _redundant_keys,
    "animcurve_tools.cmd.offsetcurves": _offset_keys,
    "animcurve_tools.cmd.clampcurves": _clamp_keys,
}


def pythonRunTimeCommand(*args):
    """MEL ``pythonRunTimeCommand <module> <option box>``: the Graph Editor / Dope Sheet key commands above."""
    if not args:
        raise RuntimeError("pythonRunTimeCommand: name the command")
    fn = _PY_COMMANDS.get(str(args[0]))
    if fn is None:
        raise RuntimeError(f"pythonRunTimeCommand: the kit has no {args[0]}")
    if len(args) > 1 and str(args[1]).strip('"') not in ("0", "false"):
        raise RuntimeError(f"pythonRunTimeCommand: {args[0]}: the kit has no option box")
    return fn()


def pythonRunTimeCommandWithArgs(*args):
    """MEL ``pythonRunTimeCommandWithArgs <module> <option box> "<arguments>"`` (Offset Keys / Offset Curves)."""
    return pythonRunTimeCommand(*args[:2])


# --- Trax clip selection and indices -----------------------------------------------------------------------------------

def _instances():
    return set(_tc().instance_names(bpy.context.scene))


def _select_strips(names, add=False):
    for _ob, _tr, st in _tc().clip_strips(bpy.context.scene):
        if st.name in names:
            st.select = True
        elif not add:
            st.select = False


def _set_extra(names, add=False):
    from . import cmds_nodes
    extra = cmds_nodes.extra_selection() if add else []
    extra += [n for n in names if n not in extra]
    cmds_nodes._EXTRA["items"] = extra
    cmds_nodes._EXTRA["sig"] = cmds_nodes._selection_signature()
    cmds_nodes._EXTRA["order"] = None


def select(*args, **kwargs):
    """``select``; also Trax clip instances (their strips; kept beside the object selection like other nodes)."""
    names = [str(n) for n in _flatten(args)]
    inst = _instances() if names else set()
    clips = [n for n in names if n in inst and bpy.data.objects.get(n) is None]
    add = any(kwargs.get(k) for k in ("add", "af", "addFirst", "toggle", "tgl", "deselect", "d"))
    if not clips:
        if not add:
            _select_strips(())
        return _BASE["select"](*args, **kwargs)
    rest = [n for n in names if n not in clips]
    if rest:
        result = _BASE["select"](*rest, **kwargs)
    elif add:
        result = None
    else:
        result = _BASE["select"](clear=True)
    _select_strips(clips, add)
    _set_extra(clips, add)
    return result


def _picked_clips(at_least=1, what="clips"):
    from . import cmds_nodes
    scene = bpy.context.scene
    inst = _instances()
    names = [n for n in cmds_nodes.extra_selection() if n in inst]
    names += [n for n in _tc().selected_instances(scene) if n not in names]
    if len(names) < at_least:
        raise RuntimeError(f"Select {'a clip' if at_least == 1 else f'{at_least} or more {what}'} in the Trax Editor.")
    return names


def _index_map():
    """{instance: Maya clip index}: the kept indices, the other clips numbered in clip order after them."""
    from . import cmds_r9def_b_ops as r9
    scene = bpy.context.scene
    kept = dict(scene.get(INDEX, {}))
    names = r9._clips([ob for ob in scene.objects if r9._tc().clip_tracks(ob)])
    if INDEX not in scene:
        return {n: i for i, n in enumerate(names)}
    out = {n: int(kept[n]) for n in names if n in kept}
    top = max(list(out.values()) + [int(scene.get(NEXT, 0)) - 1])
    for n in names:
        if n not in out:
            top += 1
            out[n] = top
    return out


def _keep_indices(new=(), gone=()):
    """Remember every clip's index; ``new`` clips take the next index Maya gives (one past every index used so
    far), ``gone`` ones are dropped."""
    scene = bpy.context.scene
    idx = {n: i for n, i in _index_map().items() if n not in new}
    top = max(list(idx.values()) + [int(scene.get(NEXT, 0)) - 1])
    for n in gone:
        idx.pop(n, None)
    for n in new:
        top += 1
        idx[n] = top
    scene[INDEX] = idx
    scene[NEXT] = top + 1


def clipSchedule(*args, **kwargs):
    """``clipSchedule``; ``-q`` names each clip with its kept index (see the module notes)."""
    out = _BASE["clipSchedule"](*args, **kwargs)
    scene = bpy.context.scene
    if not (kwargs.get("query") or kwargs.get("q")) or not isinstance(out, list) or INDEX not in scene:
        return out
    idx = _index_map()
    fixed = []
    for line in out:
        name, _i, rest = line.split(",", 2)
        fixed.append(f"{name},{idx.get(name, _i)},{rest}")
    return fixed


# --- Trax commands ---------------------------------------------------------------------------------------------------

def _rename_instance(old, new):
    for _ob, _tr, st in _tc().instances(bpy.context.scene, old):
        st.name = new


def performSplitClip(*args):
    """Trax Editor > Edit > Split at the current time (see the module notes)."""
    tc = _tc()
    scene = bpy.context.scene
    frame = float(scene.frame_current + scene.frame_subframe)
    made = []
    for n in _picked_clips():
        rows = tc.instances(scene, n)
        act = rows[0][2].action if rows else None
        _keep_indices()
        right = tc.split(scene, n, frame)
        if right is None:
            continue
        start, end = n + "Start", n + "End"
        _rename_instance(right, end)
        _rename_instance(n, start)
        idx = dict(scene[INDEX])
        idx[start] = idx.pop(n, 0)
        scene[INDEX] = idx
        _keep_indices(new=[end])
        if act is not None:
            act.name = start + tc.SOURCE_SUFFIX
        made.append(start)
    if not made:
        raise RuntimeError("The current time is not inside the selected clips.")
    select(made)
    bpy.context.view_layer.update()
    return 1


def _clip_channels(rows):
    """{object: [(data path, index)]} the instances' sources animate."""
    from .. import compat
    out = {}
    for ob, _tr, st in rows:
        chans = out.setdefault(ob, [])
        for fc in compat.action_fcurves(st.action, st.action_slot):
            if (fc.data_path, fc.array_index) not in chans:
                chans.append((fc.data_path, fc.array_index))
    return out


def performBakeClip(*args):
    """Trax Editor > Edit > Merge: the selected clips baked into one new clip (see the module notes)."""
    from . import cmds_nodes
    from ..operators import maya_tangents
    tc = _tc()
    scene = bpy.context.scene
    names = _picked_clips()
    rows = [r for n in names for r in tc.instances(scene, n)]
    chans = _clip_channels(rows)
    lo = int(math.floor(min(st.frame_start for _o, _t, st in rows)))
    hi = int(math.ceil(max(st.frame_end for _o, _t, st in rows)))
    keep = (scene.frame_current, scene.frame_subframe)
    samples = {}
    for f in range(lo, hi + 1):
        scene.frame_set(f)
        for ob, cs in chans.items():
            for path, i in cs:
                samples.setdefault((ob, path, i), []).append(float(getattr(ob, path)[i]))
    scene.frame_set(keep[0], subframe=keep[1])
    _keep_indices(gone=names)
    for n in names:
        tc.delete_instance(scene, n)
    src = "mergedClip"
    taken = tc.taken_names(scene)
    if src in taken:
        from ..operators.naming import next_number
        src = f"{src}{next_number(src, taken)}"
    act = bpy.data.actions.new(src)
    act[tc.SOURCE] = 1
    old_char = rows[0][2].action.get(tc.CHARACTER) if rows else None
    if old_char:
        act[tc.CHARACTER] = old_char
    act.use_fake_user = True
    act.use_frame_range = True
    act.frame_start, act.frame_end = float(lo), float(hi)
    strip = act.layers.new("Layer").strips.new(type='KEYFRAME')
    slots = {}
    taken = set(source_curves())
    curve_names = {}
    for ob, cs in chans.items():
        slot = act.slots.new(id_type='OBJECT', name=ob.name)
        slots[ob] = slot
        bag = strip.channelbag(slot, ensure=True)
        for path, i in cs:
            fc = bag.fcurves.new(path, index=i)
            name = cmds_nodes.unique_node_name(_curve_type(path) + "1", taken)
            taken.add(name)
            curve_names[f"{path}|{i}"] = name
            vals = samples[(ob, path, i)]
            fc.keyframe_points.add(len(vals))
            for j, (kp, v) in enumerate(zip(fc.keyframe_points, vals)):
                kp.co = (float(lo + j), v)
                kp.interpolation = 'BEZIER'
                kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'
            maya_tangents.apply(fc)
    act[CURVE_NAMES] = curve_names
    inst = tc.clip_name(scene, src + "1") if (src + "1") in tc.taken_names(scene) else src + "1"
    for ob, slot in slots.items():
        tc.place(scene, ob, act, slot, inst, float(lo))
    _keep_indices(new=[inst])
    cmds_nodes.select_nodes([])
    _select_strips(())
    bpy.context.view_layer.update()
    return inst


def doCutClipArgList(*args):
    """Trax Editor > Edit > Cut: the selected clips go to the clipboard and leave the tracks."""
    from . import cmds_nodes
    tc = _tc()
    scene = bpy.context.scene
    names = _picked_clips()
    _copy(names)
    _keep_indices(gone=names)
    for n in names:
        tc.delete_instance(scene, n)
    cmds_nodes.select_nodes([])
    bpy.context.view_layer.update()
    return None


def _copy(names):
    tc = _tc()
    scene = bpy.context.scene
    rows = tc.instances(scene, names[0])
    scene[BOARD] = {"source": rows[0][2].action.name, "start": min(st.frame_start for _o, _t, st in rows),
                    "clip": names[0], "name": tc.clip_name(scene, "clip1")}


def doCopyClipArgList(*args):
    """Trax Editor > Edit > Copy: the first selected clip on the clipboard."""
    _copy(_picked_clips())
    return None


def performPasteClip(*args):
    """Trax Editor > Edit > Paste: a new instance of the copied source with a character selected."""
    from ..operators import character_sets as cs
    tc = _tc()
    scene = bpy.context.scene
    board = scene.get(BOARD)
    picked = [n for n in _shim.ls(sl=True) or [] if cs.find(scene, n) is not None]
    if not picked:
        raise RuntimeError("Must select or highlight a character.")
    if not board:
        raise RuntimeError("The clipboard is empty.")
    act = bpy.data.actions.get(board["source"])
    if act is None or not tc.is_source(act):
        raise RuntimeError("The copied clip is gone.")
    like = {ob: st for ob, _t, st in tc.instances(scene, board["clip"])}
    _keep_indices()
    new = tc.insert_instance(scene, act, float(board["start"]), like=like or None)
    if new is None:
        return None
    taken = tc.taken_names(scene) | {board["name"]}
    want = new
    if want in taken - {new}:
        want = tc.clip_name(scene, "clip1")
    while want == board["name"] or (want != new and want in taken):
        from ..operators.naming import next_number
        want = f"clip{next_number('clip', taken | {want})}"
    if want != new:
        _rename_instance(new, want)
    act.name = want + tc.SOURCE_SUFFIX
    _keep_indices(new=[want])
    bpy.context.view_layer.update()
    return want


def traxTrim(*args):
    """Trax Editor > Edit > Trim Before (``traxTrim 0 {}``) / After (``traxTrim 1 {}``) at the current time."""
    tc = _tc()
    scene = bpy.context.scene
    before = str(args[0]).strip() == "0" if args else True
    frame = float(scene.frame_current + scene.frame_subframe)
    n = sum(tc.trim(scene, name, frame, before) for name in _picked_clips())
    bpy.context.view_layer.update()
    return n


def doActivateClipArgList(*args):
    """Trax Editor > Modify > Activate/Deactivate Keys: the selected clip's source keys drive its objects."""
    tc = _tc()
    scene = bpy.context.scene
    names = _picked_clips()
    rows = tc.instances(scene, names[0])
    if any(ob.animation_data.use_tweak_mode for ob, _t, _s in rows):
        for ob, _t, _s in rows:
            ob.animation_data.use_tweak_mode = False
    else:
        for ob, tr, st in rows:
            ad = ob.animation_data
            for t in ad.nla_tracks:
                t.select = False
                for s in t.strips:
                    s.select = s == st
            tr.select = True
            ad.nla_tracks.active = tr
            ad.use_tweak_mode = True
            ob.update_tag(refresh={'TIME'})
    bpy.context.view_layer.update()
    return None


def _active_source(chars):
    tc = _tc()
    for ob in bpy.context.scene.objects:
        ad = ob.animation_data
        if ad is not None and ad.use_tweak_mode and ad.action is not None and tc.is_source(ad.action):
            if not chars or ad.action.get(tc.CHARACTER) in chars:
                return ad.action.name
    return None


def clip(*args, **kwargs):
    """``clip``; ``-q -active`` names the source clip whose keys are active (Activate Keys)."""
    query = kwargs.get("query", kwargs.get("q"))
    if query and (kwargs.get("active") or kwargs.get("a")):
        rest = {k: v for k, v in kwargs.items() if k not in ("query", "q", "active", "a")}
        if rest:
            raise TypeError(f"clip: -active can't be combined with {sorted(rest)}")
        return _active_source([str(n) for n in _flatten(args)])
    return _BASE["clip"](*args, **kwargs)


def performCreateClipTimeWarp(*args):
    """Trax Editor > Create > Time Warp: an ease in / out time warp curve on each selected clip."""
    tc = _tc()
    scene = bpy.context.scene
    warps = dict(scene.get(WARPS, {}))
    made = []
    for n in _picked_clips():
        for ob, _tr, st in tc.instances(scene, n):
            st.use_animated_time = True
            fc = st.fcurves.find("strip_time")
            if fc is None:
                continue
            while len(fc.keyframe_points):
                fc.keyframe_points.remove(fc.keyframe_points[0], fast=True)
            t0, t1 = st.frame_start, st.frame_end
            a0, a1 = st.action_frame_start, st.action_frame_end
            third = (t1 - t0) / 3.0
            fc.keyframe_points.add(2)
            for kp, (t, v, hl, hr) in zip(fc.keyframe_points, ((t0, a0, t0 - third, t0 + third),
                                                               (t1, a1, t1 - third, t1 + third))):
                kp.co = (t, v)
                kp.interpolation = 'BEZIER'
                kp.handle_left_type = kp.handle_right_type = 'FREE'
                kp.handle_left = (hl, v)
                kp.handle_right = (hr, v)
            fc.update()
            ob.update_tag(refresh={'TIME'})
        warps[n + "_timeWarp"] = n
        made.append(n + "_timeWarp")
    scene[WARPS] = warps
    bpy.context.view_layer.update()
    return made


def _warps():
    scene = bpy.context.scene
    have = _instances()
    return {w: n for w, n in dict(scene.get(WARPS, {})).items() if n in have}


CURVE_NAMES = "allset_cov18_curve_names"   # source clip Action: {"<data path>|<index>": Maya animCurve name}


def source_curves():
    """{Maya animCurve name: type} of the Trax source clips' curves (``<node>_<attr>`` like the keys they came from;
    a merged clip's new curves ``animCurveTLN``)."""
    from ..operators import character_sets as cs
    from .. import compat
    tc = _tc()
    out = {}
    for act in tc.sources():
        names = dict(act.get(CURVE_NAMES, {}))
        for ob, slot in tc.source_objects(act):
            for fc in compat.action_fcurves(act, slot):
                key = f"{fc.data_path}|{fc.array_index}"
                name = names.get(key) or f"{ob.name}_{cs.maya_attr(fc.data_path, fc.array_index)}"
                out[name] = _curve_type(fc.data_path)
    return out


def _curve_type(path):
    return "animCurveTL" if path == "location" else "animCurveTA" if path.startswith("rotation") else "animCurveTU"


def ls(*args, **kwargs):
    """``ls``; ``-type animCurve`` also lists the Trax source clips' curves and time warp curves."""
    out = _BASE["ls"](*args, **kwargs)
    typ = kwargs.get("type", kwargs.get("typ"))
    types = typ if isinstance(typ, (list, tuple)) else [typ]
    if typ is None or args or kwargs.get("sl") or kwargs.get("selection"):
        return out
    extra = [n for n, t in source_curves().items() if "animCurve" in types or t in types]
    extra += [w for w in _warps() if any(t in ("animCurve", "animCurveTU") for t in types)]
    if not extra:
        return out
    out = list(out or [])
    out += [n for n in extra if n not in out]
    return sorted(out)


def nodeType(*args, **kwargs):
    """``nodeType``; Trax clip instances and source clips are animClip nodes, time warps animCurveTU."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and not kwargs:
        n = names[0]
        if bpy.data.objects.get(n) is None:
            act = bpy.data.actions.get(n)
            if n in _instances() or (act is not None and _tc().is_source(act)):
                return "animClip"
            if n in _warps():
                return "animCurveTU"
    return _BASE["nodeType"](*args, **kwargs)


def keyframe(*args, **kwargs):
    """``keyframe``; ``-q -timeChange`` / ``-valueChange`` of a time warp curve (percent of the clip, 0 and 100)."""
    names = [str(n) for n in _flatten(args)]
    warps = _warps()
    if len(names) == 1 and names[0] in warps and (kwargs.get("query") or kwargs.get("q")):
        rest = set(kwargs) - {"query", "q", "timeChange", "tc", "valueChange", "vc"}
        if rest:
            raise TypeError(f"keyframe: {sorted(rest)} on a time warp curve")
        rows = _tc().instances(bpy.context.scene, warps[names[0]])
        fc = rows[0][2].fcurves.find("strip_time") if rows else None
        if fc is None:
            return None
        st = rows[0][2]
        span_t = (st.frame_end - st.frame_start) or 1.0
        span_v = (st.action_frame_end - st.action_frame_start) or 1.0
        pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
        if kwargs.get("valueChange") or kwargs.get("vc"):
            return [100.0 * (kp.co.y - st.action_frame_start) / span_v for kp in pts]
        return [100.0 * (kp.co.x - st.frame_start) / span_t for kp in pts]
    return _BASE["keyframe"](*args, **kwargs)


def setCurrentCharacters(*args):
    """MEL ``setCurrentCharacters {"char1"}``: the character set the Trax / keying commands work on."""
    from ..operators import character_sets as cs
    scene = bpy.context.scene
    names = _names(args)
    ks = cs.find(scene, names[0]) if names else None
    if names and ks is None:
        raise RuntimeError(f"setCurrentCharacters: No character named '{names[0]}'")
    cs.set_current(scene, ks)
    return None


# --- Merge Cache Clips -----------------------------------------------------------------------------------------------

def performMergeCacheClip(*args):
    """Trax Editor > Edit > Merge Cache Clips: the selected cacheFile nodes merged into ``mergedClipCacheN``."""
    from . import cmds_nodes
    from . import cmds_r15b_ops as r15
    gc = r15._gc()
    picked = []
    for n in cmds_nodes.extra_selection():
        ob, rec = gc.find(n)
        if rec is not None and rec.get("type") == "cacheFile":
            picked.append((ob, n, rec))
    if len(picked) < 2:
        raise RuntimeError("Two or more cache clips must be selected in order to merge")
    ob = picked[0][0]
    if any(p[0] is not ob for p in picked):
        raise RuntimeError("The cache clips to merge must be on one object")
    data = {}
    for _o, _n, rec in sorted(picked, key=lambda p: p[2].get("order", 0)):
        data.update(gc.frames_of(rec))
    if not data:
        raise RuntimeError("The selected caches hold no frames")
    name = gc.next_name("mergedClipCache", r15._taken())
    rec = {"enable": True, "cachePath": r15._cache_dir(), "cacheName": "mergedClip", r15.OWNER: "",
           "sourceStart": float(min(data)), "sourceEnd": float(max(data)), "last": max(data)}
    rec["originalStart"] = rec["startFrame"] = rec["sourceStart"]
    rec["originalEnd"] = rec["sourceEnd"]
    gc.write_pc2(gc.data_path(rec), min(data), [data[f] if f in data else data[max(data)]
                                                for f in range(min(data), max(data) + 1)])
    scene = bpy.context.scene
    gc.write_xml(rec, _shim.shape_of(ob) or ob.name, scene.render.fps / (scene.render.fps_base or 1.0))
    for _o, n, _r in picked:
        gc.set_attr(ob, n, "enable", False)
    if not gc.ordered(ob, "cacheBlend"):
        gc.add_node(ob, gc.next_name("cacheBlend", r15._taken()), "cacheBlend", **{r15.OWNER: ""})
    gc.add_node(ob, name, "cacheFile", **rec)
    gc.attach(ob, name, gc.records(ob)[name])
    ob.update_tag()
    bpy.context.view_layer.update()
    return name
