# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Graph Editor key selection, buffer curves and Trax clips.

- selectKey: Maya's key selection = Blender's selected keyframes (``select_control_point``; ``-inTangent`` /
  ``-outTangent`` the handles). Replace by default, ``-add`` / ``-addTo``, ``-remove`` / ``-rm``, ``-toggle``,
  ``-clear`` (every key in the scene); ``-time`` / ``-index`` / ``-attribute`` limit the keys, ``-unsnappedKeys``
  keeps the keys off whole frames (multiples of the given value, default 1: Edit > Select Unsnapped). Curves are named
  by node, ``node.attr`` plug or animCurve name (``<node>_<attr>``). Returns the number of keys selected.
  ``keyframe -q -selected`` (cmds_anim.keyframe) reads it back.
- bufferCurve: Graph Editor > Curves > Buffer Curve Snapshot / Swap Buffer Curve (``operators/graph_buffers``, the
  buffer stored on the Action). ``-animation keys`` = the curves with selected keys, ``objects`` = the named (or
  selected) nodes' curves, default ``keysOrObjects.`` (selected keys, else the nodes). Without ``-swap`` a snapshot is
  made where there is none, or always with ``-overwrite true``; ``-swap`` exchanges curve and buffer;
  ``-q -exists`` tells whether the curve has a buffer. Returns the number of curves.
- clip: Trax clips on Blender's NLA (``operators/trax_clips``): create from a character (or nodes; a character set is
  made for them like Trax Create Clip) with ``-name`` / ``-startTime`` / ``-endTime`` / ``-leaveOriginal`` /
  ``-scheduleClip``; ``-q -allClips`` (instances, then sources) / ``-allSourceClips`` / ``-startTime`` /
  ``-endTime`` / ``-sourceClip`` of a clip; ``-e -split <time>`` (Trax Edit > Split), ``-e -startTime`` (move),
  ``-rm`` (delete an instance).
Registered into cmds_shim by ``_extend_shim``.
"""

import math
import types

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten, _cb
from .cmds_anim import _indices, _range, _targets, curve_name, curve_points, reapply, refresh


# --- curves ------------------------------------------------------------------------------------------------------

def animated_objects():
    return [ob for ob in bpy.context.scene.objects if ob.animation_data is not None]


def scene_curves():
    """[(object, channel key, F-curve)] of every animated channel in the scene."""
    cb = _cb()
    out = []
    for ob in animated_objects():
        try:
            groups = _targets([ob.name], None, "animated")
        except (RuntimeError, ValueError, KeyError):
            continue
        for _ob, keys in groups:
            out += [(ob, k, fc) for k in keys for fc in [cb.fcurve(ob, k)] if fc is not None]
    return out


def named_curves(args, at=None):
    """[(object, channel key, F-curve)] for nodes / ``node.attr`` plugs / animCurve names (``<node>_<attr>``);
    no names: the selected nodes."""
    cb = _cb()
    out, seen = [], set()

    def add(ob, k, fc):
        if fc is not None and (ob.name, k) not in seen:
            seen.add((ob.name, k))
            out.append((ob, k, fc))
    names = [str(n) for n in _flatten(args)]
    by_curve = None
    plain = []
    for n in names:
        if "." not in n.rsplit("|", 1)[-1] and bpy.data.objects.get(n.rsplit("|", 1)[-1]) is None:
            if by_curve is None:
                by_curve = {curve_name(ob, k): (ob, k, fc) for ob, k, fc in scene_curves()}
            hit = by_curve.get(n)
            if hit is None:
                raise ValueError(f"No object matches name: {n}")
            add(*hit)
        else:
            plain.append(n)
    if plain or not names:
        for ob, keys in _targets(plain, at, "animated"):
            for k in keys:
                add(ob, k, cb.fcurve(ob, k))
    return out


def has_selected_keys(fc):
    return any(kp.select_control_point for kp in fc.keyframe_points)


# --- selectKey ---------------------------------------------------------------------------------------------------

def _off_frame(t, multiple):
    q = t / multiple
    return abs(q - round(q)) > 1e-4


def selectKey(*args, **kwargs):
    f = _Flags("selectKey", kwargs)
    add = f.get("add", "add", False)
    remove = f.get("remove", "rm", False)
    toggle = f.get("toggle", "tgl", False)
    clear = f.get("clear", "cl", False)
    f.get("replace", "r", False)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    index = _indices(f.get("index", "in"))
    f.get("float", "f")
    tin = f.get("inTangent", "it", False)
    tout = f.get("outTangent", "ot", False)
    f.get("keyframe", "k", True)
    unsnapped = f.get("unsnappedKeys", "uk")
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("includeUpperBound", "iub", True)
    f.get("animation", "an", "keysOrObjects.")
    f.done()
    every = scene_curves()
    if clear:
        for _ob, _k, fc in every:
            for kp in fc.keyframe_points:
                kp.select_control_point = kp.select_left_handle = kp.select_right_handle = False
        return 0
    try:
        curves = named_curves(args, at)
    except RuntimeError:
        curves = []                       # nothing named or selected: Maya selects nothing
    a, b = _range(t)
    picked = []
    for ob, k, fc in curves:
        pts = curve_points(fc, a, b, index)
        if unsnapped not in (None, False):
            m = 1.0 if unsnapped is True else float(unsnapped) or 1.0
            pts = [kp for kp in pts if _off_frame(kp.co.x, m)]
        picked.append((fc, pts))
    if not (add or remove or toggle):
        for _ob, _k, fc in every:        # replace: Maya's key selection is scene-wide
            for kp in fc.keyframe_points:
                kp.select_control_point = kp.select_left_handle = kp.select_right_handle = False
    n = 0
    for fc, pts in picked:
        for kp in pts:
            on = (not kp.select_control_point) if toggle else not remove
            if tin or tout:
                if tin:
                    kp.select_left_handle = on
                if tout:
                    kp.select_right_handle = on
            else:
                kp.select_control_point = on
            n += 1 if on else 0
    try:
        from ..operators import graph_keys
        graph_keys.remember_selection(bpy.context.scene)   # a script's key selection doesn't move the time
    except (ImportError, AttributeError):
        pass
    _redraw()
    return n


def _redraw():
    wm = bpy.context.window_manager
    for win in wm.windows if wm else ():
        for area in win.screen.areas:
            if area.type in {'GRAPH_EDITOR', 'DOPESHEET_EDITOR'}:
                area.tag_redraw()


# --- bufferCurve -------------------------------------------------------------------------------------------------

def bufferCurve(*args, **kwargs):
    f = _Flags("bufferCurve", kwargs)
    query = f.get("query", "q", False)
    anim = str(f.get("animation", "an", "keysOrObjects."))
    swap = f.get("swap", "sw", False)
    over = f.get("overwrite", "ov", False)
    exists = f.get("exists", "ex", False)
    at = f.get("attribute", "at")
    f.get("time", "t")
    f.get("index", "in")
    f.get("float", "f")
    f.get("useReferencedCurve", "urc", False)
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("includeUpperBound", "iub", True)
    f.done()
    from ..operators import graph_buffers
    if anim.startswith("keys"):
        curves = [c for c in scene_curves() if has_selected_keys(c[2])]
        if args:
            named = {(ob.name, k) for ob, k, _fc in named_curves(args, at)}
            curves = [c for c in curves if (c[0].name, c[1]) in named]
        if not curves and anim == "keys":
            return 0
    else:
        curves = []
    if not curves:
        try:
            curves = named_curves(args, at)
        except RuntimeError:
            curves = []
    if query:
        if exists:
            return [graph_buffers.has_buffer(fc) for _ob, _k, fc in curves] if len(curves) != 1 \
                else graph_buffers.has_buffer(curves[0][2])
        return None
    n, touched = 0, []
    for ob, k, fc in curves:
        if swap:
            done = graph_buffers.swap(fc)
            if done:
                reapply(fc)
                touched.append((ob, k))
        elif over or not graph_buffers.has_buffer(fc):
            done = graph_buffers.snapshot(fc)
        else:
            done = False
        n += 1 if done else 0
    if touched:
        refresh(touched)
    _redraw()
    return n


# --- clip (Trax) -------------------------------------------------------------------------------------------------

def _tc():
    from ..operators import trax_clips
    return trax_clips


def _instance_rows(name):
    rows = _tc().instances(bpy.context.scene, name)
    if not rows:
        raise ValueError(f"No clip named '{name}'")
    return rows


def _create_clip(names, name, start, end, leave, schedule):
    from ..operators import character_sets as cs
    scene = bpy.context.scene
    chars, nodes = [], []
    for n in names:
        ks = cs.find(scene, n) if bpy.data.objects.get(n.rsplit("|", 1)[-1]) is None else None
        (chars if ks is not None else nodes).append(ks if ks is not None else _shim._object(n))
    if len(chars) > 1:
        raise RuntimeError("clip: give one character")
    keep = cs.current(scene)
    ks = chars[0] if chars else (keep if not nodes else None)
    ctx = types.SimpleNamespace(scene=scene, window_manager=bpy.context.window_manager,
                                selected_objects=nodes if nodes else list(bpy.context.selected_objects))
    mode = "Start/End" if start is not None or end is not None else "Animation curve"
    try:
        cs.set_current(scene, ks)
        if start is None or end is None:
            r0, r1 = _key_range(ctx)
            start = r0 if start is None else start
            end = r1 if end is None else end
        inst, act, _skipped = _tc().create_clip(ctx, name or "clip1", bool(leave), bool(schedule), mode,
                                                float(start or 0.0), float(end or 0.0))
    finally:
        cs.set_current(scene, keep)
    return [inst if inst else act.name]


def _key_range(ctx):
    members, _ks, _sk = _tc().gather(ctx)
    from .. import compat
    times = [kp.co.x for ob, chans in members.items() for fc in compat.id_fcurves(ob)
             if (fc.data_path, fc.array_index) in chans for kp in fc.keyframe_points]
    scene = bpy.context.scene
    return (min(times), max(times)) if times else (float(scene.frame_start), float(scene.frame_end))


def clip(*args, **kwargs):
    f = _Flags("clip", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    name = f.get("name", "n")
    start = f.get("startTime", "s")
    end = f.get("endTime", "end")
    leave = f.get("leaveOriginal", "lo", False)
    schedule = f.get("scheduleClip", "sc", True)
    all_clips = f.get("allClips", "ac", False)
    all_sources = f.get("allSourceClips", "asc", False)
    source = f.get("sourceClip", "scn", False)
    split = f.get("split", "sp")
    remove = f.get("remove", "rm", False)
    f.get("character", "ch", False)
    f.get("allowRotation", "ar", False)
    f.get("animCurveRange", "acr", False)
    f.get("constraint", "c", False)
    f.get("expression", "ex", False)
    f.get("ignoreSubcharacters", "isc", False)
    f.done()
    tc = _tc()
    scene = bpy.context.scene
    names = [str(n) for n in _flatten(args)]
    if query:
        if all_clips or all_sources:
            out = [] if all_sources else list(tc.instance_names(scene))
            out += [a.name for a in tc.sources()]
            return out or None
        if not names:
            raise RuntimeError("clip: name a clip to query")
        rows = _instance_rows(names[0])
        if source:
            return rows[0][2].action.name
        if start:
            return float(min(st.frame_start for _o, _t, st in rows))
        if end:
            return float(max(st.frame_end for _o, _t, st in rows))
        return None
    if edit or split is not None or remove:
        if not names:
            raise RuntimeError("clip: name a clip to edit")
        out = []
        for n in names:
            rows = _instance_rows(n)
            if remove:
                tc.delete_instance(scene, n)
                continue
            if split is not None:
                new = tc.split(scene, n, float(split))
                if new is None:
                    raise RuntimeError(f"clip: {split} is not inside {n}")
                out.append(new)
            if start is not None:
                dt = float(start) - min(st.frame_start for _o, _t, st in rows)
                for ob, _tr, st in sorted(rows, key=lambda r: -r[2].frame_start if dt > 0 else r[2].frame_start):
                    st.frame_start_ui = st.frame_start + dt
                    tc.settle(ob)
        bpy.context.view_layer.update()
        return out or None
    res = _create_clip(names, name, None if start is None else float(start), None if end is None else float(end),
                       leave, schedule)
    bpy.context.view_layer.update()
    return res


# --- wrappers on the shim's commands ---------------------------------------------------------------------------------

def _wrap_get(old):
    """getAttr -time on a channel that Trax clips (NLA strips) drive and no curve of its own: the scene is evaluated
    at that time (Maya evaluates the clip), then put back."""
    def getAttr(attr, *args, **kwargs):
        time = kwargs.get("time", kwargs.get("t"))
        text = str(attr)
        if time is None or "." not in text.rsplit("|", 1)[-1]:
            return old(attr, *args, **kwargs)
        try:
            ob, name = _shim._split_attr(text)
            keys = _shim.channel_keys(ob, name) or []
        except (ValueError, RuntimeError, KeyError, TypeError):
            return old(attr, *args, **kwargs)
        if not _tc().clip_tracks(ob) or any(_cb().fcurve(ob, k) is not None for k in keys):
            return old(attr, *args, **kwargs)
        kw = {k: v for k, v in kwargs.items() if k not in ("time", "t")}
        scene = bpy.context.scene
        frame, sub = scene.frame_current, scene.frame_subframe
        t = float(list(_flatten([time]))[0])
        try:
            scene.frame_set(int(math.floor(t)), subframe=t - math.floor(t))
            return old(attr, *args, **kw)
        finally:
            scene.frame_set(frame, subframe=sub)
    return getAttr


def _extend_shim():
    """Wrap getAttr (-time on clip-driven channels); keyframe -selected is cmds_anim.keyframe's."""
    for name, wrap in (("getAttr", _wrap_get),):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = ["selectKey", "bufferCurve", "clip"]
