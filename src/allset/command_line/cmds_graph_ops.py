# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Graph Editor curve filters beyond Euler / Simplify, rotationInterpolation and the Hold
Current Keys runtime command (parity batch 9).

filterCurve filters (``cmds_anim_ops2.filterCurve`` dispatches here, ``FILTERS``):
- resample (``-period``, default 1): keys every period frames from the first key until the first time at or past the
  last key, each the curve's value there (past the end: the end value, Maya's constant infinity), Auto tangents.
- keyReducer (``-precision``, ``-precisionMode`` 0 absolute / 1 percent of the curve's value range, default 0.25 %):
  keys removed one at a time, the one whose removal changes the curve least first, while the Auto curve through the
  kept keys stays within the precision of the original (sampled every quarter frame). Maya 2027's own reducer is not
  documented; on the parity golden (20 noisy keys) it removes none, like this one.
- keySync: every key time of an X / Y / Z channel is keyed on its siblings too, at the curve's value there with the
  default tangents (Maya re-shapes the curve around the new keys).
- gaussian (``-width`` frames, default 1; ``-sampleCount`` keys in the kernel, default 1): each key's value becomes
  the Gaussian-weighted mean of the keys within sampleCount // 2 either side. Maya's default leaves the keys as they
  are (its golden changes them by < 1e-6): so does sampleCount 1.
- butterworth (``-cutoffFrequency`` Hz, default 7; ``-samplingRate`` samples a second, default the scene's fps): a
  2nd-order low-pass run forwards and backwards (zero phase) on the curve sampled at the rate, end values held (edge
  padding), the end keys kept, every other key takes the filtered value at its time. Maya's exact filter is not
  documented: this matches its golden within ~0.02 (an approximation).
- peakRemover (``-precision`` threshold, default 5 % of the value range): a key is a peak when it is further than the
  threshold from the straight line between the last good key and the next key; each run of peaks is replaced by the
  straight line between the good keys around it (matches Maya's golden exactly).

rotationInterpolation (Graph Editor > Curves > Change Rotation Interp): ``-c quaternionSlerp`` (and the other
quaternion modes: Blender has one) keeps the rotate X / Y / Z curves with their keys, like Maya: each key value
becomes the standard decomposition of its rotation in the node's rotate order (middle angle within ±90°), and the
in-between frames follow the spherical linear interpolation of the key rotations (constant angular speed in time,
Maya's slerp). Blender can't interpolate three Euler curves that way, so each curve gets an Envelope F-modifier
whose control points (min = max) pin every whole frame between its keys to the slerp value (sub-frames are linear
between them). ``-c none`` / ``euler`` removes the envelopes (Independent / Synchronized Euler: the curves'
own interpolation). The mode per curve is kept on its Action (``Action["allset_rot_interp"]``) for ``-q``.
Changing the keys afterwards (Graph Editor) does not move the envelope: run the command again.

snapshot: Visualize > Create Animation Snapshot (``operators/anim_snapshot.py``).

HoldCurrentKeys (Key > Hold Current Keys): on every animated channel of the selection whose current value differs
from its curve at the current time (a changed but unkeyed value), a key is set at the current time; channels that
already follow their curve get no key (the Maya 2027 golden adds none to an unchanged keyed cube).
"""

import math

import bpy
import mathutils

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten, _cb, _selection, from_internal
from .cmds_anim import EPS, curve_name, refresh

ROT_PROP = "allset_rot_interp"
ROT_MODES = ("none", "euler", "quaternion", "quaternionSlerp", "quaternionSquad", "quaternionTangentDependent")
_ENVELOPE_TAG = -12345.0        # an envelope's reference value: marks the kit's slerp envelopes


def _ops2():
    from . import cmds_anim_ops2
    return cmds_anim_ops2


def _mv(ob, key, y):
    return _ops2()._maya_value(ob, key, y)


def _iv(ob, key, v):
    return _ops2()._internal(ob, key, v)


def _points(fc):
    return sorted(fc.keyframe_points, key=lambda p: p.co.x)


def _set_values(ob, key, fc, values):
    """New Maya values for the curve's keys in time order (handles move with them)."""
    from .cmds_anim import _move_value
    for kp, v in zip(_points(fc), values):
        _move_value(kp, _iv(ob, key, v))


def _replace_keys(ob, key, fc, times, values):
    """The curve's keys replaced by Auto keys at ``times`` with Maya ``values``."""
    from ..operators import maya_tangents
    pts = fc.keyframe_points
    while len(pts):
        pts.remove(pts[len(pts) - 1], fast=True)
    for t, v in zip(times, values):
        kp = pts.insert(t, _iv(ob, key, v), options={'FAST'})
        kp.interpolation = 'BEZIER'
        kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'
    maya_tangents._store(fc, [kp.co.x for kp in pts], ["-"] * (2 * len(pts)))


def _value_range(vals):
    return (max(vals) - min(vals)) if vals else 0.0


# --- filters (each: (object, channel key, F-curve, flags) -> None) ----------------------------------------------

def _resample(ob, key, fc, fl):
    period = float(fl.get("period") or 1.0)
    if period <= 0:
        raise RuntimeError("filterCurve: -period must be positive")
    pts = _points(fc)
    a, b = pts[0].co.x, pts[-1].co.x
    times = []
    t = a
    while True:
        times.append(t)
        if t >= b - EPS:
            break
        t = a + len(times) * period
    values = [_mv(ob, key, fc.evaluate(min(t, b))) for t in times]
    _replace_keys(ob, key, fc, times, values)


def _hermite(times, values, slopes, t):
    i = 0
    while i < len(times) - 2 and t > times[i + 1]:
        i += 1
    h = times[i + 1] - times[i]
    u = (t - times[i]) / h if h > 0 else 0.0
    return ((2 * u ** 3 - 3 * u * u + 1) * values[i] + (u ** 3 - 2 * u * u + u) * h * slopes[i]
            + (-2 * u ** 3 + 3 * u * u) * values[i + 1] + (u ** 3 - u * u) * h * slopes[i + 1])


def _key_reducer(ob, key, fc, fl):
    from ..operators import maya_tangents
    pts = _points(fc)
    if len(pts) < 3:
        return
    times = [p.co.x for p in pts]
    vals = [_mv(ob, key, p.co.y) for p in pts]
    prec = fl.get("precision")
    mode = int(fl.get("precisionMode") if fl.get("precisionMode") is not None else 1)
    prec = 0.25 if prec is None else float(prec)
    limit = prec * _value_range(vals) / 100.0 if mode else prec
    samples = []
    t = times[0]
    while t <= times[-1] + 1e-9:
        samples.append((t, _mv(ob, key, fc.evaluate(t))))
        t += 0.25
    keep = list(range(len(times)))

    def error(without):
        idx = [i for i in keep if i != without]
        ts = [times[i] for i in idx]
        vs = [vals[i] for i in idx]
        m = maya_tangents.slopes(ts, vs)
        j = keep.index(without)
        lo = times[keep[max(0, j - 2)]]
        hi = times[keep[min(len(keep) - 1, j + 2)]]
        return max((abs(_hermite(ts, vs, m, st) - sv) for st, sv in samples if lo <= st <= hi), default=0.0)
    while len(keep) > 2:
        best = min(((error(i), i) for i in keep[1:-1]), default=None)
        if best is None or best[0] > limit:
            break
        keep.remove(best[1])
    if len(keep) == len(times):
        return
    _replace_keys(ob, key, fc, [times[i] for i in keep], [vals[i] for i in keep])


def _gaussian(ob, key, fc, fl):
    width = float(fl.get("width") or 1.0)
    half = int(fl.get("sampleCount") or 1) // 2
    if half < 1 or width <= 0:
        return
    pts = _points(fc)
    times = [p.co.x for p in pts]
    vals = [_mv(ob, key, p.co.y) for p in pts]
    out = []
    for i, t in enumerate(times):
        num = den = 0.0
        for j in range(max(0, i - half), min(len(vals), i + half + 1)):
            w = math.exp(-0.5 * ((times[j] - t) / width) ** 2)
            num += w * vals[j]
            den += w
        out.append(num / den if den else vals[i])
    _set_values(ob, key, fc, out)


def _biquad(xs, b, a):
    y1 = y2 = x1 = x2 = 0.0
    out = []
    for x in xs:
        y = b[0] * x + b[1] * x1 + b[2] * x2 - a[1] * y1 - a[2] * y2
        x2, x1 = x1, x
        y2, y1 = y1, y
        out.append(y)
    return out


def _butterworth(ob, key, fc, fl):
    scene = bpy.context.scene
    fps = scene.render.fps / scene.render.fps_base
    cutoff = float(fl.get("cutoffFrequency") or 7.0)
    rate = float(fl.get("samplingRate") or fps)
    if cutoff <= 0 or cutoff >= rate / 2:
        return
    pts = _points(fc)
    if len(pts) < 3:
        return
    a0, b0 = pts[0].co.x, pts[-1].co.x
    step = fps / rate                       # frames per sample
    n = int(math.floor((b0 - a0) / step + 1e-9)) + 1
    ts = [a0 + i * step for i in range(n)]
    xs = [_mv(ob, key, fc.evaluate(t)) for t in ts]
    k = math.tan(math.pi * cutoff / rate)
    norm = 1.0 / (1.0 + math.sqrt(2.0) * k + k * k)
    b = (k * k * norm, 2 * k * k * norm, k * k * norm)
    a = (1.0, 2.0 * (k * k - 1.0) * norm, (1.0 - math.sqrt(2.0) * k + k * k) * norm)
    pad = 10
    padded = [xs[0]] * pad + xs + [xs[-1]] * pad
    ys = _biquad(_biquad(padded, b, a)[::-1], b, a)[::-1][pad:pad + n]
    out = []
    for i, kp in enumerate(pts):
        if i in (0, len(pts) - 1):
            out.append(_mv(ob, key, kp.co.y))
            continue
        f = (kp.co.x - a0) / step
        j = min(int(math.floor(f)), n - 2)
        u = f - j
        out.append(ys[j] * (1 - u) + ys[j + 1] * u)
    _set_values(ob, key, fc, out)


def _peak_remover(ob, key, fc, fl):
    pts = _points(fc)
    if len(pts) < 3:
        return
    times = [p.co.x for p in pts]
    vals = [_mv(ob, key, p.co.y) for p in pts]
    prec = fl.get("precision")
    if prec is None:
        thr = 0.05 * _value_range(vals)
    elif int(fl.get("precisionMode") or 0):
        thr = float(prec) * _value_range(vals) / 100.0
    else:
        thr = float(prec)

    def line(i, j, t):
        return vals[i] + (vals[j] - vals[i]) * (t - times[i]) / (times[j] - times[i])
    peak = [False] * len(vals)
    good = 0
    for k in range(1, len(vals) - 1):
        if abs(vals[k] - line(good, k + 1, times[k])) > thr:
            peak[k] = True
        else:
            good = k
    if not any(peak):
        return
    out = list(vals)
    k = 1
    while k < len(vals) - 1:
        if not peak[k]:
            k += 1
            continue
        e = k
        while e < len(vals) - 1 and peak[e]:
            e += 1
        for i in range(k, e):
            out[i] = line(k - 1, e, times[i])
        k = e
    _set_values(ob, key, fc, out)


FILTERS = {"resample": _resample, "keyReducer": _key_reducer, "gaussian": _gaussian, "butterworth": _butterworth,
           "peakRemover": _peak_remover}


def key_sync(ob, curves):
    """keySync: each key time of an X / Y / Z channel keyed on its siblings too. Like Maya the new keys take the
    curve's value there (held before the first / after the last key) with the default tangents, so the curve
    around them is re-shaped by its automatic tangents."""
    from .cmds_anim import insert_key
    done = []
    for group in ("t", "r", "s"):
        keys = [k for k in (group + "x", group + "y", group + "z") if k in curves]
        if len(keys) < 2:
            continue
        frames = sorted({round(kp.co.x, 6) for k in keys for kp in curves[k].keyframe_points})
        for k in keys:
            fc = curves[k]
            have = [kp.co.x for kp in fc.keyframe_points]
            new = [(f, from_internal(k, fc.evaluate(f), ob)) for f in frames
                   if not any(abs(f - h) <= EPS for h in have)]
            for f, v in new:
                insert_key(ob, k, f, float(v))
            done.append(k)
    return done


def run_filter(kind, ob, curves, flags):
    """``filterCurve -filter kind`` on ``curves`` ({channel key: F-curve}); returns the keys filtered."""
    if kind == "keySync":
        return key_sync(ob, curves)
    fn = FILTERS[kind]
    for k, fc in curves.items():
        fn(ob, k, fc, flags)
    return list(curves)


# --- rotationInterpolation --------------------------------------------------------------------------------------

def _curve_targets(args):
    """{object: [rotate channel keys]} for animCurve names (<node>_<attr>), node.attr plugs or nodes."""
    cb = _cb()
    out = {}
    for n in _flatten(args):
        n = str(n)
        found = False
        for ob in bpy.context.scene.objects:
            if ob.animation_data is None:
                continue
            for k in ("rx", "ry", "rz"):
                if cb.fcurve(ob, k) is not None and curve_name(ob, k) == n:
                    out.setdefault(ob, []).append(k)
                    found = True
        if found:
            continue
        if "." in n:
            ob, attr = _shim._split_attr(n)
            from .cmds_anim import _attr_keys
            out.setdefault(ob, []).extend(k for k in _attr_keys(ob, [attr]) if k in ("rx", "ry", "rz"))
        else:
            ob = _shim._object(n)
            out.setdefault(ob, []).extend(k for k in ("rx", "ry", "rz") if cb.fcurve(ob, k) is not None)
    return out


def _is_slerp_envelope(m):
    return m.type == 'ENVELOPE' and abs(m.reference_value - _ENVELOPE_TAG) < 1e-3


def _clear_envelopes(fc):
    for m in [m for m in fc.modifiers if _is_slerp_envelope(m)]:
        fc.modifiers.remove(m)


def _standard_euler(q, order):
    """Maya's decomposition of a rotation: Euler angles (degrees) in ``order`` with the middle one within ±90."""
    e = q.to_euler(order.upper())
    ang = [e[i] for i in range(3)]
    if abs(ang[1]) > math.pi / 2 + 1e-12:
        ang = [ang[0] + math.pi, math.pi - ang[1], ang[2] + math.pi]
    out = []
    for a in ang:
        d = math.degrees(a)
        d = (d + 180.0) % 360.0 - 180.0
        if abs(d + 180.0) < 1e-9:
            d = 180.0
        out.append(d)
    return out


def _slerp_curves(ob, curves):
    """Keys to Maya's standard Euler, in-between frames pinned to the slerp of the key rotations."""
    from .. import axis_display
    order = (axis_display.maya_order(ob.rotation_mode) or "xyz").lower()
    keys = ["r" + c for c in order]                       # rotate channels in rotation order
    times = sorted({round(kp.co.x, 6) for fc in curves.values() for kp in fc.keyframe_points})
    if len(times) < 1:
        return

    def rot_at(t):
        v = {k: math.radians(_mv(ob, k, curves[k].evaluate(t))) if k in curves else 0.0 for k in ("rx", "ry", "rz")}
        return mathutils.Euler((v["rx"], v["ry"], v["rz"]), order.upper()).to_quaternion()
    quats = [rot_at(t) for t in times]
    for i in range(1, len(quats)):
        if quats[i].dot(quats[i - 1]) < 0:
            quats[i].negate()
    # every channel gets a key on every key time (Maya's rotate curves of a slerp node share their keys)
    from .cmds_anim import _point_at
    for k in ("rx", "ry", "rz"):
        fc = curves.get(k)
        if fc is None:
            continue
        for t, q in zip(times, quats):
            v = _standard_euler(q, order)[keys.index(k)]
            kp = _point_at(fc, t)
            if kp is None:
                kp = fc.keyframe_points.insert(t, _iv(ob, k, v), options={'FAST'})
                kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'
            else:
                from .cmds_anim import _move_value
                _move_value(kp, _iv(ob, k, v))
        _ops2()._rekey(fc)
    samples = []
    for i in range(len(times) - 1):
        a, b = times[i], times[i + 1]
        f = math.floor(a) + 1
        while f < b - EPS:
            u = (f - a) / (b - a)
            samples.append((f, _standard_euler(quats[i].slerp(quats[i + 1], u), order)))
            f += 1
    for i, t in enumerate(times):
        samples.append((t, _standard_euler(quats[i], order)))
    samples.sort(key=lambda s: s[0])
    for k, fc in curves.items():
        _clear_envelopes(fc)
        if len(times) < 2:
            continue
        m = fc.modifiers.new('ENVELOPE')
        m.reference_value = _ENVELOPE_TAG
        m.default_min, m.default_max = _ENVELOPE_TAG - 1.0, _ENVELOPE_TAG + 1.0
        m.show_expanded = False
        j = keys.index(k)
        for t, e in samples:
            cp = m.control_points.add(t)
            cp.min = cp.max = _iv(ob, k, e[j])


def _store_mode(fc, mode):
    act = getattr(fc, "id_data", None)
    if not isinstance(act, bpy.types.Action):
        return
    from ..operators import maya_tangents
    data = act.get(ROT_PROP)
    if mode == "none":
        if data is not None and maya_tangents.curve_key(fc) in data:
            del data[maya_tangents.curve_key(fc)]
        return
    if data is None:
        act[ROT_PROP] = {}
        data = act[ROT_PROP]
    data[maya_tangents.curve_key(fc)] = mode


def _stored_mode(fc):
    act = getattr(fc, "id_data", None)
    data = act.get(ROT_PROP) if isinstance(act, bpy.types.Action) else None
    from ..operators import maya_tangents
    return str(data.get(maya_tangents.curve_key(fc), "none")) if data is not None else "none"


def rotationInterpolation(*args, **kwargs):
    """Change (``-c``) or query (``-q``) the rotation interpolation of rotate curves (animCurve names, node.attr
    plugs or nodes): none / euler keep the curves' own interpolation, the quaternion modes slerp between the keys."""
    f = _Flags("rotationInterpolation", kwargs)
    query = f.get("query", "q", False)
    conv = f.get("convert", "c")
    f.done()
    targets = _curve_targets(args or _selection())
    cb = _cb()
    if query:
        return [_stored_mode(cb.fcurve(ob, k)) for ob, keys in targets.items() for k in keys] or None
    if conv not in ROT_MODES:
        raise RuntimeError(f"rotationInterpolation: invalid -convert '{conv}' ({', '.join(ROT_MODES)})")
    touched = []
    for ob, keys in targets.items():
        curves = {k: cb.fcurve(ob, k) for k in dict.fromkeys(keys)}
        if conv.startswith("quaternion"):
            _slerp_curves(ob, curves)
        else:
            for fc in curves.values():
                _clear_envelopes(fc)
        for k, fc in curves.items():
            _store_mode(fc, conv)
            touched.append((ob, k))
    refresh(touched)
    return None


# --- Hold Current Keys ------------------------------------------------------------------------------------------

def HoldCurrentKeys(*args, **kwargs):
    """Key > Hold Current Keys: key the selection's animated channels whose current value left their curve."""
    _Flags("HoldCurrentKeys", kwargs).done()
    from .cmds_anim import insert_key, _internal_value
    scene = bpy.context.scene
    frame = scene.frame_current + scene.frame_subframe
    cb = _cb()
    n, touched = 0, []
    for name in _selection():
        try:
            ob = _shim._object(name)
        except (ValueError, RuntimeError):
            continue
        for k in cb._visible_channels(ob) if hasattr(cb, "_visible_channels") else ():
            fc = cb.fcurve(ob, k)
            if fc is None or not len(fc.keyframe_points):
                continue
            cur = _internal_value(ob, k)
            if cur is None or abs(float(cur) - fc.evaluate(frame)) <= 1e-6 * max(1.0, abs(float(cur))):
                continue
            n += bool(insert_key(ob, k, frame, None))
            touched.append((ob, k))
    refresh(touched)
    return n


# --- snapshot ---------------------------------------------------------------------------------------------------

def snapshot(*args, **kwargs):
    """Visualize > Create Animation Snapshot (operators/anim_snapshot.create): one snapshot<N>Group
    (geometryVarGroup) per geometry object with a copy per sampled frame; returns [group, snapshot node] per group
    (Maya: the group and its motionTrail node snapshot<N>). The selection and the current time stay."""
    f = _Flags("snapshot", kwargs)
    start = float(f.get("startTime", "st", 1.0))
    end = float(f.get("endTime", "et", 10.0))
    inc = float(f.get("increment", "i", 1.0))
    update = str(f.get("update", "u", "animCurve"))
    f.get("constructionHistory", "ch", True)
    f.get("name", "n")
    f.get("motionTrail", "mt", False)
    f.done()
    from ..operators import anim_snapshot
    if update not in anim_snapshot.UPDATE_STYLES:
        raise RuntimeError(f"snapshot: invalid -update '{update}' ({', '.join(anim_snapshot.UPDATE_STYLES)})")
    names = list(_flatten(args)) or _selection()
    objects = [_shim._object(n) for n in names]
    try:
        groups = anim_snapshot.create(bpy.context, objects, start, end, inc, update)
    except ValueError as ex:
        raise RuntimeError(str(ex)) from None
    out = []
    for grp in groups:
        out += [grp.name, str(grp.get(anim_snapshot.NODE, ""))]
    return out


def _extend_shim():
    """Nothing to wrap: filterCurve (cmds_anim_ops2) calls run_filter for the filters it doesn't have."""


__all__ = ["rotationInterpolation", "HoldCurrentKeys", "snapshot"]
