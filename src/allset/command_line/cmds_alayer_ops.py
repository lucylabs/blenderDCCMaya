# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike (tag alayer): ``bakeResults`` with Maya's Smart Bake (``-smart [bool, tolerance]``), Sparse
Curve Bake (``-sparseAnimCurveBake``), ``-oversamplingRate`` and the animation-layer flags (``-bakeOnOverrideLayer``,
``-removeBakedAttributeFromLayer``, ``-removeBakedAnimFromLayer``, ``-destinationLayer``, ``-resolveWithoutLayer``),
plus the Animation Layer Editor's Merge Layers runtime procedure (``performAnimLayerMerge``) reading Maya's
``animLayerMerge*`` option variables.

Maya 2027.3 rules (mayapy and GUI Maya, parity 3600-3649):
- plain ``bakeResults`` on an object in animation layers keys the layered result into the BaseAnimation curve and
  leaves the layers as they are (the layers then add on top again: Maya's own behaviour, Bake Simulation's
  "Baked layers: Keep");
- ``-bakeOnOverrideLayer``: the result goes on a new Override layer ``BakeResults`` (only the baked attributes),
  BaseAnimation and the layers stay;
- ``-removeBakedAttributeFromLayer``: BaseAnimation gets the result, the baked attributes leave every unmuted layer;
- ``-removeBakedAnimFromLayer``: BaseAnimation gets the result, the layers keep the attributes without curves;
- ``-destinationLayer BaseAnimation -resolveWithoutLayer L``: BaseAnimation gets the result of BaseAnimation + L,
  L loses its curves of the baked attributes;
- smart / sparse: operators/anim_bake_smart.py.
"""

import bpy

from .cmds_shim import _cb, _flatten
from . import cmds_anim_ops as _anim_ops

_ORIG_BAKE = _anim_ops.bakeResults
EPS = 1e-6
BAKE_LAYER = "BakeResults"

# Maya's Merge Layers option variables and factory values (GUI Maya 2027.3 Merge Layers Options)
MERGE_VARS = {"animLayerMergeUp": 1, "animLayerMergeChilds": 0, "animLayerMergeResultType": 0,
              "animLayerMergeDeleteLayers": 1, "animLayerMergeByTime": 1.0, "animLayerMergeOversamplingRate": 1,
              "animLayerMergeSmartBake": 0, "animLayerMergeSmartFidelity": 0, "animLayerMergeSmartFidelityDelta": 5.0,
              "animLayerMergeBakeAll": 1}


def _pop(kw, long, short, default=None):
    out = default
    for k in (long, short):
        if k in kw:
            out = kw.pop(k)
    return out


def _smart(value):
    """(on, tolerance or None) of ``-smart``: True, (True, 5), [True, 5.0]."""
    if value is None or value is False:
        return False, None
    if isinstance(value, (list, tuple)):
        on = bool(value[0]) if value else False
        tol = float(value[1]) if len(value) > 1 and value[1] is not None else None
        return on, tol
    return bool(value), None


def _al():
    from ..operators import anim_layers
    return anim_layers


def _bs():
    from ..operators import anim_bake_smart
    return anim_bake_smart


def _range_of(t):
    scene = bpy.context.scene
    if t is None:
        if scene.use_preview_range:
            return float(scene.frame_preview_start), float(scene.frame_preview_end)
        return float(scene.frame_start), float(scene.frame_end)
    a, b = _anim_ops._range(t)
    return float(a), float(b)


def _upstream_times(ob):
    """Key times of the curves feeding ``ob``'s channels through constraints (every channel of each target)."""
    out = set()
    for con in getattr(ob, "constraints", ()):
        tgts = [getattr(con, "target", None)] + [getattr(t, "target", None) for t in getattr(con, "targets", ())]
        for tg in tgts:
            ad = getattr(tg, "animation_data", None) if tg is not None else None
            if ad is None:
                continue
            from .. import compat
            for fc in compat.id_fcurves(tg) or ():
                out |= {kp.co.x for kp in fc.keyframe_points}
    return out


def _driven(ob, path, idx):
    if any(not c.mute for c in getattr(ob, "constraints", ())):
        return True
    ad = ob.animation_data
    for d in (ad.drivers if ad is not None else ()):
        if d.data_path == path and d.array_index == idx and not d.mute:
            return True
    return False


def _frozen(fc):
    """A copy of the curve's keys, kept to evaluate the curve after the bake replaced it."""
    pts = [(p.co.x, p.co.y, tuple(p.handle_left), tuple(p.handle_right), p.interpolation) for p in fc.keyframe_points]
    return pts


def _eval_frozen(pts, extrapolation, t):
    """Value at ``t`` of frozen Bezier keys (Blender's segment evaluation: the x(u) cubic solved for t)."""
    if not pts:
        return 0.0
    if t <= pts[0][0]:
        return pts[0][1]
    if t >= pts[-1][0]:
        return pts[-1][1]
    for a, b in zip(pts, pts[1:]):
        if a[0] <= t <= b[0]:
            if a[4] == 'CONSTANT':
                return a[1] if t < b[0] else b[1]
            if a[4] == 'LINEAR':
                u = (t - a[0]) / (b[0] - a[0])
                return a[1] + (b[1] - a[1]) * u
            p0, p1, p2, p3 = (a[0], a[1]), a[3], b[2], (b[0], b[1])
            lo, hi = 0.0, 1.0
            for _ in range(60):
                u = (lo + hi) / 2.0
                x = (1 - u) ** 3 * p0[0] + 3 * (1 - u) ** 2 * u * p1[0] + 3 * (1 - u) * u * u * p2[0] + u ** 3 * p3[0]
                if x < t:
                    lo = u
                else:
                    hi = u
            u = (lo + hi) / 2.0
            return (1 - u) ** 3 * p0[1] + 3 * (1 - u) ** 2 * u * p1[1] + 3 * (1 - u) * u * u * p2[1] + u ** 3 * p3[1]
    return pts[-1][1]


def bakeResults(*args, **kwargs):
    """Maya ``bakeResults``: the kit's sampled bake (command_line/cmds_anim_ops.py) plus Smart Bake, Sparse Curve
    Bake, oversampling and the animation-layer destinations (module docstring)."""
    kw = dict(kwargs)
    smart_on, tol = _smart(_pop(kw, "smart", "sr"))
    sparse = bool(_pop(kw, "sparseAnimCurveBake", "sac", False))
    osr = _pop(kw, "oversamplingRate", "osr", 1) or 1
    bol = bool(_pop(kw, "bakeOnOverrideLayer", "bol", False))
    ral = bool(_pop(kw, "removeBakedAttributeFromLayer", "ral", False))
    rba = bool(_pop(kw, "removeBakedAnimFromLayer", "rba", False))
    dest = _pop(kw, "destinationLayer", "dl")
    rwl = _pop(kw, "resolveWithoutLayer", "rwl")
    _pop(kw, "minimizeRotation", "mr", True)
    sample = float(kw.get("sampleBy", kw.get("sb", 1.0)) or 1.0)
    t = kw.get("time", kw.get("t"))
    pok = bool(kw.get("preserveOutsideKeys", kw.get("pok", False)))
    at = kw.get("attribute", kw.get("at"))
    step = sample / max(1, int(osr))
    for k in ("sampleBy", "sb"):
        kw.pop(k, None)
    kw["sampleBy"] = step
    al = _al()
    names = list(_flatten(args))
    from .cmds_anim import _targets
    try:
        targets = _targets(names if names else args, at, "keyable")
    except Exception:
        targets = []
    layered = [(ob, keys) for ob, keys in targets
               if isinstance(ob, bpy.types.Object) and al.has_layers(ob)]
    if layered:
        lo, hi = _range_of(t)
        return _bake_layered(layered, lo, hi, step, pok, smart_on, tol, bol, ral, rba, dest, rwl)
    if not (smart_on or sparse):
        return _ORIG_BAKE(*args, **kw)
    lo, hi = _range_of(t)
    cb = _cb()
    bs = _bs()
    before = {}
    for ob, keys in targets:
        if not isinstance(ob, bpy.types.Object):
            continue
        ups = _upstream_times(ob)
        for key in keys:
            fc = cb.fcurve(ob, key)
            try:
                path, idx, _kind = cb.channel_path(key, ob)
            except Exception:
                continue
            direct = fc is not None and len(fc.keyframe_points) > 0 and not _driven(ob, path, idx)
            rec = bs.key_records(fc) if direct else None
            frozen = (_frozen(fc), fc.extrapolation) if direct else None
            snap = bs.snapshot(fc) if direct else None
            before[(ob.name, key)] = (direct, rec, frozen, ups, snap)
    n = _ORIG_BAKE(*args, **kw)
    touched = []
    for ob, keys in targets:
        if not isinstance(ob, bpy.types.Object):
            continue
        for key in keys:
            info = before.get((ob.name, key))
            fc = cb.fcurve(ob, key)
            if info is None or fc is None:
                continue
            direct, rec, frozen, ups, snap = info
            baked = {round(p.co.x, 6): p.co.y for p in fc.keyframe_points}

            def sample_at(x, fc=fc, baked=baked):
                v = baked.get(round(x, 6))
                return fc.evaluate(x) if v is None else v
            if direct:
                pts, ext = frozen

                def ev(x, pts=pts, ext=ext):
                    return _eval_frozen(pts, ext, x)
            if sparse and direct:
                keys_out, _untouched = bs.sparse_direct([r[:4] for r in rec], sample_at, lo, hi, pok)
                have = {round(r[0], 6) for r in rec}
                extra = [(k[0], k[1]) for k in keys_out if round(k[0], 6) not in have]
                bs.restore(fc, snap, lo, hi, pok, extra)
            elif smart_on:
                if direct:
                    keys_out = bs.smart_direct(rec, ev, sample_at, lo, hi)
                else:
                    times = bs.smart_times(ups, lo, hi)
                    keys_out = bs.smart_upstream(times, sample_at)
                if tol is not None:
                    keys_out = _fidelity(keys_out, baked, lo, hi, tol)
                bs.write_keys(fc, keys_out, keep_outside=(lo, hi) if pok else None)
            touched.append((ob, key))
    _anim_ops.refresh(touched)
    return n


def _fidelity(keys_out, baked, lo, hi, tol):
    bs = _bs()
    samples = {x: v for x, v in baked.items() if bs.in_range(x, lo, hi)}
    if not samples:
        return keys_out
    times = bs.fidelity_times([k[0] for k in keys_out], samples, tol)
    have = {round(k[0], 6) for k in keys_out}
    extra = [(x, samples[round(x, 6)] if round(x, 6) in samples else samples[min(samples, key=lambda f: abs(f - x))],
              "auto", "auto", None, None) for x in times if round(x, 6) not in have]
    return sorted(list(keys_out) + extra, key=lambda k: k[0])


# --- layered objects ----------------------------------------------------------------------------------------------

def _channel_curves(al, ob, path, idx, layers=None):
    out = []
    for name, tr in al.tracks(ob).items():
        if layers is not None and name not in layers:
            continue
        fc = al._fcurve(al._strip(tr).action, path, idx)
        if fc is not None:
            out.append((name, fc))
    return out


def _bake_layered(targets, lo, hi, step, pok, smart_on, tol, bol, ral, rba, dest, rwl):
    al = _al()
    bs = _bs()
    cb = _cb()
    scene = bpy.context.scene
    frames = bs.sample_times(lo, hi, step)
    info = {e.name: e for e in al.layers(scene)}
    n = 0
    new_layer = None
    if bol:
        from ..operators import anim_layers_204
        name = anim_layers_204.maya_name(scene, BAKE_LAYER) if hasattr(anim_layers_204, "maya_name") else BAKE_LAYER
        ls = al.ensure_list(scene)
        e = anim_layers_204.insert_layer(scene, name, len(ls) - 1)
        e.override = True
        new_layer = e.name
    rwl_names = [str(x) for x in _flatten([rwl])] if rwl is not None else None
    for ob, keys in targets:
        plan = []
        for key in keys:
            try:
                path, idx, kind = cb.channel_path(key, ob)
            except Exception:
                continue
            if kind == "VIS" or kind == "CUSTOM":
                continue
            try:
                cur = ob.path_resolve(path)
                if isinstance(cur[idx] if idx >= 0 else cur, bool):
                    continue
            except Exception:
                pass
            idx = max(idx, 0)
            samples = {}
            for f in frames:
                v = al.result(ob, path, idx, f, scene)
                if v is None:
                    v = _static(ob, path, idx)
                samples[round(f, 6)] = v
            if smart_on:
                use = None
                if dest is not None and rwl_names is not None:
                    use = set(rwl_names)
                src = set()
                for name, fc in _channel_curves(al, ob, path, idx, use):
                    if name in info and info[name].mute:
                        continue
                    src |= {kp.co.x for kp in fc.keyframe_points}
                times = bs.smart_times(src, lo, hi)

                def sample_at(x, path=path, idx=idx, samples=samples):
                    v = samples.get(round(x, 6))
                    if v is None:
                        v = al.result(ob, path, idx, x, scene)
                    return v if v is not None else _static(ob, path, idx)
                recs = bs.smart_upstream(times, sample_at)
                if tol is not None:
                    recs = _fidelity(recs, samples, lo, hi, tol)
            else:
                recs = [(f, samples[round(f, 6)], "auto", "auto", None, None) for f in frames]
            plan.append((key, path, idx, recs))
        for key, path, idx, recs in plan:
            if new_layer is not None:
                al.add_attrs(scene, ob, new_layer, [key])
                act = al._strip(al.tracks(ob)[new_layer]).action
            else:
                act = al._strip(al.tracks(ob)[al.BASE]).action
            fc = al._fcurve(act, path, idx) or al._new_fcurve(ob, act, path, idx)
            if fc is None:
                continue
            bs.write_keys(fc, recs, keep_outside=(lo, hi) if (pok and new_layer is None) else None)
            n += 1
            if new_layer is not None:
                continue
            for name, tr in list(al.tracks(ob).items()):
                if name == al.BASE or (name in info and info[name].mute):
                    continue
                if rwl_names is not None:
                    if name in rwl_names:
                        # Maya keeps the attribute listed on the layer but unblends it (no curve, the base curve
                        # connected directly): the kit drops it from the layer
                        al.remove_attrs(scene, ob, name, [key])
                    continue
                if ral:
                    al.remove_attrs(scene, ob, name, [key])
                elif rba:
                    lfc = al._fcurve(al._strip(tr).action, path, idx)
                    if lfc is not None:
                        _remove_fcurve(al, tr, lfc)
        if set(al.tracks(ob)) == {al.BASE}:
            from ..operators import anim_layer_merge
            anim_layer_merge.unlayer(ob)       # no layer left on it: its curves drive it directly (Maya)
        ob.update_tag(refresh={'TIME'})
    al.sync(scene)
    scene.frame_set(scene.frame_current)
    return n


def _static(ob, path, idx):
    try:
        v = ob.path_resolve(path)
        return float(v[idx]) if hasattr(v, "__len__") else float(v)
    except Exception:
        return 0.0


def _remove_fcurve(al, tr, fc):
    from .. import compat
    act = al._strip(tr).action
    for owner in compat.fcurve_owners(act):
        if any(f == fc for f in owner.fcurves):
            owner.fcurves.remove(fc)
            return


# --- Merge Layers (Animation Layer Editor > Layers > Merge Layers) ---------------------------------------------------

def merge_options():
    """The Merge Layers options from Maya's option variables (the kit's optionVar store), factory values missing."""
    from . import cmds_r12b_ops
    out = {}
    for k, d in MERGE_VARS.items():
        try:
            exists = cmds_r12b_ops.optionVar(exists=k)
            v = cmds_r12b_ops.optionVar(q=k) if exists else d
        except Exception:
            v = d
        out[k] = v
    return out


def performAnimLayerMerge(*args):
    """MEL ``performAnimLayerMerge 0``: Merge Layers on the Layer Editor's selected layers with the saved options
    (``performAnimLayerMerge 1`` opens the options in Maya: here it merges too, there is no window from a script)."""
    from ..operators import anim_layer_merge
    o = merge_options()
    scene = bpy.context.scene
    names = anim_layer_merge.layers_to_merge(scene, include_children=bool(o["animLayerMergeChilds"]))
    if not names:
        return None
    res = anim_layer_merge.merge(
        scene, names, to_bottom=bool(o["animLayerMergeUp"]),
        result_mode={0: "Automatic", 1: "Additive", 2: "Override"}.get(int(o["animLayerMergeResultType"]), "Automatic"),
        delete=bool(o["animLayerMergeDeleteLayers"]), sample_by=float(o["animLayerMergeByTime"]),
        oversampling=int(o["animLayerMergeOversamplingRate"]), smart=bool(o["animLayerMergeSmartBake"]),
        fidelity=bool(o["animLayerMergeSmartFidelity"]), tolerance=float(o["animLayerMergeSmartFidelityDelta"]))
    return res


# --- animLayer -q -findCurveForPlug and queries on the curve it names ------------------------------------------------

from . import cmds_shim as _shim_mod  # noqa: E402
_PREV = {n: getattr(_shim_mod, n) for n in ("animLayer", "keyframe", "keyTangent")}
_TOKENS = {}          # curve name -> (object name, layer, data path, index, Maya key)


def _token_name(ob, key, layer):
    from .cmds_anim import long_attr
    attr = long_attr(key)
    return f"{ob.name}_{attr}" if layer == _al().BASE else f"{ob.name}_{attr}_{layer}_inputB"


def animLayer(*args, **kwargs):
    """``animLayer L -q -findCurveForPlug node.attr``: the name of the layer's curve for that attribute (None when
    the layer has none, or when the object has no layers); other flags: command_line/cmds_anim_ops2.animLayer."""
    plug = kwargs.get("findCurveForPlug", kwargs.get("fcv"))
    if plug is None or not (kwargs.get("query") or kwargs.get("q")):
        return _PREV["animLayer"](*args, **kwargs)
    from .cmds_anim_ops2 import _plug_keys
    al = _al()
    layer = str(list(_flatten(args))[0]) if args else al.selected(bpy.context.scene).name
    out = []
    for ob, keys in _plug_keys([plug]):
        if not isinstance(ob, bpy.types.Object) or not al.has_layers(ob) or layer not in al.tracks(ob):
            continue
        for key in keys:
            fc = _layer_fcurve(ob, key, layer)
            if fc is None or not len(fc.keyframe_points):
                continue
            path, idx, _k = _cb().channel_path(key, ob)
            if layer == al.BASE and not any(n != al.BASE and al.is_member(ob, n, path, max(idx, 0))
                                            for n in al.tracks(ob)):
                continue        # Maya: an attribute no layer blends any more has its curve connected directly
            name = _token_name(ob, key, layer)
            _TOKENS[name] = (ob.name, layer, path, max(idx, 0), key)
            out.append(name)
    return out or None


def _layer_fcurve(ob, key, layer):
    al = _al()
    try:
        path, idx, _k = _cb().channel_path(key, ob)
    except Exception:
        return None
    tr = al.tracks(ob).get(layer)
    if tr is None:
        return None
    return al._fcurve(al._strip(tr).action, path, max(idx, 0))


def _token(args):
    names = [str(a) for a in _flatten(args)]
    if len(names) != 1 or names[0] not in _TOKENS:
        return None
    obn, layer, path, idx, key = _TOKENS[names[0]]
    ob = bpy.data.objects.get(obn)
    if ob is None:
        return None
    fc = _layer_fcurve(ob, key, layer)
    return (ob, key, fc) if fc is not None else None


def keyframe(*args, **kwargs):
    """keyframe -q on a layer curve named by ``animLayer -q -findCurveForPlug`` (-tc / -vc / -kc)."""
    got = _token(args) if (kwargs.get("query") or kwargs.get("q")) else None
    if got is None:
        return _PREV["keyframe"](*args, **kwargs)
    from .cmds_shim import from_internal
    ob, key, fc = got
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    if kwargs.get("keyframeCount") or kwargs.get("kc"):
        return len(pts)
    out = []
    for p in pts:
        if kwargs.get("timeChange") or kwargs.get("tc"):
            out.append(float(p.co.x))
        if kwargs.get("valueChange") or kwargs.get("vc"):
            out.append(float(from_internal(key, p.co.y, ob)))
    return out or None


def keyTangent(*args, **kwargs):
    """keyTangent -q on a layer curve named by ``animLayer -q -findCurveForPlug`` (-itt / -ott / -ia / -oa)."""
    got = _token(args) if (kwargs.get("query") or kwargs.get("q")) else None
    if got is None:
        return _PREV["keyTangent"](*args, **kwargs)
    from .cmds_anim import side_name
    from .cmds_anim_ops import _angle, _unit
    from ..operators import maya_tangents
    ob, key, fc = got
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    chars = maya_tangents._stored(fc, [p.co.x for p in fc.keyframe_points])
    unit = _unit(key, ob)
    out = []
    for p in pts:
        if kwargs.get("inTangentType") or kwargs.get("itt"):
            out.append(side_name(fc, p, 0, chars))
        if kwargs.get("outTangentType") or kwargs.get("ott"):
            out.append(side_name(fc, p, 1, chars))
        if kwargs.get("inAngle") or kwargs.get("ia"):
            out.append(_angle(p, 0, unit))
        if kwargs.get("outAngle") or kwargs.get("oa"):
            out.append(_angle(p, 1, unit))
    return out or None


def animLayerEditorOnSelect(layer, on=1, *_rest):
    """MEL ``animLayerEditorOnSelect "L" 1``: the Layer Editor's selection callback: layer L (un)selected."""
    name = str(layer).strip('"')
    al = _al()
    scene = bpy.context.scene
    for i, e in enumerate(al.layers(scene)):
        if e.name == name:
            e.picked = str(on).strip('"') not in ("0", "false", "False")
            if e.picked and scene.allset_anim_layer_index != i:
                scene.allset_anim_layer_index = i
            return True
    return False


MEL_PROCS = ("performAnimLayerMerge", "animLayerEditorOnSelect")
__all__ = ["bakeResults", "performAnimLayerMerge", "animLayer", "keyframe", "keyTangent", "animLayerEditorOnSelect"]
