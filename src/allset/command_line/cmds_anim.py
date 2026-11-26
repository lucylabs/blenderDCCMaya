# SPDX-License-Identifier: GPL-3.0-or-later
"""``maya.cmds`` time and key commands of the kit's look-alike (Issue #115): currentTime, setKeyframe (-itt / -ott,
-insert, -breakdown), cutKey, keyframe (-index / -name / -eval / -breakdown), playbackOptions; the Maya tangent type of
a key side (``set_side`` / ``side_name``). More key commands: cmds_anim_ops.py.

Maya's behaviour: return values (setKeyframe = keys set, cutKey /
keyframe -e = curves changed, cutKey -clear = 0), values in Maya units / degrees, a keyed attribute takes its curve's
value at the current time. Keys go on the Channel Box channels' F-curves (``ui/cb_keys.py``) with the kit's
default tangents (``graph_key_menu.after_insert``). Maya's animation range = the scene frame range,
its playback range = the preview range.
"""

import math

import bpy

from .cmds_shim import (_Flags, _cb, _flatten, _object, _selection, _split_attr, channel_keys, from_internal,
                        to_internal)

EPS = 1e-4


def currentTime(*args, **kwargs):
    f = _Flags("currentTime", kwargs)
    query = f.get("query", "q", False)
    f.get("edit", "e", False)
    f.get("update", "u", True)
    f.done()
    scene = bpy.context.scene
    if query or not args:
        return float(scene.frame_current) + scene.frame_subframe
    t = float(args[0])
    scene.frame_set(int(math.floor(t)), subframe=t - math.floor(t))
    return t


# --- targets ---------------------------------------------------------------------------------------------------------

def _all_keys(ob):
    cb = _cb()
    return [c[0] for c in cb.MAIN if cb.has_channel(ob, c[0])] + [cb.CUSTOM_PREFIX + k for k in cb.custom_keys(ob)]


def _attr_keys(ob, attrs):
    out = []
    for a in attrs:
        keys = channel_keys(ob, str(a))
        if keys is None:
            raise ValueError(f"No attribute '{a}' on {ob.name}")
        out += [k for k in keys if k not in out]
    return out


def _targets(args, at, mode):
    """[(object, [channel keys])]: ``node.attr`` names that attribute, else ``at`` or (``mode``) every keyable
    channel ("keyable") / every animated channel ("animated")."""
    names = list(_flatten(args))
    if not names:
        names = _selection()
        if not names:
            raise RuntimeError("Nothing selected")
    attrs = list(_flatten([at])) if at is not None else None
    out = []
    for n in names:
        if isinstance(n, str) and "." in n.rsplit("|", 1)[-1]:
            ob, attr = _split_attr(n)
            out.append((ob, _attr_keys(ob, [attr])))
            continue
        ob = _object(n)
        if attrs:
            keys = _attr_keys(ob, attrs)
        elif mode == "keyable":
            from ..operators import time_keys
            keys = time_keys.keyable_channels(ob)
        else:
            keys = [k for k in _all_keys(ob) if _cb().fcurve(ob, k) is not None]
        out.append((ob, keys))
    return out


def _times(t):
    """Maya -time: a frame, a list of frames, a (start, end) range or "start:end"."""
    if t is None:
        return None
    if isinstance(t, str):
        a, _, b = t.partition(":")
        return [float(a), float(b or a)]
    return [float(x) for x in _flatten([t])]


def _range(t):
    v = _times(t)
    if v is None:
        return -math.inf, math.inf
    return (v[0], v[0]) if len(v) == 1 else (min(v), max(v))


def _internal_value(ob, key):
    path, idx, kind = _cb().channel_path(key, ob)
    if kind == "VIS":
        return 1.0 if ob.hide_viewport else 0.0
    if kind == "CUSTOM":
        return float(ob[key[len(_cb().CUSTOM_PREFIX):]])
    return getattr(ob, path)[idx]


def refresh(touched):
    """Each keyed channel takes its curve's value at the current time (Maya evaluates the animCurve)."""
    scene = bpy.context.scene
    frame = scene.frame_current + scene.frame_subframe
    cb = _cb()
    for ob, key in touched:
        fc = cb.fcurve(ob, key)
        if fc is None or not len(fc.keyframe_points):
            continue
        value = fc.evaluate(frame)
        path, idx, kind = cb.channel_path(key, ob)
        if kind == "VIS":
            ob.hide_viewport = value >= 0.5
        elif kind == "CUSTOM":
            name = key[len(cb.CUSTOM_PREFIX):]
            ob[name] = type(ob[name])(value) if not isinstance(ob[name], bool) else value >= 0.5
        else:
            getattr(ob, path)[idx] = value


def _point_at(fc, frame):
    return next((kp for kp in fc.keyframe_points if abs(kp.co.x - frame) < EPS), None)


def _move_value(kp, y):
    dy = y - kp.co.y
    kp.co.y = y
    kp.handle_left.y += dy
    kp.handle_right.y += dy


def insert_key(ob, key, frame, value=None, breakdown=False):
    """One Maya key on channel ``key`` at ``frame`` (``value`` in Maya units, None = the current value)."""
    from ..operators import anim_layers, graph_key_menu
    cb = _cb()
    path, idx, kind = cb.channel_path(key, ob)
    if kind == "CUSTOM" and isinstance(ob.get(key[len(cb.CUSTOM_PREFIX):]), str):
        return False
    keytype = 'BREAKDOWN' if breakdown else 'KEYFRAME'
    scene = bpy.context.scene
    if anim_layers.has_layers(ob):
        if value is not None or abs(frame - scene.frame_current) > EPS:
            raise RuntimeError(f"{ob.name} is in an animation layer: key it at the current time without -value")
        return bool(cb.keyframe(ob, key, keytype))
    internal = _internal_value(ob, key) if value is None else to_internal(key, value, ob)
    if not ob.keyframe_insert(path, index=idx, frame=frame, keytype=keytype):
        return False
    fc = cb.fcurve(ob, key)
    kp = _point_at(fc, frame) if fc is not None else None
    if kp is not None and abs(kp.co.y - internal) > 1e-9:
        _move_value(kp, internal)
    if fc is not None:
        fc.update()             # Blender's own handles first: after_insert then writes Maya's (fc.update redoes them)
    graph_key_menu.after_insert(ob, path, idx, frame)
    return True


# --- Maya tangent types on key sides ---------------------------------------------------------------------------------
# Maya name -> the kit's kind (operators/time_keys.TANGENTS, operators/maya_tangents.py); "fixed" = the handle stays
# where it is (a Free handle side, nothing stored)
TANGENT_KINDS = {"auto": "AUTO", "spline": "SPLINE", "clamped": "CLAMPED", "linear": "LINEAR", "flat": "FLAT",
                 "step": "STEPPED", "stepnext": "STEPPED_NEXT", "plateau": "PLATEAU", "fixed": "FIXED",
                 "autoease": "AUTOEASE", "automix": "AUTOMIX", "autocustom": "AUTOCUSTOM", "slow": "SLOW",
                 "fast": "FAST"}
TANGENT_NAMES = {k: n for n, k in TANGENT_KINDS.items()}
_SIDE_HANDLE = {"AUTO": 'AUTO_CLAMPED', "CLAMPED": 'AUTO_CLAMPED', "PLATEAU": 'AUTO_CLAMPED', "SPLINE": 'AUTO',
                "LINEAR": 'VECTOR', "FLAT": 'FREE', "FIXED": 'FREE', "AUTOEASE": 'AUTO_CLAMPED',
                "AUTOMIX": 'AUTO_CLAMPED', "AUTOCUSTOM": 'AUTO_CLAMPED', "SLOW": 'FREE', "FAST": 'FREE'}


def tangent_kind(name):
    kind = TANGENT_KINDS.get(str(name))
    if kind is None:
        raise ValueError(f"Invalid tangent type '{name}' (auto, autoease, automix, autocustom, spline, clamped, "
                         "linear, flat, step, stepnext, plateau, fixed, slow, fast)")
    return kind


def set_side(fc, kp, side, kind):
    """Maya tangent ``kind`` (TANGENT_KINDS value) on one side of ``kp`` (0 = in, 1 = out). Stepped is an out
    tangent (Blender: the key's Constant interpolation; Stepped Next adds maya_tangents' Stepped modifier on the
    segment); every other out type makes the segment after it Bezier. An automatic side next to a fixed one is kept
    on a Free handle (``maya_tangents.settle``)."""
    from ..operators import maya_tangents
    if kind in ("STEPPED", "STEPPED_NEXT"):
        if side == 1:
            kp.interpolation = 'CONSTANT'
            maya_tangents.mark(fc, kp, kind, "OUT")
        return
    if side == 1:
        kp.interpolation = 'BEZIER'
    attr = "handle_left_type" if side == 0 else "handle_right_type"
    if kind == "FIXED" and getattr(kp, attr) in {'FREE', 'ALIGNED'}:
        pass
    else:
        setattr(kp, attr, _SIDE_HANDLE[kind])
    if kind == "FLAT":
        (kp.handle_left if side == 0 else kp.handle_right).y = kp.co.y
    maya_tangents.mark(fc, kp, kind, "IN" if side == 0 else "OUT")
    maya_tangents.settle(fc, kp)


def side_name(fc, kp, side, chars=None):
    """Maya tangent type name of one key side (``chars``: maya_tangents' stored chars of the curve, else read)."""
    from ..operators import maya_tangents
    if chars is None:
        chars = maya_tangents._stored(fc, [p.co.x for p in fc.keyframe_points])
    i = next((j for j, p in enumerate(fc.keyframe_points) if abs(p.co.x - kp.co.x) <= EPS), 0)
    if side == 1 and kp.interpolation == 'CONSTANT':
        return "stepnext" if chars[2 * i + 1] == "N" else "step"
    kind = maya_tangents.side_kind(kp, side, chars[2 * i + side])
    if kind is None and side == 1 and kp.interpolation == 'LINEAR':
        kind = "LINEAR"
    return TANGENT_NAMES.get(kind, "fixed")


def reapply(fc):
    """Sort the keys and write Maya's handles again (Blender's update recomputes its automatic handles)."""
    from ..operators import maya_tangents
    fc.update()
    maya_tangents.apply(fc)


def _bezier_split(p0, p1, p2, p3, t):
    """de Casteljau split of a Bezier segment at frame ``t``: (left arm end, left inner, point, right inner, right
    arm start) = (p0's new out handle, the new key's in handle, the new key, its out handle, p3's new in handle)."""
    lo, hi = 0.0, 1.0
    u = 0.5
    for _ in range(60):
        u = 0.5 * (lo + hi)
        x = (1 - u) ** 3 * p0[0] + 3 * u * (1 - u) ** 2 * p1[0] + 3 * u * u * (1 - u) * p2[0] + u ** 3 * p3[0]
        if x < t:
            lo = u
        else:
            hi = u

    def lerp(a, b):
        return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
    a, b, c = lerp(p0, p1), lerp(p1, p2), lerp(p2, p3)
    d, e = lerp(a, b), lerp(b, c)
    return a, d, lerp(d, e), e, c


def insert_shape_key(ob, key, frame, breakdown=False):
    """``setKeyframe -insert``: a key on the curve that keeps its shape (Maya: the new key and its neighbours get
    fixed tangents). Outside the keys (or without a curve) a plain key at the curve's / channel's value."""
    from ..operators import maya_tangents
    cb = _cb()
    fc = cb.fcurve(ob, key)
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x) if fc is not None else []
    if len(pts) < 2 or not pts[0].co.x + EPS < frame < pts[-1].co.x - EPS or _point_at(fc, frame) is not None:
        v = None if fc is None or not len(pts) else from_internal(key, fc.evaluate(frame), ob)
        return insert_key(ob, key, frame, v, breakdown)
    k0 = max(p.co.x for p in pts if p.co.x < frame)
    k1 = min(p.co.x for p in pts if p.co.x > frame)
    a = _point_at(fc, k0)
    if a.interpolation != 'BEZIER':
        v = from_internal(key, fc.evaluate(frame), ob)
        ok = insert_key(ob, key, frame, v, breakdown)
        kp = _point_at(fc, frame)
        if kp is not None:
            kp.interpolation = a.interpolation
        return ok
    for p in (a, _point_at(fc, k1)):
        p.handle_left_type = p.handle_right_type = 'FREE'
    b = _point_at(fc, k1)
    p0, p1, p2, p3 = tuple(a.co), tuple(a.handle_right), tuple(b.handle_left), tuple(b.co)
    h0, hin, co, hout, h1 = _bezier_split(p0, p1, p2, p3, frame)
    fc.keyframe_points.insert(frame, co[1], options={'FAST'},
                              keyframe_type='BREAKDOWN' if breakdown else 'KEYFRAME')
    fc.update()
    a, kp, b = _point_at(fc, k0), _point_at(fc, frame), _point_at(fc, k1)
    kp.interpolation = 'BEZIER'
    for p in (a, kp, b):
        p.handle_left_type = p.handle_right_type = 'FREE'
    a.handle_right = h0
    kp.handle_left, kp.handle_right = hin, hout
    b.handle_left = h1
    for p in (a, kp, b):
        maya_tangents.mark(fc, p, "FIXED")
    maya_tangents.apply(fc)
    return True


# --- setKeyframe / cutKey / keyframe -------------------------------------------------------------------------------

def setKeyframe(*args, **kwargs):
    """Returns the number of keys set (Maya: a new cube = 10, two attributes at one time = 2)."""
    f = _Flags("setKeyframe", kwargs)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    v = f.get("value", "v")
    bd = f.get("breakdown", "bd", False)
    itt = f.get("inTangentType", "itt")
    ott = f.get("outTangentType", "ott")
    insert = f.get("insert", "i", False)
    f.get("shape", "s", True)
    f.get("hierarchy", "hi", "none")
    f.get("controlPoints", "cp", False)
    f.get("dirtyDG", "dd", False)
    f.get("float", "f")
    f.get("noResolve", "nr", False)
    f.get("respectKeyable", "rk", False)
    f.get("minimizeRotation", "mr", False)
    f.get("identity", "id", False)
    animated = f.get("animated", "an", False)
    f.get("useCurrentLock", "ucl", False)
    f.done()
    kinds = (tangent_kind(itt) if itt is not None else None, tangent_kind(ott) if ott is not None else None)
    scene = bpy.context.scene
    times = _times(t) or [scene.frame_current + scene.frame_subframe]
    cb = _cb()
    count, touched = 0, []
    # Maya: -insert (Key > Hold Current Keys) and -animated key only channels that already have a curve
    for ob, keys in _targets(args, at, "animated" if insert or animated else "keyable"):
        for key in keys:
            if cb.is_locked(ob, key):
                continue                 # Maya skips locked attributes
            for frame in times:
                if insert:
                    count += bool(insert_shape_key(ob, key, frame, bd))
                    continue
                ok = insert_key(ob, key, frame, None if v is None else float(v), bd)
                count += bool(ok)
                fc = cb.fcurve(ob, key) if ok and (kinds[0] or kinds[1]) else None
                kp = _point_at(fc, frame) if fc is not None else None
                if kp is not None:
                    for side, kind in enumerate(kinds):
                        if kind is not None:
                            set_side(fc, kp, side, kind)
                    reapply(fc)
            # Maya leaves the attribute alone when a key at another time goes onto an existing curve (until the time
            # changes); Blender's next depsgraph update writes every animated
            # property from its curve anyway, so the script sees that value right away (a kit difference)
            touched.append((ob, key))
    refresh(touched)
    return count


def _remove_points(ob, key, a, b):
    """Remove the channel's keys in [a, b]; the curve goes when it has none left. Number removed."""
    cb = _cb()
    fc = cb.fcurve(ob, key)
    if fc is None:
        return 0
    pts = sorted((kp for kp in fc.keyframe_points if a - EPS <= kp.co.x <= b + EPS), key=lambda p: -p.co.x)
    for kp in pts:
        fc.keyframe_points.remove(kp, fast=True)
    if pts:
        if len(fc.keyframe_points) == 0:
            cb.remove_channel_curves(ob, key)
        else:
            fc.update()
    return len(pts)


def _third_handles(fc, kp):
    """Maya's non-weighted tangents: each handle a third of its interval long, keeping its slope."""
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    i = next(j for j, p in enumerate(pts) if p == kp)
    for side, nb in ((0, pts[i - 1] if i > 0 else None), (1, pts[i + 1] if i + 1 < len(pts) else None)):
        if nb is None:
            continue
        h = kp.handle_left if side == 0 else kp.handle_right
        dx = h.x - kp.co.x
        slope = (h.y - kp.co.y) / dx if abs(dx) > 1e-12 else 0.0
        new_dx = (nb.co.x - kp.co.x) / 3.0
        h.x, h.y = kp.co.x + new_dx, kp.co.y + slope * new_dx


def _cut_curve(ob, key, a, b):
    """``cutKey -option curve``: keys at the range ends keep the curve's shape there (``setKeyframe -insert``, fixed
    tangents), then the keys inside the range go; the ends' inner handles span the new segment (Maya: 1 / 3)."""
    cb = _cb()
    fc = cb.fcurve(ob, key)
    if fc is None:
        return False
    inside = [kp.co.x for kp in fc.keyframe_points if a + EPS < kp.co.x < b - EPS]
    if not inside:
        return False
    for t in (a, b):
        insert_shape_key(ob, key, t)
    fc = cb.fcurve(ob, key)
    _remove_points(ob, key, a + 2 * EPS, b - 2 * EPS)
    for t in (a, b):
        kp = _point_at(fc, t)
        if kp is not None:
            kp.handle_left_type = kp.handle_right_type = 'FREE'
            _third_handles(fc, kp)
    reapply(fc)
    return True


def cutKey(*args, **kwargs):
    """Remove keys (all, or in -time); returns the number of curves cut, 0 with -clear. Without -clear the keys go
    onto the command clipboard first (copyKey / pasteKey: cmds_anim_ops.py)."""
    f = _Flags("cutKey", kwargs)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    clear = f.get("clear", "cl", False)
    option = f.get("option", "o", "keys")
    f.get("index", None)
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.done()
    a, b = _range(t)
    targets = _targets(args, at, "animated")
    if not clear:
        from . import cmds_anim_ops
        cmds_anim_ops.copy_to_clipboard(targets, t)     # Maya cutKey puts the keys on the clipboard
    curves = 0
    for ob, keys in targets:
        for key in keys:
            if option == "curve" and math.isfinite(a):
                if _cut_curve(ob, key, a, b):
                    curves += 1
                continue
            if _remove_points(ob, key, a, b):
                curves += 1
                fc = _cb().fcurve(ob, key)
                if fc is not None:
                    reapply(fc)
    # Maya: the attributes keep the values they had (a cut curve doesn't re-evaluate them)
    return 0 if clear else curves


def _indices(index):
    """Maya -index: an index, (first, last) or a list of those -> set of key indices (None = every key)."""
    if index is None:
        return None
    items = index if isinstance(index, list) else [index]
    out = set()
    for it in items:
        if isinstance(it, (tuple, list)):
            lo, hi = int(it[0]), int(it[-1])
            out.update(range(min(lo, hi), max(lo, hi) + 1))
        else:
            out.add(int(it))
    return out


def curve_points(fc, a, b, index=None):
    """Sorted keys of ``fc`` within [a, b] and (``index``: a set) at those key indices."""
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    return [kp for i, kp in enumerate(pts) if a - EPS <= kp.co.x <= b + EPS and (index is None or i in index)]


_LONG = {"tx": "translateX", "ty": "translateY", "tz": "translateZ", "rx": "rotateX", "ry": "rotateY",
         "rz": "rotateZ", "sx": "scaleX", "sy": "scaleY", "sz": "scaleZ", "v": "visibility"}


def long_attr(key):
    """Maya long attribute name of a Channel Box key (custom attributes: their own name)."""
    cb = _cb()
    if key.startswith(cb.CUSTOM_PREFIX):
        return key[len(cb.CUSTOM_PREFIX):]
    return _LONG.get(key, key)


def curve_name(ob, key):
    """Maya animCurve name of a channel's curve (Maya names it <node>_<attribute>: pCube1_translateX; a curve shared
    by Duplicate input connections keeps the original's name)."""
    from ..operators.duplicate import CURVE_NODE
    ad = ob.animation_data
    node = ad.action.get(CURVE_NODE) if ad is not None and ad.action is not None else None
    return f"{node if isinstance(node, str) else ob.name}_{long_attr(key)}"


def _value(key, y, ob):
    v = from_internal(key, y, ob)
    return float(v)


def _breakdown_spans(fc, moving):
    """Maya: a breakdown keeps its relative time between the normal keys around it when one of them moves.
    [(breakdown, key before, key after, fraction)] for the breakdowns that don't move themselves."""
    moving = set(kp.as_pointer() for kp in moving)
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    keys = [p for p in pts if p.type != 'BREAKDOWN']
    out = []
    for kp in pts:
        if kp.type != 'BREAKDOWN' or kp.as_pointer() in moving:
            continue
        k0 = max((p for p in keys if p.co.x < kp.co.x), key=lambda p: p.co.x, default=None)
        k1 = min((p for p in keys if p.co.x > kp.co.x), key=lambda p: p.co.x, default=None)
        if k0 is None or k1 is None or not ({k0.as_pointer(), k1.as_pointer()} & moving):
            continue
        out.append((kp, k0, k1, (kp.co.x - k0.co.x) / (k1.co.x - k0.co.x)))
    return out


def keyframe(*args, **kwargs):
    """Query (-q -tc / -vc / -kc / -name / -eval / -breakdown, optional -time range and -index; -selected: only the
    selected keys, every curve's when no node is named) or change (-e: -tc / -vc, -r relative or absolute,
    -breakdown on / off) keys."""
    f = _Flags("keyframe", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    tc = f.get("timeChange", "tc")
    vc = f.get("valueChange", "vc")
    kc = f.get("keyframeCount", "kc", False)
    relative = f.get("relative", "r", False)
    f.get("absolute", "a", False)
    index = _indices(f.get("index", "index"))
    f.get("option", "o", "move")
    name = f.get("name", "n", False)
    ev = f.get("eval", "ev", False)
    bd = f.get("breakdown", "bd")
    ic = f.get("indexValue", "iv", False)
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("includeUpperBound", "iub", True)
    adjust_bd = f.get("adjustBreakdown", "abd", True)
    f.get("animation", "an", "keysOrObjects.")
    sl = f.get("selected", "sl", False)
    f.done()
    a, b = _range(t)
    cb = _cb()
    groups = []
    if sl and not list(_flatten(args)):
        # Maya's key selection (selectKey): the selected keys of every curve in the scene
        args = [ob.name for ob in bpy.context.scene.objects if ob.animation_data is not None]
        if not args:
            return 0 if (query and kc) else None
    for ob, keys in _targets(args, at, "animated"):
        for key in keys:
            fc = cb.fcurve(ob, key)
            if fc is None:
                continue
            pts = curve_points(fc, a, b, index)
            if sl:
                # a key counts as selected when its in or out tangent is (selectKey -inTangent / -outTangent)
                pts = [kp for kp in pts if kp.select_control_point or kp.select_left_handle or kp.select_right_handle]
                if not pts:
                    continue
            groups.append((ob, key, fc, pts))
    if query:
        if kc:
            return sum(len(p) for *_x, p in groups)
        if name:
            return [curve_name(ob, key) for ob, key, *_x in groups] or None
        if ev:
            scene = bpy.context.scene
            ts = _times(t) or [scene.frame_current + scene.frame_subframe]
            ts = sorted(set(ts))
            return [_value(key, fc.evaluate(x), ob) for ob, key, fc, _p in groups for x in ts] or None
        if bd:
            return [float(kp.co.x) for *_x, pts in groups for kp in pts if kp.type == 'BREAKDOWN'] or None
        out = []
        for ob, key, fc, pts in groups:
            order = sorted(fc.keyframe_points, key=lambda p: p.co.x)
            for kp in pts:
                row = []
                if ic:
                    row.append(next(i for i, p in enumerate(order) if p == kp))
                if tc:
                    row.append(float(kp.co.x))
                if vc or not (tc or ic):
                    row.append(_value(key, kp.co.y, ob))
                out += row
        return out or None
    if not (edit or tc is not None or vc is not None or bd is not None):
        raise TypeError("keyframe: use -query or -edit with -timeChange / -valueChange")
    changed, touched = 0, []
    for ob, key, fc, pts in groups:
        if not pts:
            continue
        follow = _breakdown_spans(fc, pts) if tc is not None and adjust_bd else []
        for kp in pts:
            if tc is not None:
                dx = float(tc) if relative else float(tc) - kp.co.x
                kp.co.x += dx
                kp.handle_left.x += dx
                kp.handle_right.x += dx
            if vc is not None:
                if relative:
                    y = kp.co.y + to_internal(key, float(vc), ob) - to_internal(key, 0.0, ob)
                else:
                    y = to_internal(key, float(vc), ob)
                _move_value(kp, y)
            if bd is not None:
                kp.type = 'BREAKDOWN' if bd else 'KEYFRAME'
        for kp, k0, k1, u in follow:
            x = k0.co.x + u * (k1.co.x - k0.co.x)
            dx = x - kp.co.x
            kp.co.x += dx
            kp.handle_left.x += dx
            kp.handle_right.x += dx
        reapply(fc)
        changed += 1
        touched.append((ob, key))
    refresh(touched)
    return changed


# --- playbackOptions ------------------------------------------------------------------------------------------------

def _playback(scene):
    if scene.use_preview_range:
        return scene.frame_preview_start, scene.frame_preview_end
    return scene.frame_start, scene.frame_end


# Maya's Playback speed ("Play every frame" = 0, else a multiple of real time) and Max Playback Speed (0 = free):
# Blender plays every frame with sync mode NONE, else drops frames to keep real time; the numbers are kept here.
SPEED_PROP = "allset_playback_speed"


def _speeds(scene):
    return dict(scene.get(SPEED_PROP) or {"ps": 1.0, "mps": 1.0})


def playbackOptions(*args, **kwargs):
    """Maya's playback range (-min / -max = the Time Slider's) is the preview range, the animation range (-ast /
    -aet = the Range Slider's ends) the scene frame range. A min past the max pushes the max to min + 1
    (Maya: min 90 with max 60 -> 90 / 91). Fractional Maya values (a time unit change, -by 0.5) are kept exactly
    (``cmds_units.exact_range``); Blender's ranges and Playback By stay whole frames. -playbackSpeed 0 = play every
    frame (Blender sync None), else Blender drops frames to keep real time; -fps queries the actual playback rate
    (0 while stopped, as Maya)."""
    from .cmds_units import exact_range, store_range
    f = _Flags("playbackOptions", kwargs)
    query = f.get("query", "q", False)
    f.get("edit", "e", False)
    lo = f.get("minTime", "min")
    hi = f.get("maxTime", "max")
    ast = f.get("animationStartTime", "ast")
    aet = f.get("animationEndTime", "aet")
    by = f.get("by", "by")
    ps = f.get("playbackSpeed", "ps")
    mps = f.get("maxPlaybackSpeed", "mps")
    fps = f.get("framesPerSecond", "fps")
    f.done()
    if args:
        raise TypeError("playbackOptions takes no objects")
    scene = bpy.context.scene
    if query:
        start, end = _playback(scene)
        if lo:
            return exact_range(scene, "min", start)
        if hi:
            return exact_range(scene, "max", end)
        if ast:
            return exact_range(scene, "ast", scene.frame_start)
        if aet:
            return exact_range(scene, "aet", scene.frame_end)
        if by:
            return exact_range(scene, "by", scene.frame_step)
        if ps:
            return float(_speeds(scene)["ps"])
        if mps:
            return float(_speeds(scene)["mps"])
        if fps:
            screen = getattr(bpy.context, "screen", None)
            playing = screen is not None and screen.is_animation_playing
            return float(scene.render.fps / scene.render.fps_base) if playing else 0.0
        raise TypeError("playbackOptions -query needs -min, -max, -ast, -aet, -by, -ps, -mps or -fps")
    if ast is not None or aet is not None:
        s = int(round(ast)) if ast is not None else scene.frame_start
        e = int(round(aet)) if aet is not None else scene.frame_end
        scene.frame_end = max(e, s)            # set the end first: Blender pushes start <= end
        scene.frame_start = s
        scene.frame_end = max(e, s)
        store_range(scene, **{k: float(v) for k, v in (("ast", ast), ("aet", aet)) if v is not None})
    if lo is not None or hi is not None:
        start, end = _playback(scene)
        exact = {"min": float(lo) if lo is not None else exact_range(scene, "min", start),
                 "max": float(hi) if hi is not None else exact_range(scene, "max", end)}
        if exact["max"] <= exact["min"]:
            if lo is not None:
                exact["max"] = exact["min"] + 1
            else:
                exact["min"] = exact["max"] - 1
        s, e = int(round(exact["min"])), int(round(exact["max"]))
        scene.use_preview_range = True
        scene.frame_preview_end = max(e, scene.frame_preview_start)
        scene.frame_preview_start = s
        scene.frame_preview_end = e
        store_range(scene, **exact)
    if by is not None:
        scene.frame_step = max(1, int(round(by)))
        store_range(scene, by=float(by))
    if ps is not None or mps is not None:
        sp = _speeds(scene)
        if ps is not None:
            sp["ps"] = float(ps)
        if mps is not None:
            sp["mps"] = float(mps)
        scene[SPEED_PROP] = sp
        scene.sync_mode = 'NONE' if sp["ps"] == 0 else 'FRAME_DROP'
    return None


__all__ = ["currentTime", "setKeyframe", "cutKey", "keyframe", "playbackOptions", "insert_key", "refresh",
           "set_side", "side_name", "reapply", "tangent_kind", "curve_points", "curve_name"]
