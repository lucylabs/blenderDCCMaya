"""uifix lane B: rigging / animation option windows matched to GUI Maya 2027.3 (parity/ui), each field driving the
command: Set Key / Set Breakdown windows, the Y-up reading of aim / motion path axes, pins, skin weights (Label / UV
space / One to one / Unbind All / smoothing options), Scale Keys pairs and the new Skin / Skeleton / Constrain
windows."""

from importlib import import_module

import bpy
from mathutils import Vector

import kit

UP_AXIS = 'Y'          # the Maya mode default: windows show Maya's axes

ow = import_module(kit.MODULE + ".operators.option_windows")
sa = import_module(kit.MODULE + ".operators.scene_axes")
scm = import_module(kit.MODULE + ".operators.skin_copy_mirror")
sb = import_module(kit.MODULE + ".operators.skin_basics")
labels = import_module(kit.MODULE + ".operators.joint_labels")
preferences = import_module(kit.MODULE + ".preferences")


def _clear():
    if bpy.context.active_object is not None and bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    preferences.get().option_settings = ""


def _empty(name, loc=(0.0, 0.0, 0.0)):
    ob = bpy.data.objects.new(name, None)
    ob.location = loc
    bpy.context.scene.collection.objects.link(ob)
    return ob


def _select(*obs):
    for o in bpy.context.scene.objects:
        o.select_set(False)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[-1]


def _run(key, **values):
    res = ow.run(ow._BY_KEY[key], bpy.context, values)
    assert not isinstance(res, str), (key, res)
    return res


# --- titles / buttons / fields ------------------------------------------------------------------------------

def test_set_breakdown_has_its_own_window():
    w = ow.find_path("Key/Set Breakdown Key")
    assert (w.key, w.title, w.action) == ("set_breakdown", "Set Breakdown Options", "Set Breakdown")
    assert [f.label for f in w.fields] == ["Set breakdowns on:", "Hierarchy:", "Channels:"]
    k = ow.find_path("Key/Set Key")
    assert (k.key, k.title, k.action) == ("set_key", "Set Key Options", "Set Key")
    assert k.defaults()["keys_on"] == "All manipulator handles and keyable attributes"
    # Maya greys Hierarchy / Channels unless every keyable attribute is keyed
    assert not k.enabled(k.defaults(), "hierarchy")
    assert k.enabled(dict(k.defaults(), keys_on="All keyable attributes"), "channels")


def test_breakdown_window_sets_breakdown_keys_below():
    _clear()
    ob = _empty("a")
    child = _empty("b")
    child.parent = ob
    _select(ob)
    _run("set_breakdown", hierarchy="Below")
    for o in (ob, child):
        keys = [kp for c in kit.fcurves(o) for kp in c.keyframe_points]
        assert keys and all(kp.type == 'BREAKDOWN' for kp in keys), o.name


def test_set_key_manipulator_handles_key_the_tool_channels():
    w = import_module(kit.MODULE + ".operators.option_windows_uifix_b")
    assert w._TOOL_CHANNELS["builtin.move"] == ("tx", "ty", "tz")
    assert w._TOOL_CHANNELS["builtin.rotate"] == ("rx", "ry", "rz")


def test_yup_display_shows_maya_up_vectors():
    if not sa.yup():
        raise kit.Skip("Y-up display off")
    for key in ("aim_constraint", "normal_constraint", "tangent_constraint"):
        d = ow._BY_KEY[key].defaults()
        assert d["up_vector"] == (0.0, 1.0, 0.0) and d["aim_vector"] == (1.0, 0.0, 0.0), (key, d)
        # the command gets Blender's local axes: Maya Y = the object's Z
        assert tuple(ow._BY_KEY[key].to_scene(d)["up_vector"]) == (0.0, 0.0, 1.0)
    m = ow._BY_KEY["motion_path_attach"].defaults()
    assert (m["front_axis"], m["up_axis"], m["inverse_up"]) == ("X", "Y", False)
    run = ow._BY_KEY["motion_path_attach"].to_scene(dict(m, up_axis="Z"))
    assert (run["up_axis"], run["inverse_up"]) == ("Y", True)       # Maya Z = Blender -Y


def test_default_aim_is_upright_with_the_maya_numbers():
    _clear()
    tgt, drv = _empty("locator1", (5.0, 0.0, 0.0)), _empty("locator2")
    _select(tgt, drv)
    _run("aim_constraint")
    bpy.context.view_layer.update()
    m = drv.matrix_world.to_3x3()
    assert (Vector(m.col[0]) - Vector((1, 0, 0))).length < 1e-5 and (Vector(m.col[2]) - Vector((0, 0, 1))).length < 1e-5


def test_normal_constraint_window_lists_every_world_up_type():
    w = ow._BY_KEY["normal_constraint"]
    assert [f.name for f in w.fields][:2] == ["weight", "aim_vector"]
    f = next(f for f in w.fields if f.name == "world_up_type")
    assert f.items == ("Scene up", "Object up", "Object rotation up", "Vector", "None")
    assert not w.enabled(w.defaults(), "world_up_object")


def test_pin_windows_have_maya_choices():
    px = ow._BY_KEY["proximity_pin"]
    assert [f.name for f in px.fields] == ["input", "output", "mode", "normal_axis", "tangent_axis",
                                           "maintain_offset"]
    assert next(f for f in px.fields if f.name == "output").items[-1] == "Matrix"
    assert next(f for f in px.fields if f.name == "tangent_axis").items[-1] == "None"
    assert not px.enabled(px.defaults(), "tangent_axis")      # Edge mode: Maya greys it
    _clear()
    res = ow.run(ow._BY_KEY["uv_pin"], bpy.context, {"output": "Matrix"})
    assert isinstance(res, str) and "Matrix" in res


def test_scale_keys_rows_are_pairs():
    w = ow._BY_KEY["scale_keys"]
    d = w.defaults()
    assert d["time_scale_pivot"] == (1.0, 0.0) and d["new_start_end"] == (1.0, 10.0)
    _clear()
    ob = _empty("k")
    _select(ob)
    for f in (1, 10):
        ob.location.x = f
        ob.keyframe_insert("location", index=0, frame=f)
    _run("scale_keys", time_scale_pivot=(2.0, 0.0))
    fc = next(c for c in kit.fcurves(ob) if c.data_path == "location")
    assert sorted(round(kp.co.x) for kp in fc.keyframe_points) == [2, 20]


def test_unbind_window_has_unbind_all():
    w = ow._BY_KEY["unbind_skin"]
    assert [f.name for f in w.fields] == ["history", "remove_colors", "unbind_all"]
    assert w.defaults()["unbind_all"] is True


def test_copy_and_mirror_weight_choices():
    copy = ow._BY_KEY["copy_skin_weights"]
    assert next(f for f in copy.fields if f.name == "surface").items[-1] == "UV space"
    assert "Label" in next(f for f in copy.fields if f.name == "influence1").items
    mirror = ow._BY_KEY["mirror_skin_weights"]
    assert next(f for f in mirror.fields if f.name == "influence1").items == ("Closest joint", "One to one", "Label")


def _skeleton(name, labelled=True):
    arm = bpy.data.armatures.new(name)
    ob = bpy.data.objects.new(name, arm)
    bpy.context.scene.collection.objects.link(ob)
    _select(ob)
    bpy.ops.object.mode_set(mode='EDIT')
    for bname, head in (("hip", (0, 0, 0)), ("knee", (1, 0, 0))):
        b = arm.edit_bones.new(bname)
        b.head, b.tail = head, (head[0], 0, 0.5)
    bpy.ops.object.mode_set(mode='OBJECT')
    return ob


def test_label_association_pairs_joints_by_label():
    _clear()
    src, dst = _skeleton("src"), _skeleton("dst")
    sb_ = src.data.bones["knee"]
    db = dst.data.bones["hip"]
    labels.set_label(sb_, side=labels.LEFT, type=labels.T_KNEE)
    labels.set_label(db, side=labels.LEFT, type=labels.T_KNEE)
    assert scm.associate(src, dst, "knee", ("LABEL",)) == "hip"
    # no label on the source joint: the next association
    assert scm.associate(src, dst, "hip", ("LABEL", "NAME")) == "hip"


def test_uv_space_copies_weights_at_the_same_uv():
    _clear()
    bpy.ops.mesh.primitive_plane_add()
    a = bpy.context.active_object
    bpy.ops.mesh.primitive_plane_add(location=(5, 0, 0))
    b = bpy.context.active_object
    g = a.vertex_groups.new(name="j")
    g.add([v.index for v in a.data.vertices], 0.25, 'REPLACE')
    assert scm.uv_space_weights(a, b, ["j"])
    vg = b.vertex_groups["j"]
    assert all(abs(vg.weight(v.index) - 0.25) < 1e-6 for v in b.data.vertices)


def test_mirror_one_to_one_keeps_each_joint():
    _clear()
    arm = _skeleton("m")
    assert scm.mirror_group_names(arm, 0, modes=("ONE_TO_ONE",)) == {"hip": "hip", "knee": "knee"}


def test_smooth_options_drive_the_smoothing():
    _clear()
    arm = _skeleton("sk")
    arm.data.bones["hip"].name, arm.data.bones["knee"].name = "a", "b"
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=4, y_subdivisions=1)
    me = bpy.context.active_object
    me.modifiers.new("Armature", 'ARMATURE').object = arm
    a, b = me.vertex_groups.new(name="a"), me.vertex_groups.new(name="b")
    n = len(me.data.vertices)
    for v in me.data.vertices:
        (a if v.co.x < 0 else b).add([v.index], 1.0, 'REPLACE')
    w0 = sb.weights(me, [a, b]).copy()
    assert sb.smooth_weights(me, None, 0.3, iterations=1, existing_only=True)
    w1 = sb.weights(me, [a, b])
    assert ((w0 > 0) | (w1 == 0)).all(), "Only adjust existing vertex influences: nothing bleeds"
    sb.smooth_weights(me, None, 0.3, iterations=3)
    w3 = sb.weights(me, [a, b])
    assert (w3 > 0).sum() > (w1 > 0).sum() and n


def test_new_rig_windows_match_maya_titles():
    want = {"Skin/Smooth Skin Weights": ("Smooth Skin Weights Options", "Smooth"),
            "Skin/Prune Small Weights": ("Prune Small Weights Options", "Prune"),
            "Skeleton/Connect Joint": ("Connect Joint Options", "Connect"),
            "Skeleton/Mirror Joints": ("Mirror Joint Options", "Mirror"),
            "Skeleton/Orient Joint": ("Orient Joint Options", "Orient"),
            "Constrain/Geometry": ("Geometry Constraint Options", "Add"),
            "Skin/Go to Bind Pose": ("Go To Bind Pose Options", "Go To Bind Pose"),
            "Skin/Normalize Weights/Normalize Weights": ("Normalize Weights Options", "Normalize")}
    for path, (title, button) in want.items():
        w = ow.find_path(path)
        assert w is not None and (w.title, w.action) == (title, button), path
    if sa.yup():
        assert ow._BY_KEY["mirror_joints"].defaults()["plane"] == "XY"          # Maya's default plane
        o = ow._BY_KEY["orient_joint"].defaults()
        assert (o["world_axis"], o["world_sign"]) == ("Y", "+")
        assert ow._BY_KEY["orient_joint"].to_scene(o)["world_axis"] == "Z"
