"""DCC Workflows fork: the Y-up display contract (axis_display, ui/cb_values, ui/cb_keys, the Up Axis preference).
Maya X = Blender X, Maya Y = Blender Z, Maya Z = -Blender Y; Blender data stays Z-up. Opts in to Y-up."""

import math
from importlib import import_module

import bpy
from mathutils import Euler, Matrix, Vector

import kit

UP_AXIS = 'Y'

ad = import_module(kit.MODULE + ".axis_display")
prefs_mod = import_module(kit.MODULE + ".preferences")
cv = import_module(kit.MODULE + ".ui.cb_values")
ck = import_module(kit.MODULE + ".ui.cb_keys")

TOL = 1e-6


def _prefs():
    return bpy.context.preferences.addons[kit.MODULE].preferences


def _cube():
    ob = bpy.data.objects.get("yupCube")
    if ob is None:
        ob = bpy.data.objects.new("yupCube", bpy.data.meshes.new("yupCube"))
        bpy.context.scene.collection.objects.link(ob)
    ob.animation_data_clear()
    ob.rotation_mode = 'XZY'
    ob.location, ob.rotation_euler, ob.scale = (0, 0, 0), (0, 0, 0), (1, 1, 1)
    return ob


def test_opt_in_is_y():
    assert _prefs().display_up_axis == 'Y' and ad.on()


def test_translate_scale_mapping():
    ob = _cube()
    ob.location = (1, 2, 3)
    assert [round(cv.get_value(ob, k), 6) for k in ("tx", "ty", "tz")] == [1, 3, -2]
    cv.set_value(ob, "tz", 5)
    assert abs(ob.location.y + 5) < TOL, tuple(ob.location)
    ob.scale = (1, 2, 3)
    assert [round(cv.get_value(ob, k), 6) for k in ("sx", "sy", "sz")] == [1, 3, 2]


def test_rotation_exact_every_order():
    """Maya angles -> Blender matrix equals C @ R_maya @ C^-1 for every Maya rotate order, and reads back."""
    ob = _cube()
    C = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))
    ang = (math.radians(20), math.radians(35), math.radians(-50))
    checks = kit.Checks()
    for maya_order, border in ad.ORDER_M2B.items():
        ob.rotation_mode = border
        ob.rotation_euler = (0, 0, 0)
        for k, a in zip(("rx", "ry", "rz"), ang):
            cv.set_value(ob, k, a)
        want = C @ Euler(ang, maya_order.upper()).to_matrix() @ C.transposed()
        got = ob.rotation_euler.to_matrix()
        checks(f"exact {maya_order}", max(abs(a - b) for r1, r2 in zip(want, got) for a, b in zip(r1, r2)) < 1e-5)
        checks(f"readback {maya_order}",
               all(abs(cv.get_value(ob, k) - a) < 1e-6 for k, a in zip(("rx", "ry", "rz"), ang)))
    checks.done()


def test_quaternion_ry_spins_about_world_z():
    ob = _cube()
    ob.rotation_mode = 'QUATERNION'
    ob.rotation_quaternion = (1, 0, 0, 0)
    cv.set_value(ob, "ry", math.radians(30))
    v = ob.rotation_quaternion.to_matrix() @ Vector((1, 0, 0))
    want = Vector((math.cos(math.radians(30)), math.sin(math.radians(30)), 0))
    assert (v - want).length < 1e-5, tuple(v)


def test_key_translate_y_keys_location_2():
    ob = _cube()
    cv.keyframe(ob, "ty")
    fcs = [(fc.data_path, fc.array_index) for fc in cv.channel_fcurves(ob, "ty")]
    assert ("location", 2) in fcs, fcs


def test_lock_translate_z_locks_location_1():
    ob = _cube()
    ck.set_locked(ob, "tz", True)
    try:
        assert ob.lock_location[1] and not ob.lock_location[2], tuple(ob.lock_location)
    finally:
        ck.set_locked(ob, "tz", False)


def test_channel_path_and_sign():
    ob = _cube()
    assert ck.channel_path("ty", ob)[:2] == ("location", 2), ck.channel_path("ty", ob)
    assert ck.channel_path("tz", ob)[:2] == ("location", 1), ck.channel_path("tz", ob)
    assert ck.channel_sign("tz", ob) == -1 and ck.channel_sign("ty", ob) == 1
    assert ck.channel_path("sz", ob)[:2] == ("scale", 1) and ck.channel_sign("sz", ob) == 1


def test_up_axis_hooks_and_switch():
    """The preference switches axis_display and runs the hooks (the keymap registers one)."""
    import_module(kit.MODULE + ".keymap").generate_data()
    assert prefs_mod.UP_AXIS_HOOKS, "no UP_AXIS_HOOKS registered"
    p = _prefs()
    try:
        p.display_up_axis = 'Z'
        assert not ad.on()
        p.display_up_axis = 'Y'
        assert ad.on()
    finally:
        kit.set_up_axis('Y')


def test_z_mode_channels_are_blender_axes():
    ob = _cube()
    ob.rotation_mode = 'XYZ'
    kit.set_up_axis('Z')
    try:
        ob.location = (1, 2, 3)
        assert not ad.on()
        assert abs(cv.get_value(ob, "ty") - 2) < TOL and abs(cv.get_value(ob, "tz") - 3) < TOL
        assert ck.channel_path("ty", ob)[:2] == ("location", 1) and ck.channel_sign("tz", ob) == 1
    finally:
        kit.set_up_axis('Y')
