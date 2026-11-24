# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: key and animation commands beyond cmds_anim.py: keyTangent, copyKey / pasteKey (the
command clipboard; cutKey copies onto it too), scaleKey, setInfinity, bakeResults, expression, setDrivenKeyframe.

Maya tangents are the kit's (``operators/maya_tangents.py``): a key side's type is a Blender handle type plus the
kit's stored Maya type, the handles sit at a third of each interval like Maya's Hermite curves, so values between
keys match Maya's. Tangent angles / weights are in Maya's (frame, value) space: control point = key ± w·(cos a, sin a)
(``operators/graph_weights.py``); a non-weighted curve keeps every arm at a third of its interval. Infinity is the
kit's Curves > Pre / Post Infinity (``operators/graph_keys.set_infinity``: a Cycles modifier side or the curve's
extrapolation). Expressions become Blender drivers with a simple expression (``frame``, ``time`` = frame / fps,
math functions, other attributes as driver variables); set driven keys are the kit's Set Driven Key curves
(``operators/driven_key_drivers.set_key``).
"""

import math
import re

import bpy

from .cmds_shim import _Flags, _cb, _flatten, _object, _split_attr, channel_keys, from_internal, to_internal
from .cmds_anim import (EPS, _point_at, _range, _targets, _times, curve_points, insert_key, reapply, refresh,
                        set_side, side_name, tangent_kind, _indices)


def _unit(key, ob):
    """Internal value per Maya value of channel ``key`` (sign included: Y-up translateZ = -Blender Y)."""
    try:
        return float(to_internal(key, 1.0, ob)) - float(to_internal(key, 0.0, ob))
    except (TypeError, ValueError):
        return 1.0


def _curves(args, at, t, index=None, mode="animated"):
    """[(object, key, F-curve, keys in -time / -index)] of the animated channels named by ``args`` / ``at``."""
    a, b = _range(t)
    cb = _cb()
    out = []
    for ob, keys in _targets(args, at, mode):
        for key in keys:
            fc = cb.fcurve(ob, key)
            if fc is not None and len(fc.keyframe_points):
                out.append((ob, key, fc, curve_points(fc, a, b, index)))
    return out


# --- keyTangent ------------------------------------------------------------------------------------------------------

def _interval(fc, kp, side):
    """Frames to the neighbouring key on ``side`` (an end key: its one interval; a lone key: 1)."""
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    i = next(j for j, p in enumerate(pts) if p == kp)
    j = i - 1 if side == 0 else i + 1
    if not 0 <= j < len(pts):
        j = i + 1 if side == 0 else i - 1
    if not 0 <= j < len(pts):
        return 1.0
    return abs(pts[i].co.x - pts[j].co.x) or 1.0


def _arm(kp, side, unit):
    """(dx frames, dy Maya value) of a key side's handle, pointing away from the key in time (in: mirrored)."""
    h = kp.handle_left if side == 0 else kp.handle_right
    dx = (kp.co.x - h.x) if side == 0 else (h.x - kp.co.x)
    dy = ((kp.co.y - h.y) if side == 0 else (h.y - kp.co.y)) / unit
    return dx, dy


def _angle(kp, side, unit):
    dx, dy = _arm(kp, side, unit)
    return math.degrees(math.atan2(dy, dx)) + 0.0 if dx > 1e-12 or abs(dy) > 1e-12 else 0.0


def _weight(kp, side, unit):
    return math.hypot(*_arm(kp, side, unit))


def _set_arm(fc, kp, side, unit, angle=None, weight=None, weighted=True):
    """Give one side the Maya ``angle`` (degrees) / ``weight``: a fixed (Free) handle (an automatic other side
    stays automatic: ``maya_tangents.settle``)."""
    old_a = _angle(kp, side, unit)
    a = math.radians(old_a if angle is None else float(angle))
    if weighted:
        w = _weight(kp, side, unit) if weight is None else float(weight)
        dx, dy = w * math.cos(a), w * math.sin(a)
    else:
        dx = _interval(fc, kp, side) / 3.0
        dy = dx * math.tan(a)
    if side == 0:
        kp.handle_left_type = 'FREE'
        kp.handle_left = (kp.co.x - dx, kp.co.y - dy * unit)
    else:
        kp.handle_right_type = 'FREE'
        kp.handle_right = (kp.co.x + dx, kp.co.y + dy * unit)
    set_side(fc, kp, side, "FIXED")


def _is_locked(fc, kp):
    from ..operators import maya_tangents
    return maya_tangents.is_locked(fc, kp)


def _weight_locked(fc, kp):
    from ..operators import graph_weights
    return any(abs(v[0] - kp.co.x) <= 1e-3 for v in graph_weights.locks(fc).values())


def _default_tangent_prefs(itt, ott, query, wt=None):
    """keyTangent -g: the Default In / Out Tangent and Default Tangent Weight (-wt) add-on prefs new keys and
    curves take (operators/graph_key_menu.after_insert, graph_weights.apply_default)."""
    from ..operators import graph_key_menu
    p = graph_key_menu._prefs()
    if query:
        tin, tout = graph_key_menu.default_tangents()
        names = {"STEPPED": "step", "STEPPED_NEXT": "stepnext"}
        out = []
        if itt:
            out.append(names.get(tin, tin.lower()))
        if ott:
            out.append(names.get(tout, tout.lower()))
        if wt:
            out.append(p is not None and p.default_tangent_weight == 'WEIGHTED')
        return out
    if p is None:
        return None
    if wt is not None:
        p.default_tangent_weight = 'WEIGHTED' if wt else 'NON_WEIGHTED'
    for prop, name in (("default_in_tangent", itt), ("default_out_tangent", ott)):
        if name is not None:
            try:
                setattr(p, prop, tangent_kind(name))
            except (TypeError, ValueError):
                pass
    return None


def keyTangent(*args, **kwargs):
    """Query or set key tangents: -itt / -ott (auto, spline, clamped, linear, flat, step, stepnext, plateau, fixed),
    -ia / -oa angles and -iw / -ow weights (Maya's (frame, value) space), -l lock, -wl weight lock, -wt weighted
    curve, -g the default tangents. Query returns one value per key (-wt: per curve); edit returns the number of
    curves changed. Like Maya, a locked key turns (or lengthens) its other side by the same amount when one side's
    angle (weight) is given; an unlocked (broken) key leaves the other side as it is, automatic types included."""
    f = _Flags("keyTangent", kwargs)
    query = f.get("query", "q", False)
    f.get("edit", "e", False)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    index = _indices(f.get("index", "index"))
    itt = f.get("inTangentType", "itt")
    ott = f.get("outTangentType", "ott")
    ia = f.get("inAngle", "ia")
    oa = f.get("outAngle", "oa")
    iw = f.get("inWeight", "iw")
    ow = f.get("outWeight", "ow")
    lock = f.get("lock", "l")
    wl = f.get("weightLock", "wl")
    wt = f.get("weightedTangents", "wt")
    glob = f.get("global", "g", False)
    f.get("absolute", "a", True)
    relative = f.get("relative", "r", False)
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("unify", "uni", False)
    f.get("stepNext", "sn", False)
    f.get("animation", "an", "keysOrObjects.")
    f.get("includeUpperBound", "iub", True)
    ix, iy = f.get("ix", "ix"), f.get("iy", "iy")
    ox, oy = f.get("ox", "ox"), f.get("oy", "oy")
    f.done()
    if glob:
        return _default_tangent_prefs(itt, ott, query, wt)
    from ..operators import graph_weights, maya_tangents
    groups = _curves(args, at, t, index)
    if query:
        out = []
        for ob, key, fc, pts in groups:
            if wt:
                out.append(bool(graph_weights.is_weighted(fc)))
                continue
            unit = _unit(key, ob)
            chars = maya_tangents._stored(fc, [p.co.x for p in fc.keyframe_points])
            for kp in pts:
                if itt:
                    out.append(side_name(fc, kp, 0, chars))
                if ott:
                    out.append(side_name(fc, kp, 1, chars))
                if ia:
                    out.append(_angle(kp, 0, unit))
                if oa:
                    out.append(_angle(kp, 1, unit))
                if iw:
                    out.append(_weight(kp, 0, unit))
                if ow:
                    out.append(_weight(kp, 1, unit))
                if lock:
                    out.append(_is_locked(fc, kp))
                if wl:
                    out.append(_weight_locked(fc, kp))
                for flag, side, comp in ((ix, 0, 0), (iy, 0, 1), (ox, 1, 0), (oy, 1, 1)):
                    if flag:
                        arm = _arm(kp, side, unit)
                        fps = bpy.context.scene.render.fps / bpy.context.scene.render.fps_base
                        out.append(arm[0] * 3.0 / fps if comp == 0 else arm[1] * 3.0)
        return out or None
    changed, touched = 0, []
    for ob, key, fc, pts in groups:
        if wt is not None:
            graph_weights.set_weighted(fc, bool(wt))
        weighted = graph_weights.is_weighted(fc)
        unit = _unit(key, ob)
        if wl is not None and pts:
            (graph_weights.lock_keys if wl else graph_weights.free_keys)(fc, pts)
        for kp in pts if (itt or ott or ia is not None or oa is not None or iw is not None or ow is not None
                          or lock is not None) else ():
            if itt is not None:
                set_side(fc, kp, 0, tangent_kind(itt))
            if ott is not None:
                set_side(fc, kp, 1, tangent_kind(ott))
            if lock is not None:
                maya_tangents.set_lock(fc, kp, bool(lock))
            old_a = [_angle(kp, 0, unit), _angle(kp, 1, unit)]
            old_w = [_weight(kp, 0, unit), _weight(kp, 1, unit)]
            ang = [None if v is None else float(v) for v in (ia, oa)]
            if relative:
                ang = [None if v is None else old_a[s] + v for s, v in enumerate(ang)]
            wts = [None if v is None else float(v) for v in (iw, ow)] if weighted else [None, None]
            if _is_locked(fc, kp):
                # a locked tangent turns both sides by the same angle (and, weighted, lengthens both alike)
                for vals, old in ((ang, old_a), (wts, old_w)):
                    if (vals[0] is None) != (vals[1] is None):
                        s = 0 if vals[0] is not None else 1
                        vals[1 - s] = old[1 - s] + vals[s] - old[s]
            for side, (a, w) in enumerate(zip(ang, wts)):
                if a is not None or w is not None:
                    _set_arm(fc, kp, side, unit, a, w, weighted)
        reapply(fc)
        changed += 1
        touched.append((ob, key))
    refresh(touched)
    return changed


# --- copyKey / pasteKey ----------------------------------------------------------------------------------------------

# the command clipboard: {"start": time origin, "span": copied length, "curves": [(node, key, unit, [record])]}
# record = (time from origin, Maya value, key type, interpolation, left type, right type, (left dx, dy Maya),
#           (right dx, dy Maya), stored in / out tangent chars)
_CLIP = {"start": 0.0, "span": 0.0, "curves": []}


def _record(fc, kp, origin, unit, chars, i):
    return (kp.co.x - origin, kp.co.y, kp.type, kp.interpolation, kp.handle_left_type, kp.handle_right_type,
            (kp.handle_left.x - kp.co.x, (kp.handle_left.y - kp.co.y) / unit),
            (kp.handle_right.x - kp.co.x, (kp.handle_right.y - kp.co.y) / unit),
            chars[2 * i], chars[2 * i + 1])


def copy_to_clipboard(targets, t, index=None):
    """Copy the keys of ``targets`` ([(object, [keys])]) in -time / -index; returns the number of curves copied."""
    from ..operators import maya_tangents
    a, b = _range(t)
    cb = _cb()
    curves = []
    for ob, keys in targets:
        for key in keys:
            fc = cb.fcurve(ob, key)
            if fc is None:
                continue
            pts = curve_points(fc, a, b, index)
            if pts:
                curves.append((ob, key, fc, pts))
    if not curves:
        return 0
    frames = [kp.co.x for *_x, pts in curves for kp in pts]
    if t is not None and math.isfinite(a):
        origin, span = a, b - a
    else:
        origin, span = min(frames), max(frames) - min(frames)
    clip = []
    for ob, key, fc, pts in curves:
        unit = _unit(key, ob)
        order = list(fc.keyframe_points)
        chars = maya_tangents._stored(fc, [p.co.x for p in order])
        recs = []
        for kp in pts:
            i = next(j for j, p in enumerate(order) if p == kp)
            r = list(_record(fc, kp, origin, unit, chars, i))
            r[1] = from_internal(key, kp.co.y, ob)
            recs.append(r)
        if len(pts) < len(order):
            # Maya: part of a curve pastes with the tangents it had (fixed) on the inner sides of its end keys
            for r, side in ((recs[0], 1), (recs[-1], 0)):
                r[4 + side] = 'FREE'
                r[8 + side] = "-"
        clip.append((ob.name, key, unit, [tuple(r) for r in recs]))
    _CLIP.update(start=origin, span=span, curves=clip)
    return len(clip)


def copyKey(*args, **kwargs):
    """Copy keys (all, or -time / -index) onto the clipboard; returns the number of curves copied."""
    f = _Flags("copyKey", kwargs)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    index = _indices(f.get("index", "index"))
    f.get("option", "o", "keys")
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("clipboard", "cb", "api")
    f.get("float", "f")
    f.get("includeUpperBound", "iub", True)
    f.get("forceIndependentEulerAngles", "fea", False)
    f.get("animation", "an", "keysOrObjects.")
    f.done()
    return copy_to_clipboard(_targets(args, at, "animated"), t, index)


def _ensure_curve(ob, key, frame, value):
    """The channel's F-curve (made by one kit key at ``frame`` when missing; returns (curve, made))."""
    cb = _cb()
    fc = cb.fcurve(ob, key)
    if fc is not None:
        return fc, False
    insert_key(ob, key, frame, value)
    return cb.fcurve(ob, key), True


def _paste_record(fc, at, rec, key, ob, unit, dv):
    from ..operators import maya_tangents
    y = to_internal(key, rec[1] + dv, ob)
    fc.keyframe_points.insert(at, y, options={'FAST'}, keyframe_type=rec[2])
    kp = _point_at(fc, at)
    if kp is None:
        return
    kp.co.y = y
    kp.interpolation = rec[3]
    kp.handle_left_type, kp.handle_right_type = rec[4], rec[5]
    kp.handle_left = (at + rec[6][0], y + rec[6][1] * unit)
    kp.handle_right = (at + rec[7][0], y + rec[7][1] * unit)
    for side, c in ((0, rec[8]), (1, rec[9])):
        kind = maya_tangents.KINDS.get(c)
        if kind is not None:
            maya_tangents.mark(fc, kp, kind, "IN" if side == 0 else "OUT")


def _remove_keys(fc, kps):
    """Remove keys of ``fc``, last first: a removal shifts the keys after it, so earlier references stay valid."""
    for kp in sorted(kps, key=lambda p: -p.co.x):
        fc.keyframe_points.remove(kp, fast=True)


def pasteKey(*args, **kwargs):
    """Paste the clipboard at -time (default: the current time) + -timeOffset; -option insert (default: keys after
    the paste time move right by the pasted length), merge, replace (the pasted range's keys go first),
    replaceCompletely. Clipboard curves go onto the same attributes, or in order onto -attribute's.
    Returns the number of curves pasted."""
    f = _Flags("pasteKey", kwargs)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    option = f.get("option", "o", "insert")
    to = float(f.get("timeOffset", "to", 0.0))
    vo = float(f.get("valueOffset", "vo", 0.0))
    copies = max(1, int(f.get("copies", "c", 1)))
    f.get("float", "f")
    f.get("connect", None, False)
    f.get("clipboard", "cb", "api")
    f.get("matchByName", "mn", False)
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("animation", "an", "keysOrObjects.")
    f.get("includeUpperBound", "iub", True)
    f.done()
    clip = _CLIP["curves"]
    if not clip:
        raise RuntimeError("pasteKey: the clipboard is empty")
    scene = bpy.context.scene
    times = _times(t)
    base = times[0] if times else scene.frame_current + scene.frame_subframe
    span = float(_CLIP["span"])
    length = copies * (span + to) if option == "insert" else 0.0
    explicit = at is not None
    pairs = []
    for ob, keys in _targets(args, at, "keyable" if explicit else "animated"):
        if explicit:
            pairs += [(ob, key, clip[i % len(clip)]) for i, key in enumerate(keys)]
        else:
            pairs += [(ob, c[1], c) for c in clip]          # each copied curve onto the same attribute
    n, touched = 0, []
    for ob, key, (_src, _skey, _u, recs) in pairs:
        unit = _unit(key, ob)
        start = base + to + recs[0][0]
        fc, made = _ensure_curve(ob, key, start, recs[0][1] + vo)
        if fc is None:
            continue
        pts = list(fc.keyframe_points)
        if made or option == "replaceCompletely":
            _remove_keys(fc, pts)
        elif option == "insert":
            _remove_keys(fc, [p for p in pts if abs(p.co.x - base) <= EPS])
            for kp in fc.keyframe_points:
                if kp.co.x > base + EPS:
                    kp.co.x += length
                    kp.handle_left.x += length
                    kp.handle_right.x += length
        elif option == "replace":
            hi = base + to + copies * (span + to)
            _remove_keys(fc, [p for p in pts if base - EPS <= p.co.x <= hi + EPS])
        placed = []
        for k in range(copies):
            origin = base + to + k * (span + to)
            for rec in recs:
                x = origin + rec[0]
                if any(abs(x - p) <= EPS for p in placed):
                    continue
                _paste_record(fc, x, rec, key, ob, unit, vo)
                placed.append(x)
        reapply(fc)
        n += 1
        touched.append((ob, key))
    refresh(touched)
    return n


# --- scaleKey --------------------------------------------------------------------------------------------------------

def scaleKey(*args, **kwargs):
    """Scale key times about -timePivot by -timeScale and values about -valuePivot by -valueScale (Maya units);
    keys in -time / -index (all by default). Returns the number of curves scaled."""
    f = _Flags("scaleKey", kwargs)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    index = _indices(f.get("index", "index"))
    ts = float(f.get("timeScale", "ts", 1.0))
    tp = float(f.get("timePivot", "tp", 0.0))
    vs = float(f.get("valueScale", "vs", 1.0))
    vp = float(f.get("valuePivot", "vp", 0.0))
    f.get("floatScale", "fs", 1.0)
    f.get("floatPivot", "fp", 0.0)
    only = f.get("scaleSpecifiedKeys", "ssk", True)
    ns = f.get("newStartTime", "nst")
    ne = f.get("newEndTime", "net")
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("animation", "an", "keysOrObjects.")
    f.get("includeUpperBound", "iub", True)
    f.done()
    groups = _curves(args, at, t, index)
    shift = 0.0
    if ns is not None and ne is not None:
        # -newStartTime / -newEndTime: the keys' span maps onto [start, end]
        frames = [kp.co.x for *_x, pts in groups for kp in pts]
        if frames and max(frames) - min(frames) > EPS:
            ts = (float(ne) - float(ns)) / (max(frames) - min(frames))
            tp, shift = min(frames), float(ns) - min(frames)
    n, touched = 0, []
    for ob, key, fc, pts in groups:
        if not pts:
            continue
        ids = {kp.as_pointer() for kp in pts}
        first, last = min(kp.co.x for kp in pts), max(kp.co.x for kp in pts)
        new_first = tp + (first - tp) * ts + shift
        new_last = tp + (last - tp) * ts + shift
        pivot = to_internal(key, vp, ob)
        for kp in list(fc.keyframe_points):
            if kp.as_pointer() in ids:
                x = tp + (kp.co.x - tp) * ts + shift
                y = pivot + (kp.co.y - pivot) * vs
                lx, ly = (kp.handle_left.x - kp.co.x) * ts, (kp.handle_left.y - kp.co.y) * vs
                rx, ry = (kp.handle_right.x - kp.co.x) * ts, (kp.handle_right.y - kp.co.y) * vs
                kp.co = (x, y)
                kp.handle_left = (x + lx, y + ly)
                kp.handle_right = (x + rx, y + ry)
            elif not only:
                d = (new_first - first) if kp.co.x < first else (new_last - last)
                kp.co.x += d
                kp.handle_left.x += d
                kp.handle_right.x += d
        reapply(fc)
        n += 1
        touched.append((ob, key))
    refresh(touched)
    return n


# --- setInfinity -----------------------------------------------------------------------------------------------------

_INFINITY = {"constant": "CONSTANT", "linear": "LINEAR", "cycle": "CYCLE", "cycleRelative": "CYCLE_OFFSET",
             "oscillate": "OSCILLATE"}
_CYCLE_NAMES = {'REPEAT': "cycle", 'REPEAT_OFFSET': "cycleRelative", 'MIRROR': "oscillate"}


def _infinity_name(fc, side):
    from ..operators import maya_tangents
    cyc = next((m for m in fc.modifiers if m.type == 'CYCLES'), None)
    mode = getattr(cyc, "mode_before" if side == 0 else "mode_after", 'NONE') if cyc is not None else 'NONE'
    if mode != 'NONE':
        return _CYCLE_NAMES.get(mode, "cycle")
    return "linear" if maya_tangents.linear_sides(fc)[side] else "constant"


def setInfinity(*args, **kwargs):
    """-preInfinite / -postInfinite: constant, linear, cycle, cycleRelative, oscillate (query: one name per curve and
    flag). Returns None."""
    f = _Flags("setInfinity", kwargs)
    query = f.get("query", "q", False)
    f.get("edit", "e", False)
    at = f.get("attribute", "at")
    pri = f.get("preInfinite", "pri")
    poi = f.get("postInfinite", "poi")
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("time", "t")
    f.get("index", "index")
    f.get("float", "f")
    f.get("animation", "an", "keysOrObjects.")
    f.done()
    groups = _curves(args, at, None)
    if query:
        out = []
        for _ob, _key, fc, _p in groups:
            if pri or not (pri or poi):
                out.append(_infinity_name(fc, 0))
            if poi or not (pri or poi):
                out.append(_infinity_name(fc, 1))
        return out or None
    from ..operators import graph_keys, maya_tangents
    modes = []
    for side, v in (("PRE", pri), ("POST", poi)):
        if v is not None:
            if v not in _INFINITY:
                raise ValueError(f"setInfinity: invalid infinity type '{v}' (constant, linear, cycle, "
                                 "cycleRelative, oscillate)")
            modes.append((side, _INFINITY[v]))
    touched = []
    for ob, key, fc, _p in groups:
        for side, mode in modes:
            graph_keys.set_infinity(fc, side, mode)
        fc.update()
        maya_tangents.apply(fc)       # the end keys' outer tangents (Linear infinity follows them)
        touched.append((ob, key))
    refresh(touched)
    return None


# --- bakeResults -----------------------------------------------------------------------------------------------------

def _frames(t, sample):
    scene = bpy.context.scene
    if t is None:
        a, b = (scene.frame_preview_start, scene.frame_preview_end) if scene.use_preview_range else \
            (scene.frame_start, scene.frame_end)
    else:
        a, b = _range(t)
    sample = float(sample) if sample else 1.0
    out, x = [], float(a)
    while x <= b + EPS:
        out.append(x)
        x += sample
    return out


def bakeResults(*args, **kwargs):
    """Key the channels (-attribute, else every keyable one) at every -sampleBy frame of -time (default: the playback
    range) with the values they evaluate to (constraints, expressions, drivers included). Keys outside the range
    go unless -preserveOutsideKeys. Returns the number of channels baked."""
    f = _Flags("bakeResults", kwargs)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    sample = f.get("sampleBy", "sb", 1.0)
    keep_outside = f.get("preserveOutsideKeys", "pok", False)
    f.get("simulation", "sm", False)
    f.get("disableImplicitControl", "dic", True)
    f.get("sparseAnimCurveBake", "sac", False)
    f.get("removeBakedAttributeFromLayer", "ral", False)
    f.get("removeBakedAnimFromLayer", "rba", False)
    f.get("bakeOnOverrideLayer", "bol", False)
    f.get("minimizeRotation", "mr", True)
    f.get("controlPoints", "cp", False)
    f.get("shape", "s", True)
    f.get("hierarchy", "hi", "none")
    f.get("oversamplingRate", "osr", 1)
    f.get("smart", "sr", False)
    f.get("resolveWithoutLayer", "rwl", None)
    f.get("destinationLayer", "dl", None)
    f.get("includeUpperBound", "iub", True)
    f.get("float", "f")
    f.get("index", "index")
    f.done()
    from . import cmds_rig_common as rig
    from .cmds_shim import _get_key
    names = list(_flatten(args)) or None
    joints = []
    if names:
        joints = [rig.find_joint(n) for n in names if isinstance(n, str) and "." not in n
                  and bpy.data.objects.get(n.rsplit("|", 1)[-1]) is None and rig.find_joint(n) is not None]
        names = [n for n in names if not (isinstance(n, str) and "." not in n
                                          and bpy.data.objects.get(n.rsplit("|", 1)[-1]) is None
                                          and rig.find_joint(n) is not None)]
    frames = _frames(t, sample)
    if not frames:
        return 0
    n_joints = _bake_joints(joints, at, frames, keep_outside) if joints else 0
    if joints and not names:
        return n_joints
    targets = [(ob, [k for k in keys if not _cb().is_locked(ob, k)])
               for ob, keys in _targets(names if names is not None else args, at, "keyable")]
    scene = bpy.context.scene
    keep = (scene.frame_current, scene.frame_subframe)
    samples = {}
    for x in frames:
        scene.frame_set(int(math.floor(x)), subframe=x - math.floor(x))
        bpy.context.view_layer.update()
        for ob, keys in targets:
            con = rig.constrained_values(ob)
            for key in keys:
                v = con[key] if key in con else _get_key(ob, key)
                samples.setdefault((ob.name, key), []).append((x, float(v)))
    n = 0
    a, b = frames[0], frames[-1]
    cb = _cb()
    for ob, keys in targets:
        for key in keys:
            fc = cb.fcurve(ob, key)
            if fc is not None:
                lo, hi = (a, b) if keep_outside else (-math.inf, math.inf)
                for kp in sorted((p for p in fc.keyframe_points if lo - EPS <= p.co.x <= hi + EPS),
                                 key=lambda p: -p.co.x):
                    fc.keyframe_points.remove(kp, fast=True)
            for x, v in samples[(ob.name, key)]:
                insert_key(ob, key, x, v)
            n += 1
    scene.frame_set(keep[0], subframe=keep[1])
    refresh([(ob, k) for ob, keys in targets for k in keys])
    return n + n_joints


_JOINT_GROUPS = {"t": "location", "r": "rotation", "s": "scale"}


def _local(arm, pb, pose):
    """The bone's local (basis) matrix of its evaluated pose, or of ``pose`` ({bone name: pose matrix}) where the
    bone or its parent has one there."""
    m = pose.get(pb.name, pb.matrix)
    par = pb.parent
    if par is None or par.name not in pose:
        return arm.convert_space(pose_bone=pb, matrix=m, from_space='POSE', to_space='LOCAL')
    rest = par.bone.matrix_local.inverted() @ pb.bone.matrix_local
    return (pose[par.name] @ rest).inverted() @ m


def _bake_joints(joints, at, frames, keep_outside):
    """bakeResults on joints (pose bones): Blender's visual keying. Each frame's evaluated local pose (IK and
    constraints included) is keyed on the bone's own channels, a whole translate / rotate / scale group when any of
    its attributes is named (Maya rx ry rz -> the bone's rotation). Returns the number of Maya channels baked."""
    attrs = [str(a) for a in _flatten([at])] if at is not None else ["tx", "ty", "tz", "rx", "ry", "rz",
                                                                     "sx", "sy", "sz"]
    short = {"translateX": "tx", "translateY": "ty", "translateZ": "tz", "rotateX": "rx", "rotateY": "ry",
             "rotateZ": "rz", "scaleX": "sx", "scaleY": "sy", "scaleZ": "sz", "translate": "t", "rotate": "r",
             "scale": "s"}
    groups = sorted({short.get(a, a)[0] for a in attrs if short.get(a, a)[:1] in _JOINT_GROUPS})
    if not groups:
        return 0
    from ..operators import ik_rp
    scene = bpy.context.scene
    keep = (scene.frame_current, scene.frame_subframe)
    samples = {}
    for x in frames:
        scene.frame_set(int(math.floor(x)), subframe=x - math.floor(x))
        bpy.context.view_layer.update()
        straight = {}
        for arm, bone in joints:
            if arm.name not in straight:
                straight[arm.name] = ik_rp.straight_out_of_reach(arm)      # Maya: out of reach = straight
            pb = arm.pose.bones[bone.name]
            samples.setdefault((arm.name, bone.name), []).append((x, _local(arm, pb, straight[arm.name])))
    a, b = frames[0], frames[-1]
    n = 0
    for arm, bone in joints:
        pb = arm.pose.bones[bone.name]
        paths = []
        for g in groups:
            if g == "t":
                paths.append("location")
            elif g == "s":
                paths.append("scale")
            else:
                paths.append({"QUATERNION": "rotation_quaternion",
                              "AXIS_ANGLE": "rotation_axis_angle"}.get(pb.rotation_mode, "rotation_euler"))
        act = arm.animation_data.action if arm.animation_data else None
        if act is not None:
            from .. import compat
            want = {f'pose.bones["{bone.name}"].{path}' for path in paths}
            for fc in list(compat.action_fcurves(act) or ()):
                if fc.data_path in want:
                    lo, hi = (a, b) if keep_outside else (-math.inf, math.inf)
                    for kp in sorted((p for p in fc.keyframe_points if lo - EPS <= p.co.x <= hi + EPS),
                                     key=lambda p: -p.co.x):
                        fc.keyframe_points.remove(kp, fast=True)
        prev = None
        for x, m in samples[(arm.name, bone.name)]:
            loc, rot, sca = m.decompose()
            if "location" in paths:
                pb.location = loc
            if "scale" in paths:
                pb.scale = sca
            if pb.rotation_mode == 'QUATERNION':
                pb.rotation_quaternion = rot
            elif pb.rotation_mode == 'AXIS_ANGLE':
                ax, ang = rot.to_axis_angle()
                pb.rotation_axis_angle = (ang, *ax)
            else:
                pb.rotation_euler = rot.to_euler(pb.rotation_mode, prev if prev is not None else pb.rotation_euler)
                prev = pb.rotation_euler.copy()
            for path in paths:
                pb.keyframe_insert(path, frame=x)
        n += 3 * len(groups)
    scene.frame_set(keep[0], subframe=keep[1])
    return n


# --- expression ------------------------------------------------------------------------------------------------------

EXPR_PROP = "allset_expressions"      # Scene[...] = {name: {"s": text, "o": default object, "drivers": [[ob, key]]}}
_FUNCS = {"sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sqrt", "abs", "floor", "ceil", "min", "max", "pow",
          "exp", "log", "log10", "sinh", "cosh", "tanh", "hypot", "round", "trunc", "degrees", "radians", "fmod"}
_RENAME = {"deg_to_rad": "radians", "rad_to_deg": "degrees", "trunc": "trunc", "sign": "sign"}
_TOKEN = re.compile(r"\s*(?:(\d+\.\d*(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?|\d+(?:[eE][-+]?\d+)?)"
                    r"|([A-Za-z_][\w|:]*(?:\.[A-Za-z_]\w*)?)|(\S))")


def _registry(create=False):
    scene = bpy.context.scene
    if EXPR_PROP not in scene:
        if not create:
            return {}
        scene[EXPR_PROP] = {}
    return scene[EXPR_PROP]


def _expr_name(name):
    reg = _registry()
    base = str(name) if name else "expression"
    if name and base not in reg:
        return base
    stem = re.sub(r"\d+$", "", base) or "expression"
    i = 1
    while f"{stem}{i}" in reg:
        i += 1
    return f"{stem}{i}"


def _linear(key, ob):
    """(a, b): internal = a * Maya value + b for channel ``key``."""
    b = float(to_internal(key, 0.0, ob))
    return float(to_internal(key, 1.0, ob)) - b, b


def _num(x):
    return repr(float(x))


def _attr_ref(text, default):
    """(object, Channel Box key) of an expression's attribute reference ``node.attr`` (or ``attr`` on the
    expression's -object), None when it isn't one."""
    if "." in text:
        node, attr = text.rsplit(".", 1)
        try:
            ob = _object(node)
        except (ValueError, KeyError, RuntimeError):
            return None
    elif default is not None:
        ob, attr = default, text
    else:
        return None
    keys = channel_keys(ob, attr)
    if not keys or len(keys) != 1:
        return None
    return ob, keys[0]


def _translate(rhs, default, variables, fps):
    """Maya expression right-hand side -> Blender simple driver expression (variables added to ``variables``:
    [(name, object, key)]), in Maya units."""
    out = []
    pos = 0
    rhs = rhs.strip()
    while pos < len(rhs):
        m = _TOKEN.match(rhs, pos)
        if m is None:
            break
        pos = m.end()
        num, ident, sym = m.groups()
        if num is not None:
            out.append(num)
        elif ident is not None:
            if ident == "frame":
                out.append("frame")
            elif ident == "time":
                out.append(f"(frame/{_num(fps)})")
            elif ident in _FUNCS or ident in _RENAME:
                out.append(_RENAME.get(ident, ident))
            elif ident == "PI" or ident == "pi":
                out.append("pi")
            else:
                ref = _attr_ref(ident, default)
                if ref is None:
                    raise ValueError(f"expression: unknown name '{ident}'")
                ob, key = ref
                name = f"v{len(variables)}"
                variables.append((name, ob, key))
                a, b = _linear(key, ob)
                # the variable reads Blender's value: back to Maya units
                out.append(f"(({name}-{_num(b)})/{_num(a)})")
        elif sym in ("{", "}"):
            continue
        else:
            out.append(sym)
    return "".join(out)


def _statements(text):
    body = re.sub(r"//[^\n]*", "", str(text))
    return [s.strip() for s in re.split(r"[;\n]", body) if s.strip()]


def _add_expression_driver(ob, key, expr_text, variables):
    cb = _cb()
    path, idx, _kind = cb.channel_path(key, ob)
    try:
        ob.driver_remove(path, idx)
    except (TypeError, RuntimeError):
        pass
    fc = ob.driver_add(path, idx) if idx is not None and idx >= 0 else ob.driver_add(path)
    for m in list(fc.modifiers):
        fc.modifiers.remove(m)
    d = fc.driver
    d.type = 'SCRIPTED'
    for name, src, skey in variables:
        var = d.variables.new()
        var.name = name
        var.type = 'SINGLE_PROP'
        spath, sidx, _k = cb.channel_path(skey, src)
        var.targets[0].id = src
        var.targets[0].data_path = spath + (f"[{sidx}]" if sidx is not None and sidx >= 0 else "")
    a, b = _linear(key, ob)
    d.expression = f"({expr_text})*{_num(a)}+{_num(b)}" if (a, b) != (1.0, 0.0) else expr_text
    return fc


def expression(*args, **kwargs):
    """``expression -s "pCube1.translateY = frame * 0.5;"``: each ``node.attr = ...;`` statement drives that channel
    (a Blender driver with a simple expression; ``frame``, ``time`` = seconds, math functions, attributes as driver
    variables). Returns the expression's name (expression1, ...); -q -s gives its text back."""
    f = _Flags("expression", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    text = f.get("string", "s")
    obj = f.get("object", "o")
    name = f.get("name", "n")
    f.get("alwaysEvaluate", "ae", 1)
    f.get("unitConversion", "uc", "all")
    f.get("animated", "an", 0)
    f.get("attribute", "a")
    f.get("safe", "sf", False)
    f.get("shortNames", "sn", False)
    f.get("timeDependent", "td", False)
    f.done()
    node = next(iter(_flatten(args)), None)
    if query or edit:
        reg = _registry()
        target = str(node or name or "")
        if target not in reg:
            raise ValueError(f"No expression named '{target}'")
        if query:
            if text or not obj:
                return str(reg[target].get("s", ""))
            return str(reg[target].get("o", ""))
        _remove_expression(target)
        name = target
    if text is None:
        raise TypeError("expression: -string is required")
    default = _object(obj) if obj else None
    scene = bpy.context.scene
    fps = scene.render.fps / scene.render.fps_base
    drivers = []
    for st in _statements(text):
        lhs, sep, rhs = st.partition("=")
        if not sep or rhs.startswith("="):
            raise ValueError(f"expression: unsupported statement '{st}' (only 'node.attr = ...;')")
        ref = _attr_ref(lhs.strip(), default)
        if ref is None:
            raise ValueError(f"expression: unknown attribute '{lhs.strip()}'")
        ob, key = ref
        variables = []
        _add_expression_driver(ob, key, _translate(rhs, default, variables, fps), variables)
        drivers.append([ob.name, key])
    out = _expr_name(name)
    reg = _registry(create=True)
    reg[out] = {"s": str(text), "o": default.name if default is not None else "", "drivers": drivers}
    bpy.context.view_layer.update()
    return out


def _remove_expression(name):
    reg = _registry()
    entry = reg.get(name)
    if entry is None:
        return
    cb = _cb()
    for obname, key in entry.get("drivers", ()):
        ob = bpy.data.objects.get(obname)
        if ob is not None:
            path, idx, _k = cb.channel_path(key, ob)
            try:
                ob.driver_remove(path, idx)
            except (TypeError, RuntimeError):
                pass
    del reg[name]


# --- setDrivenKeyframe -----------------------------------------------------------------------------------------------

SDK_PROP = "allset_sdk_tangents"      # ID[...] = {"<driver curve path>|<index>": {"<x>": "<in><out> kind chars"}}


def _sdk_tangents(fc, x, kinds):
    """Remember the -itt / -ott of the driven key at ``x`` and write the curve's handles (Maya's Hermite thirds)."""
    from ..operators import maya_tangents
    owner = fc.id_data
    k = f"{fc.data_path}|{fc.array_index}"
    if kinds != (None, None):
        if SDK_PROP not in owner:
            owner[SDK_PROP] = {}
        table = owner[SDK_PROP]
        entry = dict(table.get(k, {}))
        entry[f"{x:.6f}"] = "".join(maya_tangents.CHARS.get(kd or "AUTO", "A") for kd in kinds)
        table[k] = entry
    entry = owner.get(SDK_PROP, {}).get(k) if SDK_PROP in owner else None
    if not entry:
        return
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    times = [p.co.x for p in pts]
    values = [p.co.y for p in pts]
    kinds_all = []
    for p in pts:
        c = entry.get(f"{p.co.x:.6f}", "AA")
        kinds_all.append(tuple(maya_tangents.KINDS.get(ch, "AUTO") for ch in c))
    pairs = maya_tangents.solve(times, values, kinds_all)
    for p, (lx, ly, rx, ry) in zip(pts, maya_tangents.handles_of(times, values, pairs)):
        p.interpolation = 'BEZIER'
        p.handle_left_type = p.handle_right_type = 'FREE'
        p.handle_left = (lx, ly)
        p.handle_right = (rx, ry)


def setDrivenKeyframe(*args, **kwargs):
    """``setDrivenKeyframe driven.attr -cd driver.attr [-dv x] [-v y] [-itt / -ott]``: one key on the driven
    channel's Set Driven Key curve (the kit's, ``operators/driven_key_drivers.set_key``) at the driver value
    ``x`` (default: its current value) with the driven value ``y`` (default: its current value). The channels keep
    their values. Returns None."""
    f = _Flags("setDrivenKeyframe", kwargs)
    cd = f.get("currentDriver", "cd")
    dr = f.get("driver", "dr")
    dv = f.get("driverValue", "dv")
    v = f.get("value", "v")
    at = f.get("attribute", "at")
    itt = f.get("inTangentType", "itt")
    ott = f.get("outTangentType", "ott")
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("insert", "i", False)
    f.get("insertBlend", "ib", False)
    f.get("query", "q", False)
    f.done()
    from ..operators import driven_key_drivers
    from .cmds_shim import _get_key, _set_key
    driver = cd or dr
    if isinstance(driver, (list, tuple)):
        driver = driver[0]
    if not driver:
        raise TypeError("setDrivenKeyframe: -currentDriver node.attr is required")
    dob, dname = _split_attr(driver)
    dkeys = channel_keys(dob, dname)
    if not dkeys or len(dkeys) != 1:
        raise ValueError(f"setDrivenKeyframe: '{driver}' is not a single attribute")
    dkey = dkeys[0]
    driven = []
    for ob, keys in _targets(args, at, "keyable"):
        driven += [(ob, k) for k in keys]
    kinds = (tangent_kind(itt) if itt is not None else None, tangent_kind(ott) if ott is not None else None)
    old_driver = _get_key(dob, dkey)
    if dv is not None:
        _set_key(dob, dkey, float(dv))
    for ob, key in driven:
        old = _get_key(ob, key)
        if v is not None:
            _set_key(ob, key, float(v))
        fc = driven_key_drivers.set_key(ob, key, dob, dkey)
        from ..operators.driven_key_channels import input_x
        _sdk_tangents(fc, input_x(fc), kinds)
        if v is not None:
            _set_key(ob, key, old)
        from .cmds_rig_common import release_sdk
        release_sdk(ob, [key])       # a setAttr value held on the driven channel is keyed now
    if dv is not None:
        _set_key(dob, dkey, old_driver)
    bpy.context.view_layer.update()
    return None


# --- pathAnimation ---------------------------------------------------------------------------------------------------

def _is_curve(ob):
    return ob is not None and ob.type == 'CURVE'


def pathAnimation(*args, **kwargs):
    """Attach to Motion Path (``operators/motion_path_228.attach``): the objects (else the selection minus the
    curve) follow -curve (else the selected curve) from -startTimeU to -endTimeU (only start: one key; neither: the
    playback range); -fractionMode = by arc length, else by the curve parameter; -follow with -followAxis /
    -upAxis (Maya local axes, default y / z like Maya's command), -inverseFront / -inverseUp. Returns the motionPath
    node name (one object) or the names (several)."""
    f = _Flags("pathAnimation", kwargs)
    query = f.get("query", "q", False)
    f.get("edit", "e", False)
    crv = f.get("curve", "c")
    stu = f.get("startTimeU", "stu")
    etu = f.get("endTimeU", "etu")
    frac = f.get("fractionMode", "fm", False)
    follow = f.get("follow", "f", False)
    # the command leaves the motionPath node's own defaults: front axis Y, up axis Z (the Attach to Motion Path
    # menu item passes its option box's X / Y)
    fa = str(f.get("followAxis", "fa", "y")).upper()
    ua = str(f.get("upAxis", "ua", "z")).upper()
    if not follow and "followAxis" not in kwargs and "fa" not in kwargs:
        fa, ua = "X", "Y"            # no follow: the axes turn nothing (the kit's attach reads them anyway)
    inv_f = f.get("inverseFront", "if", False)
    inv_u = f.get("inverseUp", "iu", False)
    wut = f.get("worldUpType", "wut", "vector")
    wu = f.get("worldUpVector", "wu", (0.0, 1.0, 0.0))
    f.get("worldUpObject", "wuo")
    f.get("bank", "b", False)
    f.get("bankScale", "bs", 1.0)
    f.get("bankThreshold", "bt", 90.0)
    f.get("useNormal", "un", False)
    f.get("name", "n")
    f.get("startU", "su")
    f.get("endU", "eu")
    f.done()
    from ..operators import motion_path_228 as mp
    from .cmds_shim import _selection
    names = list(_flatten(args)) or _selection()
    obs = [_object(n) for n in names]
    if query:
        c = next((mp.find(o) for o in obs if mp.find(o) is not None), None)
        return c.target.name if c is not None and crv else (c.name if c is not None else None)
    cob = _object(crv) if crv else next((o for o in obs if _is_curve(o)), None)
    if not _is_curve(cob):
        raise RuntimeError("pathAnimation: no curve given or selected")
    obs = [o for o in obs if o != cob]
    if not obs:
        raise RuntimeError("pathAnimation: no object to animate")
    if stu is not None and etu is not None:
        rng, start, end = 'START_END', float(stu), float(etu)
    elif stu is not None:
        rng, start, end = 'START', float(stu), float(stu)
    else:
        rng, start, end = 'TIME_SLIDER', 1.0, 1.0
    from .. import axis_display
    if follow and wut in ("vector", "scene"):
        # Maya's world up vector = the curve's Z Up twist when it is the scene's up axis (Blender Z): the up axis is
        # world up projected off the path's tangent. Other up vectors keep Blender's own roll rule.
        from mathutils import Vector
        from .cmds_shim import from_maya
        up_vec = Vector(from_maya(wu if wut == "vector" else (0.0, 1.0, 0.0), "LOC"))
        if up_vec.length > 1e-9 and up_vec.normalized().z > 1.0 - 1e-6:
            cob.data.twist_mode = 'Z_UP'
    (front, sf), (up, su) = axis_display.blender_axis(fa), axis_display.blender_axis(ua)   # Y-up: Maya z = -Blender y
    made = mp.attach(bpy.context, obs, cob, time_range=rng, start=start, end=end, parametric=not frac,
                     follow=bool(follow), front=front, up=up, inverse_front=bool(inv_f) != (sf < 0),
                     inverse_up=bool(inv_u) != (su < 0))
    bpy.context.view_layer.update()
    refresh([])
    return made[0].name if len(made) == 1 else [c.name for c in made]


__all__ = ["keyTangent", "copyKey", "pasteKey", "scaleKey", "setInfinity", "bakeResults", "expression",
           "setDrivenKeyframe", "pathAnimation"]
