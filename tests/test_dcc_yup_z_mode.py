"""DCC Workflows fork: with Up Axis 'Z' (the test default, tests/kit.py UP_AXIS) the kit reads Blender axes exactly
as upstream: Translate Y = location[1], no sign, Blender rotate orders, Blender's own curve colours."""

import types
from importlib import import_module

import bpy

import kit

ad = import_module(kit.MODULE + ".axis_display")
cv = import_module(kit.MODULE + ".ui.cb_values")
ck = import_module(kit.MODULE + ".ui.cb_keys")
gc = import_module(kit.MODULE + ".ui.graph_channels")
create = import_module(kit.MODULE + ".operators.create")
sym = import_module(kit.MODULE + ".operators.symmetry")

TOL = 1e-6


def test_tests_default_to_z():
    """kit.enable applies Up Axis 'Z' without writing the preference (it stays unset, as upstream has none)."""
    assert not ad.on()
    assert not bpy.context.preferences.addons[kit.MODULE].preferences.is_property_set("display_up_axis")


def test_channels_read_blender_axes():
    ob = bpy.data.objects.new("zLoc", None)
    bpy.context.scene.collection.objects.link(ob)
    ob.location, ob.scale = (1, 2, 3), (4, 5, 6)
    assert [round(cv.get_value(ob, k), 6) for k in ("tx", "ty", "tz")] == [1, 2, 3]
    assert [round(cv.get_value(ob, k), 6) for k in ("sx", "sy", "sz")] == [4, 5, 6]
    cv.set_value(ob, "tz", 7)
    assert abs(ob.location[2] - 7) < TOL and abs(ob.location[1] - 2) < TOL
    for i, k in enumerate(("tx", "ty", "tz")):
        assert ck.channel_path(k, ob)[:2] == ("location", i) and ck.channel_sign(k, ob) == 1


def test_graph_labels_and_colours_upstream():
    f = types.SimpleNamespace(data_path="location", array_index=1)
    assert gc.attr_label(f) == "Translate Y"
    assert gc.shown_index("location", 1) == 1
    ob = bpy.data.objects.new("zKey", None)
    bpy.context.scene.collection.objects.link(ob)
    ob.keyframe_insert("location")
    fc = next(c for c in kit.fcurves(ob) if c.data_path == "location" and c.array_index == 1)
    gc.reset_curve_color(fc)
    assert fc.color_mode == 'AUTO_RGB' and not gc.is_auto_custom(fc)


def test_new_objects_keep_blender_rotation_mode():
    ob = create.create(bpy.context, 'CUBE')
    assert ob.rotation_mode == 'XYZ', ob.rotation_mode


def test_symmetry_axes_identity():
    assert [sym.blender_index(a) for a in "XYZ"] == [0, 1, 2]
