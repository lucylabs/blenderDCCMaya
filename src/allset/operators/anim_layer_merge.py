# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Animation Layer Editor > Layers > Merge Layers and its option window (Merge Layers Options), measured in GUI
Maya 2027.3 (parity/ui/alayer_gui_probe.py; Maya shows no dialog while merging or baking layers):

Options (option variables animLayerMerge*): Merge To: Top Selected Layer / Bottom Selected Layer (default Bottom);
Layers Hierarchy: Selected / Include Children; Result Layer Mode: Automatic / Additive / Override; Delete Baked
Layers (on); Sample by (1.0); Oversampling Rate (1); Smart Bake (off); Increase Fidelity (off, with Smart Bake);
Fidelity Keys Tolerance (5.0 %).

Which layers: the selected layers; one selected layer merges with the layer above it (BaseAnimation alone too); no
selected layer = every layer but BaseAnimation.

Result: with BaseAnimation among them, BaseAnimation's curves get the layered result (the merged layers' member
attributes, every sample of the key range of BaseAnimation and the merged layers) and the layers go; else a new
layer ``Merged_Layer`` (Additive: the merged layers' contribution; Override: the full result; Automatic = Override
when any merged layer is) holds every member attribute, keyed over the merged layers' key range. Delete Baked Layers
off keeps the merged layers, muted. Sample by steps from the range start and stops at the last sample <= the end
(Sample by 2 on 1-20 = 1 3 ... 19); Oversampling Rate divides the step. Smart Bake keys each attribute at its own
curves' key times plus the range ends (operators/anim_bake_smart.py).
"""

import bpy
from bpy.props import BoolProperty, EnumProperty, FloatProperty, IntProperty, StringProperty

from . import anim_bake_smart as bs
from . import anim_layers as al

MERGED = "Merged_Layer"
MERGE_TO = ("Top Selected Layer", "Bottom Selected Layer")
HIERARCHY = ("Selected", "Include Children")
RESULT_MODES = ("Automatic", "Additive", "Override")


def layers_to_merge(scene, include_children=False):
    """Maya's merge set (module docstring), stack order bottom first."""
    ls = list(al.layers(scene))
    picked = [i for i, e in enumerate(ls) if e.picked]
    if not picked:
        return [e.name for e in ls if e.name != al.BASE]
    if len(picked) == 1:
        i = picked[0]
        return [ls[i].name] + ([ls[i + 1].name] if i + 1 < len(ls) else [])
    return [ls[i].name for i in picked]


def _channels(ob, names, visibility=False):
    """[(Maya key, path, index)] of the member attributes of ``ob`` in the merged layers (numbers only; visibility
    too with ``visibility``: Maya bakes it into BaseAnimation like any member attribute)."""
    from ..ui import channel_box as cb
    out, seen = [], set()
    for n in names:
        if n == al.BASE or n not in al.tracks(ob):
            continue
        for k in al.member_keys(ob, n):
            try:
                path, idx, kind = cb.channel_path(k, ob)
            except Exception:
                continue
            if kind == "VIS":
                if visibility and ("hide_viewport", 0) not in seen:
                    seen.add(("hide_viewport", 0))
                    out.append((k, "hide_viewport", 0))
                continue
            if (path, max(idx, 0)) in seen:
                continue
            try:
                v = ob.path_resolve(path)
                v = v[idx] if idx >= 0 else v
            except Exception:
                continue
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                continue
            seen.add((path, max(idx, 0)))
            out.append((k, path, max(idx, 0)))
    return out


def _key_times(ob, names, path=None, idx=None):
    out = set()
    for n in names:
        for fc in al.layer_curves(ob, n):
            if path is not None and (fc.data_path != path or fc.array_index != idx):
                continue
            out |= {kp.co.x for kp in fc.keyframe_points}
    return out


def _value(ob, path, idx, frame, scene, merged, top, base_in, additive):
    if path == "hide_viewport":
        return float(bool(ob.hide_viewport))
    steps = al._steps(ob, path, idx, frame, scene)
    order = [e.name for e in al.layers(scene)]
    rank = {n: i for i, n in enumerate(order)}
    top = rank.get(top, len(order))
    upto = [s for s in steps if rank.get(s[0], -1) <= top]
    start = al.below_value(ob, path, idx, frame)
    if not any(s[0] == al.BASE and s[3] is not None for s in upto):
        start = _static(ob, path, idx, start)
    with_ = al.compose([(m, w, x) for _n, m, w, x in upto if x is not None], start)
    if base_in or not additive:
        return with_
    without = al.compose([(m, w, x) for n, m, w, x in upto if x is not None and n not in merged], start)
    if al.is_scale(path):
        return with_ / without if abs(without) > 1e-12 else 1.0
    return with_ - without


def _static(ob, path, idx, default):
    """A channel no layer animates keeps its own value (Maya: the attribute's static value)."""
    try:
        v = ob.path_resolve(path)
        return float(v[idx]) if hasattr(v, "__len__") else float(v)
    except Exception:
        return default


def merge(scene, names, to_bottom=True, result_mode="Automatic", delete=True, sample_by=1.0, oversampling=1,
          smart=False, fidelity=False, tolerance=5.0):
    """Merge the layers ``names`` (module docstring). Returns the result layer's name, None when nothing merges."""
    from . import anim_layers_204 as a204
    ls = al.layers(scene)
    order = [e.name for e in ls]
    names = [n for n in order if n in set(names)]
    merged = [n for n in names if n != al.BASE]
    if not merged:
        return None
    info = {e.name: e for e in ls}
    base_in = al.BASE in names
    top_name = names[-1]
    objects = []
    for n in merged:
        for ob in al.members(scene, n):
            if isinstance(ob, bpy.types.Object) and ob not in objects:
                objects.append(ob)
    if base_in:
        dest, additive = al.BASE, False
    else:
        if result_mode == "Automatic":
            override = any(info[n].override for n in merged)
        else:
            override = result_mode == "Override"
        additive = not override
        idxs = [order.index(n) for n in merged]
        above = (min(idxs) - 1) if to_bottom else max(idxs)
        e = a204.insert_layer(scene, a204.maya_name(scene, MERGED), above)
        e.override = override
        dest = e.name
    step = float(sample_by or 1.0) / max(1, int(oversampling or 1))
    src_names = merged + ([al.BASE] if base_in else [])
    plans = []
    for ob in objects:
        chans = _channels(ob, merged, visibility=base_in)
        times = _key_times(ob, src_names)
        if not times or not chans:
            continue
        lo, hi = min(times), max(times)
        frames = bs.sample_times(lo, hi, step)
        recs_by = []
        for key, path, idx in chans:
            samples = {round(f, 6): _value(ob, path, idx, f, scene, merged, top_name, base_in, additive)
                       for f in frames}
            if smart:
                ts = bs.smart_times(_key_times(ob, src_names, path, idx), lo, hi)

                def sample_at(x, path=path, idx=idx, samples=samples):
                    v = samples.get(round(x, 6))
                    return v if v is not None else _value(ob, path, idx, x, scene, merged, top_name, base_in, additive)
                recs = bs.smart_upstream(ts, sample_at, layered=True)
                if fidelity:
                    from ..command_line import cmds_alayer_ops
                    recs = cmds_alayer_ops._fidelity(recs, samples, lo, hi, tolerance)
            else:
                recs = [(f, samples[round(f, 6)], "auto", "auto", None, None) for f in frames]
            recs_by.append((key, path, idx, recs))
        plans.append((ob, recs_by))
    for ob, recs_by in plans:
        if dest != al.BASE:
            al.add_attrs(scene, ob, dest, [k for k, _p, _i, _r in recs_by])
        act = al._strip(al.tracks(ob)[dest]).action
        for key, path, idx, recs in recs_by:
            fc = al._fcurve(act, path, idx) or al._new_fcurve(ob, act, path, idx)
            if fc is not None:
                bs.write_keys(fc, recs)
        ob.update_tag(refresh={'TIME'})
    for n in merged:
        if delete:
            for ob in list(al.members(scene, n)):
                al.remove_object(scene, ob, n)
            i = next((i for i, x in enumerate(al.layers(scene)) if x.name == n), None)
            if i is not None:
                al.layers(scene).remove(i)
        else:
            info_n = next((x for x in al.layers(scene) if x.name == n), None)
            if info_n is not None:
                info_n.mute = True
    if delete:
        for ob in objects:
            if set(al.tracks(ob)) == {al.BASE}:
                unlayer(ob)
    ls = al.layers(scene)
    for x in ls:
        if x.picked:
            x.picked = False
    j = next((i for i, x in enumerate(ls) if x.name == dest), 0)
    scene.allset_anim_layer_index = j
    al.sync(scene)
    scene.frame_set(scene.frame_current)
    return dest


def unlayer(ob):
    """An object left with only BaseAnimation plays its curves directly again (Maya removes the blend nodes: the
    attribute's curve is connected straight to it)."""
    tr = al.tracks(ob).get(al.BASE)
    if tr is None:
        return
    act = al._strip(tr).action
    ad = ob.animation_data
    sl = al._slot(act)
    ad.nla_tracks.remove(tr)
    if MARK_KEY in act:
        del act[MARK_KEY]
    ad.action = act
    if sl is not None and hasattr(ad, "action_slot"):
        ad.action_slot = sl
    ad.action_influence = 1.0
    ob.update_tag(refresh={'TIME'})


MARK_KEY = al.MARK


# --- operator and option window -----------------------------------------------------------------------------------

class ALLSET_OT_anim_layer_merge_layers(bpy.types.Operator):
    """Merge the selected animation layers (Maya Layers > Merge Layers; one selected layer merges with the layer above
    it, none = every layer)"""
    bl_idname = "allset.anim_layer_merge_layers"
    bl_label = "Merge Layers"
    bl_options = {'UNDO'}

    layer: StringProperty(options={'SKIP_SAVE', 'HIDDEN'})
    merge_to: EnumProperty(name="Merge To", items=[(x, x, "") for x in MERGE_TO], default=MERGE_TO[1],
                           options={'SKIP_SAVE'})
    hierarchy: EnumProperty(name="Layers Hierarchy", items=[(x, x, "") for x in HIERARCHY], default=HIERARCHY[0],
                            options={'SKIP_SAVE'})
    result_mode: EnumProperty(name="Result Layer Mode", items=[(x, x, "") for x in RESULT_MODES],
                              default=RESULT_MODES[0], options={'SKIP_SAVE'})
    delete: BoolProperty(name="Delete Baked Layers", default=True, options={'SKIP_SAVE'})
    sample_by: FloatProperty(name="Sample by", default=1.0, min=0.0001, options={'SKIP_SAVE'})
    oversampling: IntProperty(name="Oversampling Rate", default=1, min=1, options={'SKIP_SAVE'})
    smart: BoolProperty(name="Smart Bake", default=False, options={'SKIP_SAVE'})
    fidelity: BoolProperty(name="Increase Fidelity", default=False, options={'SKIP_SAVE'})
    tolerance: FloatProperty(name="Fidelity Keys Tolerance", default=5.0, min=0.0, options={'SKIP_SAVE'})

    def execute(self, context):
        scene = context.scene
        if self.layer:
            names = [self.layer]
            ls = [e.name for e in al.layers(scene)]
            i = ls.index(self.layer) if self.layer in ls else -1
            if 0 <= i < len(ls) - 1:
                names.append(ls[i + 1])
        else:
            names = layers_to_merge(scene, self.hierarchy == HIERARCHY[1])
        if not [n for n in names if n != al.BASE]:
            self.report({'WARNING'}, "No animation layers to merge")
            return {'CANCELLED'}
        res = merge(scene, names, to_bottom=self.merge_to == MERGE_TO[1], result_mode=self.result_mode,
                    delete=self.delete, sample_by=self.sample_by, oversampling=self.oversampling, smart=self.smart,
                    fidelity=self.smart and self.fidelity, tolerance=self.tolerance)
        if res is None:
            self.report({'WARNING'}, "No animation layers to merge")
            return {'CANCELLED'}
        from . import anim_layers_204
        anim_layers_204.redraw(context)
        return {'FINISHED'}


def _run_merge(context, v):
    return bpy.ops.allset.anim_layer_merge_layers(
        'EXEC_DEFAULT', merge_to=v["merge_to"], hierarchy=v["hierarchy"], result_mode=v["result_mode"],
        delete=bool(v["delete"]), sample_by=float(v["sample_by"]), oversampling=int(v["oversampling"]),
        smart=bool(v["smart"]), fidelity=bool(v["fidelity"]), tolerance=float(v["tolerance"]))


def windows():
    from .option_windows_spec import F, Window
    return [
        Window("anim_layer_merge", "Merge Layers Options", "Merge", ("allset.anim_layer_merge_layers", {}), [
            F("merge_to", "Merge To:", "enum", MERGE_TO[1], items=MERGE_TO),
            F("hierarchy", "Layers Hierarchy:", "enum", HIERARCHY[0], items=HIERARCHY),
            F("result_mode", "Result Layer Mode:", "enum", RESULT_MODES[0], items=RESULT_MODES),
            F("delete", "Delete Baked Layers:", "bool", True),
            F("sample_by", "Sample by:", "float", 1.0, lo=0.0),
            F("oversampling", "Oversampling Rate:", "int", 1, lo=1),
            F("smart", "Smart Bake:", "bool", False),
            F("fidelity", "Increase Fidelity:", "bool", False),
            F("tolerance", "Fidelity Keys Tolerance:", "float", 5.0, lo=0.0, hi=100.0)],
            # bound by its command (match); opened from the Layer Editor's Layers menu box (ui/layer_editor_anim.py)
            _run_merge,
            enabled=lambda values, name: (name not in ("fidelity", "tolerance") or values["smart"])
            and (name != "tolerance" or values["fidelity"]),
            missing=("Layers Hierarchy: Include Children (the kit's layers have no child layers)",)),
    ]


classes = (ALLSET_OT_anim_layer_merge_layers,)
