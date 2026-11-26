"""Smart Bake / Sparse Curve Bake / oversampling / animation-layer bakes and Merge Layers (tag alayer), against the
numbers Maya 2027.3 gave (parity 3600-3631; mayapy and GUI Maya goldens). Pure helpers too."""

from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
bs = import_module(kit.MODULE + ".operators.anim_bake_smart")
al = import_module(kit.MODULE + ".operators.anim_layers")
merge_mod = import_module(kit.MODULE + ".operators.anim_layer_merge")
ow = import_module(kit.MODULE + ".operators.option_windows")


def _clear():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    for act in list(bpy.data.actions):
        bpy.data.actions.remove(act)
    scene = bpy.context.scene
    while len(scene.allset_anim_layers):
        scene.allset_anim_layers.remove(0)
    scene.frame_end = 20
    scene.frame_start = 1
    scene.use_preview_range = False
    scene.frame_set(1)


def _direct(name, tt="auto"):
    c = cmds.polyCube(n=name)[0]
    for t, v in ((1, 0), (7, 4), (13, 1), (20, 3)):
        cmds.setKeyframe(c, attribute="translateY", t=t, v=v, itt=tt, ott=tt)
    cmds.setKeyframe(c, attribute="translateX", t=3, v=2)
    cmds.setKeyframe(c, attribute="translateX", t=9, v=2)
    return c


def _keys(plug):
    t = cmds.keyframe(plug, q=True, tc=True) or []
    v = [round(x, 4) for x in cmds.keyframe(plug, q=True, vc=True) or []]
    return t, v, cmds.keyTangent(plug, q=True, itt=True), cmds.keyTangent(plug, q=True, ott=True)


def test_pure_helpers():
    assert bs.sample_times(1, 20, 2) == [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    assert bs.sample_times(1, 3, 0.5) == [1, 1.5, 2, 2.5, 3]
    assert bs.smart_times([3, 9, 25], 1, 20) == [1.0, 3.0, 9.0, 20.0]
    plan = bs.cut_kinds([(1, 0, "auto", "auto"), (7, 4, "auto", "auto"), (13, 1, "auto", "auto"),
                         (20, 3, "auto", "auto")], 3, 15)
    assert [p[0] for p in plan] == [3, 7, 13, 15]
    assert (plan[0][2], plan[0][3], plan[-1][2], plan[-1][3]) == ("auto", "FIXED", "FIXED", "auto")
    assert plan[2][3] == "FIXED"           # the last key before the cut end: its out side re-measured
    si, so = bs.numeric_slopes(lambda t: 2.0 * t, 5.0)
    assert abs(si - 2.0) < 1e-9 and abs(so - 2.0) < 1e-9


def test_smart_direct_keeps_the_curve():
    """parity 3600 / 3601: the curve's own keys + the range ends, types kept."""
    _clear()
    c = _direct("box")
    cmds.bakeResults(c, attribute=["tx", "ty"], t=(1, 20), simulation=True, smart=True)
    assert _keys("box.ty")[:2] == ([1.0, 7.0, 13.0, 20.0], [0.0, 4.0, 1.0, 3.0])
    assert _keys("box.tx")[:2] == ([1.0, 3.0, 9.0, 20.0], [2.0, 2.0, 2.0, 2.0])
    c = _direct("lin", "linear")
    cmds.bakeResults(c, attribute=["ty"], t=(1, 20), simulation=True, smart=True)
    assert _keys("lin.ty")[2] == ["linear"] * 4


def test_smart_cut_range_fixed_ends():
    """parity 3602: Maya's numerical end tangents (41.75 / 19.19 degrees on the Auto curve)."""
    _clear()
    _direct("box")
    cmds.bakeResults("box", attribute=["ty"], t=(3, 15), simulation=True, smart=True)
    t, v, itt, ott = _keys("box.ty")
    assert t == [3.0, 7.0, 13.0, 15.0] and v == [1.037, 4.0, 1.0, 1.3965], (t, v)
    assert itt == ["auto", "auto", "auto", "fixed"] and ott == ["fixed", "auto", "fixed", "auto"], (itt, ott)
    oa = cmds.keyTangent("box.ty", q=True, oa=True)
    ia = cmds.keyTangent("box.ty", q=True, ia=True)
    assert abs(oa[0] - 41.75) < 0.01 and abs(oa[2] - 0.23) < 0.01 and abs(ia[3] - 19.19) < 0.01, (ia, oa)


def test_sparse_keeps_keys_and_adds_ends():
    """parity 3603: keys as they were, Auto keys at the range ends where none."""
    _clear()
    _direct("box")
    cmds.bakeResults("box", attribute=["ty", "tx"], t=(3, 15), simulation=True, sparseAnimCurveBake=True)
    assert _keys("box.ty")[:2] == ([3.0, 7.0, 13.0, 15.0], [1.037, 4.0, 1.0, 1.3965])
    assert _keys("box.tx")[0] == [3.0, 9.0, 15.0]
    _clear()
    _direct("box")
    cmds.bakeResults("box", attribute=["ty", "tx"], t=(3, 15), simulation=True, sparseAnimCurveBake=True,
                     preserveOutsideKeys=True)
    assert _keys("box.ty")[0] == [1.0, 7.0, 13.0, 20.0]     # untouched
    assert _keys("box.tx")[0] == [3.0, 9.0, 15.0]            # nothing kept beyond 15: the end key added


def test_oversampling_half_frames():
    """parity 3607: Oversampling Rate 2 = a key every half frame."""
    _clear()
    loc = cmds.spaceLocator(n="loc")[0]
    cmds.setKeyframe(loc, attribute="translateY", t=1, v=0)
    cmds.setKeyframe(loc, attribute="translateY", t=10, v=4)
    box = cmds.polyCube(n="box")[0]
    cmds.pointConstraint(loc, box)
    cmds.bakeResults(box, attribute=["ty"], t=(1, 10), simulation=True, oversamplingRate=2)
    t = cmds.keyframe("box.ty", q=True, tc=True)
    assert len(t) == 19 and t[1] == 1.5, t


def _layered(second=False, override=False):
    _clear()
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (10, 4), (20, 1)):
        cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
    cmds.setKeyframe(c, attribute="translateX", t=1, v=1)
    cmds.setKeyframe(c, attribute="translateX", t=20, v=3)
    cmds.select(c)
    lay = cmds.animLayer("layerA", addSelectedObjects=True, override=override)
    cmds.setKeyframe(c, attribute="translateY", t=5, v=3, animLayer=lay)
    cmds.setKeyframe(c, attribute="translateY", t=15, v=2, animLayer=lay)
    if second:
        lay2 = cmds.animLayer("layerB", addSelectedObjects=True)
        cmds.setKeyframe(c, attribute="translateX", t=8, v=2, animLayer=lay2)
        cmds.setKeyframe(c, attribute="translateY", t=12, v=5, animLayer=lay2)
    cmds.select(clear=True)
    return c


MAYA_BASE_A = [1.332, 1.4691, 1.8368, 2.369, 3.0, 3.6126, 4.1044, 4.4315, 4.5499, 4.416, 4.0609, 3.5837, 3.0425,
               2.4953, 2.0, 1.556, 1.148, 0.812, 0.584, 0.5]


def _ty():
    return [round(cmds.getAttr("box.ty", t=f), 4) for f in range(1, 21)]


def test_bake_layered_keeps_layers_like_maya():
    """parity 3608: BaseAnimation gets the layered result, the layer stays (Maya then adds it again)."""
    _layered()
    cmds.bakeResults(["box.tx", "box.ty"], t=(1, 20), simulation=True)
    cv = cmds.animLayer("BaseAnimation", q=True, findCurveForPlug="box.ty")[0]
    assert [round(x, 4) for x in cmds.keyframe(cv, q=True, vc=True)] == MAYA_BASE_A
    assert abs(cmds.getAttr("box.ty", t=1) - 2.6639) < 1e-3


def test_bake_layered_new_layer_and_remove_attrs():
    """parity 3609 / 3610: Bake To New Layer (Override BakeResults) and Baked layers: Remove Attributes."""
    _layered()
    cmds.bakeResults(["box.tx", "box.ty"], t=(1, 20), simulation=True, bakeOnOverrideLayer=True)
    names = [e.name for e in al.layers(bpy.context.scene)]
    assert names[-1] == "BakeResults" and al.layers(bpy.context.scene)[-1].override, names
    assert _ty() == MAYA_BASE_A
    _layered()
    cmds.bakeResults(["box.tx", "box.ty"], t=(1, 20), simulation=True, removeBakedAttributeFromLayer=True)
    assert _ty() == MAYA_BASE_A
    assert cmds.animLayer("BaseAnimation", q=True, findCurveForPlug="box.ty") is None   # unblended: direct curve


def test_merge_layers_with_base():
    """parity 3620 (GUI Maya): BaseAnimation + layerA merge into BaseAnimation on every frame, the layer goes."""
    _layered()
    cmds.animLayer("BaseAnimation", e=True, selected=True)
    cmds.animLayer("layerA", e=True, selected=True)
    cmds.performAnimLayerMerge("0")
    assert [e.name for e in al.layers(bpy.context.scene)] == ["BaseAnimation"]
    assert not al.has_layers(bpy.data.objects["box"])
    assert _ty() == MAYA_BASE_A
    assert len(cmds.keyframe("box.ty", q=True, tc=True)) == 20


def test_merge_two_layers_new_layer_and_smart():
    """parity 3621 / 3627: Merged_Layer (additive) over the layers' key range; Smart Bake keys each attribute at its
    own curves' key times plus the range ends."""
    _layered(second=True)
    for n in ("layerA", "layerB"):
        cmds.animLayer(n, e=True, selected=True)
    merge_mod.merge(bpy.context.scene, ["layerA", "layerB"])
    assert [e.name for e in al.layers(bpy.context.scene)] == ["BaseAnimation", "Merged_Layer"]
    assert abs(cmds.getAttr("box.ty", t=1) - 2.7483) < 1e-3
    cv = cmds.animLayer("Merged_Layer", q=True, findCurveForPlug="box.ty")[0]
    assert cmds.keyframe(cv, q=True, tc=True) == [float(f) for f in range(5, 16)]
    _layered(second=True)
    merge_mod.merge(bpy.context.scene, ["layerA", "layerB"], smart=True)
    cv = cmds.animLayer("Merged_Layer", q=True, findCurveForPlug="box.ty")[0]
    assert cmds.keyframe(cv, q=True, tc=True) == [5.0, 12.0, 15.0]
    cv = cmds.animLayer("Merged_Layer", q=True, findCurveForPlug="box.tx")[0]
    assert cmds.keyframe(cv, q=True, tc=True) == [5.0, 8.0, 15.0]


def test_merge_selection_rules_and_keep():
    """No layer selected = every layer; one selected = with the layer above; Delete Baked Layers off = muted."""
    _layered(second=True)
    assert merge_mod.layers_to_merge(bpy.context.scene) == ["layerA", "layerB"]
    cmds.animLayer("BaseAnimation", e=True, selected=True)
    assert merge_mod.layers_to_merge(bpy.context.scene) == ["BaseAnimation", "layerA"]
    merge_mod.merge(bpy.context.scene, ["layerA", "layerB"], delete=False)
    ls = {e.name: e for e in al.layers(bpy.context.scene)}
    assert ls["layerA"].mute and ls["layerB"].mute and "Merged_Layer" in ls


def test_option_windows_have_mayas_fields():
    """Merge Layers Options and Bake Simulation Options: Maya 2027.3's labels and defaults (GUI dump)."""
    w = ow._BY_KEY["anim_layer_merge"]
    assert w.title == "Merge Layers Options"
    labels = [f.label for f in w.fields]
    assert labels == ["Merge To:", "Layers Hierarchy:", "Result Layer Mode:", "Delete Baked Layers:", "Sample by:",
                      "Oversampling Rate:", "Smart Bake:", "Increase Fidelity:", "Fidelity Keys Tolerance:"]
    d = w.defaults()
    assert d["merge_to"] == "Bottom Selected Layer" and d["delete"] and d["tolerance"] == 5.0 and not d["smart"]
    b = ow._BY_KEY["bake_simulation"]
    bl = [f.label for f in b.fields]
    for label in ("Bake To:", "Baked layers:", "Oversampling Rate:", "Smart Bake:", "Increase Fidelity:",
                  "Fidelity Keys Tolerance:", "Sparse curve bake:", "Unroll Rotation:"):
        assert label in bl, label
    assert not any("Smart Bake" in m or "Sparse" in m for m in b.missing)
    assert b.enabled(b.defaults(), "fidelity") is False and b.enabled({**b.defaults(), "smart": True}, "fidelity")
