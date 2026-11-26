# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's Smart Bake and Sparse Curve Bake (``bakeResults -smart`` / ``-sparseAnimCurveBake``; Bake Simulation and
Merge Layers options), measured on Maya 2027.3 (parity/probes notes in parity 3600-3649 headers):

Smart bake keys only the times where the curves feeding a channel have keys, plus the bake range's start and end:
- a channel driven by its own animation curve keeps that curve's keys in the range: same times, values and tangent
  types; a Fixed side gets the curve's one-sided slope over 1/30 frame (Maya's numerical tangent);
- when the range cuts the curve, the new end keys get an Auto outer side and a Fixed inner side (the cut curve's
  slope), a Spline / Clamped key next to them turns Fixed on both sides, the last key before the end key turns its
  out side Fixed unless it is Linear and still points at the end key, and the first key after the start key turns
  its in side Fixed when it is Linear and no longer points at its neighbour (a stepped segment before it);
- any other channel (constraint, expression, animation layers) gets keys at every key time of the curves upstream
  (the constraint targets' channels, the layer curves of the attribute) with Auto tangents, a Linear / Flat / Step
  type copied when an upstream key at that time has one;
- a channel fed by animation layers (BaseAnimation + layer curves): the same key times, but Maya turns some keys
  Fixed (both existing sides, the one-sided numerical slope). Maya's exact rule is not identified (probed on 130+
  base / layer curve sets, parity/README "Animation-layer bakes"); the kit uses the best-matching rule found
  (``layered_records``): a key goes Fixed when, on one of its sides, the numerical slope differs from the Auto
  slope of the baked keys by more than half that Auto slope and by more than 0.12 x the secant to the neighbour
  key on that side (87 of 132 probe curve sets exact, 55 of 1344 key sides wrong; all-Auto: 62 sets, 275 sides;
  parity 3612 / 3615 / 3626 exact). Constraint-driven channels stay all Auto (3604, measured);
- Increase Fidelity (``-smart true <tolerance>``): one pass over the smart keys' segments: a segment whose baked
  curve (Auto keys, Fixed sides with their slopes) strays more than tolerance % of the segment's value change from
  the samples gets one Auto key at its middle sample (rounded up). Matches 3605 / 3630 and a 2 % probe; at low
  tolerances Maya splits some new segments again by a rule not identified (0.5 % / 0.2 % probes).

Sparse curve bake: a channel driven by its own animation curve keeps its keys in the range as they are and only
gets keys at the range's start / end when it has none there (Auto); every other channel is baked on every sample.

Pure helpers first (no bpy), then the F-curve writer.
"""

import math

NUM_STEP = 1.0 / 30.0          # Maya's one-sided numerical tangent: the slope over 1/30 frame
EPS = 1e-6
AUTOISH = {"auto", "autoease", "automix", "autocustom"}
NEIGHBOUR_KINDS = {"spline", "clamped"}


# --- pure ---------------------------------------------------------------------------------------------------------

def in_range(t, lo, hi):
    return lo - EPS <= t <= hi + EPS


def smart_times(source_times, lo, hi):
    """Key times of a smart bake: every source key time inside [lo, hi] plus lo and hi, sorted, unique."""
    out = {float(lo), float(hi)}
    for t in source_times:
        if in_range(t, lo, hi):
            out.add(float(t))
    return sorted(_unique(out))


def _unique(ts):
    out = []
    for t in sorted(ts):
        if not out or abs(t - out[-1]) > EPS:
            out.append(t)
    return out


def sample_times(lo, hi, step):
    """Maya's sample frames: lo, lo + step, ... <= hi (Sample by 2 on 1-20 = 1 3 ... 19)."""
    step = float(step) if step and step > 0 else 1.0
    out, i = [], 0
    while True:
        t = lo + i * step
        if t > hi + EPS:
            break
        out.append(round(t, 9))
        i += 1
    return out


def numeric_slopes(ev, t):
    """(in slope, out slope) of the function ``ev`` at ``t``: one-sided differences over NUM_STEP."""
    v = ev(t)
    return (v - ev(t - NUM_STEP)) / NUM_STEP, (ev(t + NUM_STEP) - v) / NUM_STEP


def hermite(times, values, slopes_in, slopes_out, t):
    """Value at ``t`` of the curve through the keys with the given per-side slopes (Maya's non-weighted cubic)."""
    n = len(times)
    if t <= times[0]:
        return values[0]
    if t >= times[-1]:
        return values[-1]
    for k in range(n - 1):
        a, b = times[k], times[k + 1]
        if a <= t <= b:
            h = b - a
            u = (t - a) / h
            h00 = 2 * u ** 3 - 3 * u ** 2 + 1
            h10 = u ** 3 - 2 * u ** 2 + u
            h01 = -2 * u ** 3 + 3 * u ** 2
            h11 = u ** 3 - u ** 2
            return h00 * values[k] + h10 * h * slopes_out[k] + h01 * values[k + 1] + h11 * h * slopes_in[k + 1]
    return values[-1]


def fidelity_times(times, samples, tolerance, slopes=None):
    """Increase Fidelity: one pass over the segments between ``times``: a segment whose curve strays more than
    ``tolerance`` % of its value change from ``samples`` ({frame: value}) at a sample inside it gets a key at its
    middle sample (rounded up). ``slopes`` = {time: (in slope or None, out slope or None)} of Fixed sides; every other
    side is Auto. Returns the new key times."""
    from . import maya_tangents
    keys = sorted(times)
    frames = sorted(samples)
    tol = float(tolerance)
    vals = [samples[_near(samples, k)] for k in keys]
    m = maya_tangents.slopes(keys, vals)
    mi, mo = list(m), list(m)
    for i, k in enumerate(keys):
        got = (slopes or {}).get(round(k, 6))
        if got:
            if got[0] is not None:
                mi[i] = got[0]
            if got[1] is not None:
                mo[i] = got[1]
    add = []
    for i in range(len(keys) - 1):
        a, b = keys[i], keys[i + 1]
        inner = [f for f in frames if a + EPS < f < b - EPS]
        if not inner:
            continue
        delta = abs(vals[i + 1] - vals[i])
        err = max(abs(hermite(keys, vals, mi, mo, f) - samples[f]) for f in inner)
        if delta <= 1e-12 or err / delta * 100.0 <= tol:
            continue
        add.append(min(inner, key=lambda f: (abs(f - math.floor((a + b) / 2.0 + 0.5)), f)))
    return sorted(keys + add)


def fidelity_records(keys_out, samples, tolerance):
    """``keys_out`` (write_keys records) plus the Auto keys Increase Fidelity adds (``fidelity_times``); ``samples``
    = {frame: baked value}."""
    if not samples:
        return keys_out
    slopes = {round(k[0], 6): (k[4] if k[2] == "fixed" else None, k[5] if k[3] == "fixed" else None)
              for k in keys_out}
    times = fidelity_times([k[0] for k in keys_out], samples, tolerance, slopes)
    have = {round(k[0], 6) for k in keys_out}
    extra = [(x, samples[_near(samples, x)], "auto", "auto", None, None) for x in times if round(x, 6) not in have]
    return sorted(list(keys_out) + extra, key=lambda k: k[0])


def _near(samples, t):
    if t in samples:
        return t
    return min(samples, key=lambda f: abs(f - t))


def cut_kinds(orig, lo, hi):
    """Smart bake of a direct curve cut by the range [lo, hi]: [(time, value or None, in kind, out kind)] with kind
    a Maya tangent name or ("fixed", side) placeholders resolved by the caller. ``orig`` = [(t, v, in, out)] keys of
    the curve, times rising. Value None = the caller samples it (an end key the range adds)."""
    inside = [k for k in orig if in_range(k[0], lo, hi)]
    out = [list(k) for k in inside]
    cut_lo = not inside or abs(inside[0][0] - lo) > EPS
    cut_hi = not inside or abs(inside[-1][0] - hi) > EPS
    cut_lo = cut_lo and any(k[0] < lo - EPS for k in orig)
    cut_hi = cut_hi and any(k[0] > hi + EPS for k in orig)
    if cut_lo:
        out.insert(0, [float(lo), None, "auto", "FIXED"])
    elif not inside or abs(inside[0][0] - lo) > EPS:
        out.insert(0, [float(lo), None, "auto", "auto"])
    if cut_hi:
        prev_step = out[-1][3] == "step" if out else False
        out.append([float(hi), None, "auto" if prev_step else "FIXED", "auto"])
    elif abs(out[-1][0] - hi) > EPS:
        out.append([float(hi), None, "auto", "auto"])
    if not (cut_lo or cut_hi):
        return out
    n = len(out)
    for i in range(n):
        if i in (0, n - 1):
            continue
        k = out[i]
        if k[2] in NEIGHBOUR_KINDS:
            k[2] = "FIXED"
        if k[3] in NEIGHBOUR_KINDS:
            k[3] = "FIXED"
    if cut_lo and n > 2:
        k = out[1]
        if k[2] == "linear":
            k[2] = "LINEAR?"            # Fixed unless the original slope is still the secant to its neighbour
    if cut_hi and n > 2:
        k = out[-2]
        if k[3] == "linear":
            k[3] = "LINEAR?"
        elif k[3] not in ("step", "stepnext"):
            k[3] = "FIXED"
    return out


# --- F-curve writer (bpy) -------------------------------------------------------------------------------------

def key_records(fc, ob=None, key=None):
    """[(time, internal value, in kind name, out kind name)] of an F-curve's keys (Maya names)."""
    from ..command_line.cmds_anim import side_name
    from . import maya_tangents
    pts = list(fc.keyframe_points)
    chars = maya_tangents._stored(fc, [p.co.x for p in pts])
    return [(p.co.x, p.co.y, side_name(fc, p, 0, chars), side_name(fc, p, 1, chars)) for p in pts]


def write_keys(fc, keys, keep_outside=None):
    """Replace ``fc``'s keys by ``keys`` = [(time, internal value, in kind, out kind, in slope, out slope)]: kinds are
    Maya tangent names ("fixed" uses the slope, value units per frame; others place themselves). ``keep_outside`` =
    (lo, hi): keys outside stay."""
    from ..command_line.cmds_anim import TANGENT_KINDS, reapply, set_side
    pts = fc.keyframe_points
    lo, hi = keep_outside if keep_outside else (None, None)
    for kp in sorted(list(pts), key=lambda p: -p.co.x):
        if keep_outside and not in_range(kp.co.x, lo, hi):
            continue
        pts.remove(kp, fast=True)
    fc.update()
    made = []
    for t, v, ik, ok, mi, mo in keys:
        kp = pts.insert(t, v, options={'FAST'})
        kp.co = (t, v)
        kp.interpolation = 'BEZIER'
        kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'
        made.append((kp.co.x, ik, ok, mi, mo))
    fc.update()
    by_t = {round(p.co.x, 6): p for p in pts}
    for t, ik, ok, mi, mo in made:
        kp = by_t.get(round(t, 6))
        if kp is None:
            continue
        for side, kind in ((0, ik), (1, ok)):
            name = "auto" if kind is None else kind
            set_side(fc, kp, side, TANGENT_KINDS.get(name, "AUTO"))
    fc.update()
    times = [p.co.x for p in pts]
    by_t = {round(p.co.x, 6): p for p in pts}
    for t, ik, ok, mi, mo in made:
        kp = by_t.get(round(t, 6))
        if kp is None:
            continue
        i = times.index(kp.co.x)
        h0 = (times[i] - times[i - 1]) if i > 0 else ((times[1] - times[0]) if len(times) > 1 else 3.0)
        h1 = (times[i + 1] - times[i]) if i < len(times) - 1 else h0
        if ik == "fixed":
            kp.handle_left_type = 'FREE'
            kp.handle_left = (kp.co.x - h0 / 3.0, kp.co.y - (mi or 0.0) * h0 / 3.0)
        if ok == "fixed":
            kp.handle_right_type = 'FREE'
            kp.handle_right = (kp.co.x + h1 / 3.0, kp.co.y + (mo or 0.0) * h1 / 3.0)
    reapply(fc)


def snapshot(fc):
    """Everything needed to put ``fc``'s keys back exactly (handles, types, Maya tangent chars)."""
    from . import maya_tangents
    pts = list(fc.keyframe_points)
    chars = maya_tangents._stored(fc, [p.co.x for p in pts])
    return [(p.co.x, p.co.y, tuple(p.handle_left), tuple(p.handle_right), p.handle_left_type, p.handle_right_type,
             p.interpolation, chars[2 * i], chars[2 * i + 1]) for i, p in enumerate(pts)]


def restore(fc, snap, lo, hi, keep_outside, extra):
    """Sparse curve bake: ``fc`` gets the snapshot keys back unchanged (those in [lo, hi], all with
    ``keep_outside``) plus Auto ``extra`` keys [(time, value)]."""
    from ..command_line.cmds_anim import TANGENT_KINDS, reapply, set_side
    from . import maya_tangents
    pts = fc.keyframe_points
    for kp in sorted(list(pts), key=lambda p: -p.co.x):
        pts.remove(kp, fast=True)
    fc.update()
    keep = [k for k in snap if keep_outside or in_range(k[0], lo, hi)]
    for k in keep:
        kp = pts.insert(k[0], k[1], options={'FAST'})
        kp.co = (k[0], k[1])
    for t, v in extra:
        kp = pts.insert(t, v, options={'FAST'})
        kp.co = (t, v)
    fc.update()
    by_t = {round(p.co.x, 6): p for p in pts}
    for k in keep:
        kp = by_t[round(k[0], 6)]
        kp.handle_left_type, kp.handle_right_type = k[4], k[5]
        kp.interpolation = k[6]
        kp.handle_left, kp.handle_right = k[2], k[3]
    times = [p.co.x for p in pts]
    chars = ["-"] * (2 * len(times))
    for k in keep:
        i = times.index(by_t[round(k[0], 6)].co.x)
        chars[2 * i], chars[2 * i + 1] = k[7], k[8]
    maya_tangents._store(fc, times, chars)
    for t, _v in extra:
        kp = by_t.get(round(t, 6))
        if kp is not None:
            kp.interpolation = 'BEZIER'
            for side in (0, 1):
                set_side(fc, kp, side, TANGENT_KINDS["auto"])
    reapply(fc)
    by_t = {round(p.co.x, 6): p for p in pts}
    for k in keep:              # a stepped key's out tangent shapes nothing: Maya keeps it as it was
        kp = by_t[round(k[0], 6)]
        if k[6] == 'CONSTANT':
            kp.handle_right_type = 'FREE'
            kp.handle_right = k[3]


def smart_direct(orig, ev_orig, sample, lo, hi):
    """Smart bake keys of a channel driven by its own curve. ``orig`` = key_records of the curve before the bake,
    ``ev_orig(t)`` its value, ``sample(t)`` the baked value. Returns write_keys records."""
    plan = cut_kinds([(t, v, i, o) for t, v, i, o in orig], lo, hi)
    times = [p[0] for p in plan]
    values = [sample(p[0]) if p[1] is None else ev_orig(p[0]) for p in plan]
    out = []
    for k, p in enumerate(plan):
        t, _v, ik, ok = p
        si, so = numeric_slopes(ev_orig, t)
        kinds = []
        for side, kind, num in ((0, ik, si), (1, ok, so)):
            if kind == "LINEAR?":
                j = k - 1 if side == 0 else k + 1
                sec = (values[k] - values[j]) / (times[k] - times[j]) if 0 <= j < len(times) else 0.0
                kind = "linear" if abs(sec - num) <= 1e-3 * max(1.0, abs(num)) else "FIXED"
            if kind == "FIXED" or kind == "fixed":
                kinds.append(("fixed", num))
            else:
                kinds.append((kind, None))
        out.append((t, values[k], kinds[0][0], kinds[1][0], kinds[0][1], kinds[1][1]))
    return out


LAYER_FIX_AUTO = 0.5        # layered smart bake: |numerical - Auto slope| > 0.5 |Auto slope| ...
LAYER_FIX_SECANT = 0.12     # ... and > 0.12 |secant to the neighbour key on that side| -> the key goes Fixed


def layered_fixed(times, values, num):
    """[bool]: the smart-bake keys of a layered channel the kit turns Fixed (module docstring). ``num`` = per key
    (in, out) numerical slope."""
    from . import maya_tangents
    m = maya_tangents.slopes(times, values)
    out = []
    for k in range(len(times)):
        hit = False
        for side in (0, 1):
            j = k - 1 if side == 0 else k + 1
            if not 0 <= j < len(times):
                continue
            sec = (values[j] - values[k]) / (times[j] - times[k])
            dm = abs(num[k][side] - m[k])
            if dm > LAYER_FIX_AUTO * abs(m[k]) and dm > LAYER_FIX_SECANT * abs(sec):
                hit = True
        out.append(hit)
    return out


def layered_records(times, sample):
    """Smart bake keys of a channel fed by animation layers: keys at ``times``, Auto, or Fixed on both existing
    sides with the composite's numerical slopes where ``layered_fixed`` says so."""
    values = [sample(t) for t in times]
    num = [numeric_slopes(sample, t) for t in times]
    fixed = layered_fixed(times, values, num)
    out = []
    n = len(times)
    for k, t in enumerate(times):
        if not fixed[k]:
            out.append((t, values[k], "auto", "auto", None, None))
            continue
        ik = "fixed" if k > 0 else "auto"
        ok = "fixed" if k < n - 1 else "auto"
        out.append((t, values[k], ik, ok, num[k][0] if k > 0 else None, num[k][1] if k < n - 1 else None))
    return out


def smart_upstream(times, sample, kinds_at=None, layered=False):
    """Smart bake keys of a channel fed by other curves: Auto keys at ``times`` (a kind copied from ``kinds_at(t)``
    = (in, out) or None); ``layered``: a channel fed by animation layers (``layered_records``)."""
    if layered and kinds_at is None:
        return layered_records(times, sample)
    out = []
    for t in times:
        ik, ok = ("auto", "auto")
        if kinds_at is not None:
            got = kinds_at(t)
            if got:
                ik, ok = got
        if ik == "fixed":
            ik = "auto"
        if ok == "fixed":
            ok = "auto"
        out.append((t, sample(t), ik, ok, None, None))
    return out


def sparse_direct(orig, sample, lo, hi, keep_outside):
    """Sparse curve bake of a channel driven by its own curve: its keys (in the range, or all with Keep unbaked keys)
    unchanged, plus Auto keys at lo / hi where it has none there (with Keep unbaked keys only where no kept key lies
    beyond that end). Returns (keys, untouched)."""
    keys = [(t, v, i, o, None, None) for t, v, i, o in orig if keep_outside or in_range(t, lo, hi)]
    have = [k[0] for k in orig]
    added = False
    for t, beyond in ((lo, lambda h: h < lo - EPS), (hi, lambda h: h > hi + EPS)):
        if any(abs(t - h) <= EPS for h in have):
            continue
        if keep_outside and any(beyond(h) for h in have):
            continue
        keys.append((float(t), sample(t), "auto", "auto", None, None))
        added = True
    keys.sort(key=lambda k: k[0])
    return keys, keep_outside and not added


def fixed_records(orig, ev_orig):
    """``orig`` key records with every 'fixed' side given its numerical slope (Maya re-measures a Fixed tangent)."""
    out = []
    for t, v, i, o in orig:
        si, so = numeric_slopes(ev_orig, t)
        out.append((t, v, i, o, si if i == "fixed" else None, so if o == "fixed" else None))
    return out
