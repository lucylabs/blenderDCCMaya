"""uirest lane d: Visualize > Create Turntable ❒ (operators/option_windows_uirest_d.py, operators/turntable.py).

GUI Maya 2027.3 (parity/ui): the option box is "Animation Turntable Options" with Number of Frames 24 and Direction
Clockwise (default) / Counterclockwise; Clockwise keys the group's Rotate Y 0 -> +360 over the frames,
Counterclockwise 0 -> -360."""

import math
from importlib import import_module

import bpy

import kit

ow = import_module(kit.MODULE + ".operators.option_windows")
mob = import_module(kit.MODULE + ".ui.menu_option_box")
startup_cameras = import_module(kit.MODULE + ".operators.startup_cameras")

PATH = "Visualize/Create Turntable..."


def _scene():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    startup_cameras.ensure(bpy.context.scene)
    bpy.ops.mesh.primitive_cube_add(size=2.0, location=(1.0, 0.0, 0.0))
    area = next(a for a in bpy.context.screen.areas if a.type == 'VIEW_3D')
    region = next(r for r in area.regions if r.type == 'WINDOW')
    area.spaces.active.region_3d.view_perspective = 'PERSP'
    return area, region


def _keys():
    grp = next(o for o in bpy.data.objects if o.type == 'EMPTY' and o.name.startswith("group"))
    fc = next(fc for fc in kit.fcurves(grp) if fc.data_path == "rotation_euler")
    return [(round(k.co.x, 4), round(math.degrees(k.co.y), 4)) for k in fc.keyframe_points]


def test_window_is_mayas():
    w = ow.find_path(PATH)
    assert w is not None and mob.option_kind(PATH) == "window"
    assert (w.title, w.action) == ("Animation Turntable Options", "Turntable")
    assert [f.label for f in w.fields] == ["Number of Frames", "Direction"]
    assert w.defaults() == {"frames": 24, "direction": "Clockwise"}
    assert w.fields[1].items == ["Clockwise", "Counterclockwise"]


def test_default_clockwise_turns_plus_360():
    area, region = _scene()
    w = ow.find_path(PATH)
    with bpy.context.temp_override(area=area, region=region):
        assert ow.run(w, bpy.context, {}) == {'FINISHED'}
    assert _keys() == [(1.0, 0.0), (24.0, 360.0)]


def test_counterclockwise_and_frames_drive_the_keys():
    area, region = _scene()
    w = ow.find_path(PATH)
    with bpy.context.temp_override(area=area, region=region):
        assert ow.run(w, bpy.context, {"frames": 100, "direction": "Counterclockwise"}) == {'FINISHED'}
    assert _keys() == [(1.0, 0.0), (100.0, -360.0)]
