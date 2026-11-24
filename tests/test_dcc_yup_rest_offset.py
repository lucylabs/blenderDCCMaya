"""DCC Workflows fork, Y-up display: a camera / light made by the Create menu starts level (Blender Rotate X 90), which
Maya counts as rotate 0 (parity 203 / 204 goldens): the Channel Box reads and writes Maya's numbers through
axis_display.rest_offset; F-curves keep Blender's values. Opts in to Y-up."""

import math
from importlib import import_module

import bpy
from mathutils import Euler

import kit

UP_AXIS = 'Y'

ad = import_module(kit.MODULE + ".axis_display")
cv = import_module(kit.MODULE + ".ui.cb_values")

TOL = 1e-5


def _clear():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)


def _rot(ob):
    return [cv.get_value(ob, k) for k in ("rx", "ry", "rz")]


def test_menu_camera_and_lights_read_maya_zero():
    _clear()
    for kind in ('CAMERA', 'SPOT_LIGHT', 'DIRECTIONAL_LIGHT', 'AREA_LIGHT'):
        bpy.ops.allset.create(kind=kind)
        ob = bpy.context.active_object
        assert abs(ad.rest_offset(ob) - math.pi / 2) < TOL, kind
        assert all(abs(v) < TOL for v in _rot(ob)), (kind, _rot(ob))
    bpy.ops.allset.create(kind='POINT_LIGHT')
    assert ad.rest_offset(bpy.context.active_object) == 0.0          # a point light has no direction


def test_write_keeps_the_rest_turn():
    _clear()
    bpy.ops.allset.create(kind='CAMERA')
    ob = bpy.context.active_object
    cv.set_value(ob, "rx", math.radians(-20))
    cv.set_value(ob, "ry", math.radians(30))
    got = _rot(ob)
    assert abs(got[0] - math.radians(-20)) < TOL and abs(got[1] - math.radians(30)) < TOL, got
    assert abs(ob.rotation_euler.x - math.radians(70)) < TOL, tuple(ob.rotation_euler)   # Blender keeps +90
    cv.keyframe(ob, "rx")
    fc = cv.fcurve(ob, "rx")
    assert fc is not None and abs(fc.keyframe_points[0].co.y - math.radians(70)) < TOL    # Blender's value


def test_other_rotate_orders_go_through_the_matrix():
    _clear()
    bpy.ops.allset.create(kind='SPOT_LIGHT')
    ob = bpy.context.active_object
    ob.rotation_mode = ad.blender_order("yzx")                        # Blender 'ZYX': X is not first
    ob.rotation_euler = Euler((math.pi / 2, 0.0, 0.0), 'ZYX')
    assert all(abs(v) < TOL for v in _rot(ob)), _rot(ob)
    cv.set_value(ob, "ry", math.radians(40))
    cv.set_value(ob, "rx", math.radians(15))
    got = _rot(ob)
    assert abs(got[0] - math.radians(15)) < TOL and abs(got[1] - math.radians(40)) < TOL, got


def test_script_objects_keep_blender_numbers():
    _clear()
    cam = bpy.data.objects.new("plainCam", bpy.data.cameras.new("plainCam"))
    bpy.context.scene.collection.objects.link(cam)
    cam.rotation_mode = 'XZY'
    cam.rotation_euler = (math.radians(90), 0.0, 0.0)
    assert ad.rest_offset(cam) == 0.0 and abs(_rot(cam)[0] - math.radians(90)) < TOL
