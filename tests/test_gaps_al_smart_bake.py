"""Smart Bake rules of round 22 (tag gaps): the Fixed keys of a layered channel's smart bake, Increase Fidelity's one
pass, and Bake Simulation's Smart / Fidelity / Oversampling options on joints (pose bones). Numbers from Maya 2027.3
(parity 3605, 3612, 3630; mayapy probes)."""

from importlib import import_module

import bpy

import kit

bs = import_module(kit.MODULE + ".operators.anim_bake_smart")
mt = import_module(kit.MODULE + ".operators.maya_tangents")
cb = import_module(kit.MODULE + ".ui.channel_box")      # bone selection shim (5.x has no Bone.select)


def _auto_curve(keys):
    """Value function of a Maya Auto curve through ``keys`` [(t, v)] (flat outside)."""
    ts = [float(t) for t, _v in keys]
    vs = [float(v) for _t, v in keys]
    m = mt.slopes(ts, vs)
    return lambda t: bs.hermite(ts, vs, m, m, t)


def test_layered_smart_bake_fixed_keys():
    """parity 3612: BaseAnimation ty keys 1:0 10:4 20:1 + layer keys 5 / 15 -> keys 5 and 10 Fixed (numerical
    slope), 1 / 15 / 20 Auto."""
    base = _auto_curve([(1, 0), (10, 4), (20, 1)])
    layer = _auto_curve([(5, 3 - base(5)), (15, 2 - base(15))])

    def comp(t):
        return base(t) + layer(t)
    recs = bs.smart_upstream([1.0, 5.0, 10.0, 15.0, 20.0], comp, layered=True)
    kinds = [(r[2], r[3]) for r in recs]
    assert kinds == [("auto", "auto"), ("fixed", "fixed"), ("fixed", "fixed"), ("auto", "auto"),
                     ("auto", "auto")], kinds
    assert abs(recs[1][4] - 0.6577) < 2e-3 and abs(recs[2][5] + 0.2777) < 2e-3      # Maya 33.34 / -15.52 degrees
    plain = bs.smart_upstream([1.0, 5.0, 10.0, 15.0, 20.0], comp)       # a constraint-driven channel: all Auto
    assert all(r[2] == r[3] == "auto" for r in plain)


def test_fidelity_one_pass():
    """parity 3605: a point-constrained cube, smart keys 1 3 7 9 13 20, Increase Fidelity 2 % -> keys 2 5 8 11."""
    f = _auto_curve([(1, 0), (7, 4), (13, 1), (20, 3)])
    samples = {float(t): f(t) for t in range(1, 21)}
    got = bs.fidelity_times([1.0, 3.0, 7.0, 9.0, 13.0, 20.0], samples, 2.0)
    assert got == [1, 2, 3, 5, 7, 8, 9, 11, 13, 20], got


def _clear():
    if bpy.context.object is not None and bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    for data in (bpy.data.actions, bpy.data.armatures):
        for d in list(data):
            data.remove(d)
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, 20
    sc.use_preview_range = False
    sc.frame_set(1)


def _rig():
    """Joint ``a`` point-constrained (Copy Location) to an empty keyed in Z at 1 / 7 / 13 / 20 and in X at 3 / 9."""
    _clear()
    sc = bpy.context.scene
    arm = bpy.data.objects.new("skeleton1", bpy.data.armatures.new("skeleton1"))
    sc.collection.objects.link(arm)
    for o in sc.objects:
        o.select_set(False)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    a = arm.data.edit_bones.new("a")
    a.head, a.tail = (0, 0, 0), (0, 0, 1)
    bpy.ops.object.mode_set(mode='OBJECT')
    loc = bpy.data.objects.new("loc", None)
    sc.collection.objects.link(loc)
    for t, v in ((1, 0), (7, 4), (13, 1), (20, 3)):
        loc.location[2] = v
        loc.keyframe_insert("location", index=2, frame=t)
    for t in (3, 9):
        loc.location[0] = 2
        loc.keyframe_insert("location", index=0, frame=t)
    con = arm.pose.bones["a"].constraints.new('COPY_LOCATION')
    con.target = loc
    sc.frame_set(1)
    return arm


def _pose_bake(arm, **kw):
    bpy.ops.object.mode_set(mode='POSE')
    for pb in arm.pose.bones:
        cb.set_bone_selected(pb, True)
    res = bpy.ops.allset.bake_simulation('EXEC_DEFAULT', True, use_time_slider=False, start=1, end=20, **kw)
    bpy.ops.object.mode_set(mode='OBJECT')
    return res


def _times(arm, path, index):
    for fc in kit.fcurves(arm):
        if fc.data_path == path and fc.array_index == index:
            return [round(kp.co.x, 3) for kp in fc.keyframe_points]
    return None


def test_pose_bake_smart_keys_the_target_key_times():
    arm = _rig()
    assert _pose_bake(arm, smart=True) == {'FINISHED'}
    got = _times(arm, 'pose.bones["a"].location', 0)
    assert got == [1.0, 3.0, 7.0, 9.0, 13.0, 20.0], got
    assert arm.pose.bones["a"].constraints[0].mute


def test_pose_bake_smart_fidelity_adds_keys():
    arm = _rig()
    assert _pose_bake(arm, smart=True, fidelity=True, tolerance=2.0) == {'FINISHED'}
    got = _times(arm, 'pose.bones["a"].location', 1)       # the bone's Y = world Z = the target's keyed Z
    assert got == [1.0, 2.0, 3.0, 5.0, 7.0, 8.0, 9.0, 11.0, 13.0, 20.0], got


def test_pose_bake_oversampling_half_frames():
    arm = _rig()
    assert _pose_bake(arm, oversampling=2) == {'FINISHED'}
    got = _times(arm, 'pose.bones["a"].location', 0)
    assert got == [1 + 0.5 * k for k in range(39)], got
