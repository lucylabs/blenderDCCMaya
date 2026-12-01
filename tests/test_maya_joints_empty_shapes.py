"""Controls whose custom shape is an Empty (face-board markers, cube / sphere / arrow controls) draw and pick in the
Maya layout like in Blender: the kit draws Maya-mode controls as wire lines from the shape's edges, and an Empty has
none, so they used to vanish in Maya mode (client feedback, 2026-11-27)."""

from importlib import import_module

import bpy
from mathutils import Vector

import kit

mj = import_module(kit.MODULE + ".ui.maya_joints")
joints = import_module(kit.MODULE + ".operators.joints")

KINDS = ('PLAIN_AXES', 'ARROWS', 'SINGLE_ARROW', 'CIRCLE', 'CUBE', 'SPHERE', 'CONE', 'IMAGE')


def _clear():
    if bpy.context.active_object is not None and bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    for arm in list(bpy.data.armatures):
        bpy.data.armatures.remove(arm)


def _empty(kind, size=0.5):
    ob = bpy.data.objects.new("ctrl_" + kind.lower(), None)
    ob.empty_display_type, ob.empty_display_size = kind, size
    bpy.context.scene.collection.objects.link(ob)
    return ob


def _rig_with(shape):
    _clear()
    arm = joints.new_skeleton(bpy.context)
    j1 = joints.add_joint(arm, Vector((0, 0, 0)), None, length=1.0)
    j2 = joints.add_joint(arm, Vector((2, 0, 0)), j1, length=1.0)
    joints.finish(bpy.context, arm, [j1, j2])
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    shape = shape() if callable(shape) else shape
    arm.pose.bones[j2].custom_shape = shape
    bpy.context.view_layer.update()
    return arm, j2, shape


def test_every_empty_display_type_has_lines_of_its_size():
    _clear()
    for kind in KINDS:
        ob = _empty(kind, 0.5)
        pts = mj.empty_segments(ob)
        assert pts and len(pts) % 2 == 0, kind
        reach = max(max(abs(c) for c in p) for p in pts)
        assert 0.49 < reach < 1.01, (kind, reach)       # the Size (a cone reaches twice it)
    assert mj.empty_segments(None) is None
    me = bpy.data.meshes.new("m")
    assert mj.empty_segments(bpy.data.objects.new("m", me)) is None, "a mesh keeps its own edges"


def test_empty_circle_lies_in_its_x_z_plane_like_blender():
    _clear()
    pts = mj.empty_segments(_empty('CIRCLE', 1.0))
    assert all(abs(p[1]) < 1e-9 for p in pts)
    assert all(abs((p[0] ** 2 + p[2] ** 2) ** 0.5 - 1.0) < 1e-6 for p in pts)


def test_empty_control_draws_and_picks_in_maya_mode():
    arm, name, shape = _rig_with(lambda: _empty('CUBE', 0.5))
    dg = bpy.context.evaluated_depsgraph_get()
    js = mj.skeleton(arm, bpy.context.scene)
    assert js[name].shape is not None and js[name].shape[0] == shape
    drawn = mj.joint_segments(js, name, dg)
    assert len(drawn) == 24, "a cube's 12 edges"
    pts = mj._shape_points(shape, js[name].shape[1], dg)
    assert len(pts) == 24, "picking reads the same lines"
    centre = sum((Vector(p) for p in pts), Vector()) / len(pts)
    head = arm.matrix_world @ arm.pose.bones[name].head
    assert (centre - head).length < 1.0, "drawn at the control, not at the origin"


def test_changing_the_empty_display_type_redraws_the_control():
    arm, name, shape = _rig_with(lambda: _empty('CUBE', 0.5))
    dg = bpy.context.evaluated_depsgraph_get()
    cube, _ = mj._widget_segments(shape, dg)
    shape.empty_display_type = 'PLAIN_AXES'
    axes, _ = mj._widget_segments(shape, dg)
    assert len(cube) == 24 and len(axes) == 6
    shape.empty_display_size = 2.0
    big, _ = mj._widget_segments(shape, dg)
    assert abs(abs(big).max() - 2.0) < 1e-6
