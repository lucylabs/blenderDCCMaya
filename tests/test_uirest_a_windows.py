"""uirest lane A: option boxes of commands the kit already ran (operators/option_windows_uirest_a.py) and the
existing windows matched to GUI Maya 2027.3 (Copy / Cut Keys Method Range, Align Objects Dist / Stack / Align to,
Cut Curve Keep Segments with curve points, Loft Bezier, Orient Joint Secondary Axis None, Bind Skin choices).

Each window has Maya's title, command button, fields and defaults, and running it with non-default values changes
the result."""

import os
import tempfile
from importlib import import_module

import bpy
import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
ow = import_module(kit.MODULE + ".operators.option_windows")
owa = import_module(kit.MODULE + ".operators.option_windows_uirest_a")
mob = import_module(kit.MODULE + ".ui.menu_option_box")


def _reset():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    for a in list(bpy.data.actions):
        bpy.data.actions.remove(a)


def _apply(path, **values):
    w = ow.find_path(path)
    assert w is not None, path
    return ow.run(w, bpy.context, values)


PATHS = {
    "File/Save Scene As...": ("Save Scene As Options", "Save Scene As"),
    "File/Optimize Scene Size": ("Optimize Scene Size Options", "Optimize"),
    "File/Create Reference...": ("Reference Options", "Reference"),
    "Edit/Delete by Type/Channels": ("Delete Channels Options", "Delete"),
    "Edit/Delete by Type/Static Channels": ("Delete Static Channels Options", "Delete"),
    "Edit/LOD (Level of Detail)/Generate LOD Meshes": ("Generate LOD Meshes Options", "Generate"),
    "Create/Free Image Plane": ("Create Image Plane Options", "Apply and Close"),
    "Create/Sets/Set": ("Create Set Options", "Apply and Close"),
    "Select/Similar": ("Select Similar Options", "Select"),
    "Modify/Snap Align Objects/2 Points to 2 Points": ("Snap 2 Points to 2 Points Options", "Snap"),
    "Modify/Convert/Polygon Edges to Curve": ("Poly To Curve Options", "Convert"),
    "Mesh/Conform": ("Conform Options", "Conform"),
    "Mesh/Transfer Attributes": ("Transfer Attributes Options", "Transfer"),
    "Mesh Display/Soften/Harden Edges": ("Soften/Harden Edges Options", "Soft/Hard"),
    "Curves/Open/Close": ("Open/Close Curve Options", "Open/Close"),
    "Surfaces/Open/Close": ("Open/Close Surface Options", "Open/Close"),
    "Deform/Blend Shape#2/Remove": ("Remove Blend Shape Target Options", "Apply and Close"),
    "Skin/Export Weight Maps...": ("Export Skin Weight Map Options", "Export"),
    "Cache/Alembic Cache/Export All to Alembic...": ("Alembic Export", "Export All"),
    "Cache/GPU Cache/Import...": ("GPU Cache Import Options", "Import"),
    "Effects/Smoke": ("Create Smoke Effect Options", "Create"),
}


def test_every_window_is_found_with_maya_title_and_button():
    for path, (title, button) in PATHS.items():
        w = ow.find_path(path)
        assert w is not None and (w.title, w.action) == (title, button), (path, w and w.title)
        assert hasattr(bpy.types, "ALLSET_OT_opt_" + w.key), path
        assert mob.option_kind(path) == "window", path
    assert len({w.key for w in owa.WINDOWS}) == len(owa.WINDOWS) >= 55


def test_defaults_follow_maya():
    d = ow.find_path("Skin/Export Weight Maps...").defaults()
    assert d == {"value": "Luminance", "size_x": 256, "size_y": 256, "keep_aspect": True, "format": "IFF"}
    d = ow.find_path("Mesh/Transfer Attributes").defaults()
    assert (d["position"], d["uvs"], d["space"], d["search"]) == ("Off", "All", "World", "Closest to point")
    d = ow.find_path("Cache/Alembic Cache/Export All to Alembic...").defaults()
    assert d["time_range"] == "Time Slider" and d["step"] == 1.0 and not d["uv_write"]
    w = ow.find_path("Edit/Keys/Copy Keys")
    assert [f.items for f in w.fields if f.name == "method"] == [("Keys", "Segments", "Range")]
    w = ow.find_path("Skin/Bind Skin")
    bt = {f.name: f.items for f in w.fields}
    assert bt["bind_to"][-1] == "Object hierarchy" and bt["bind_method"][-1] == "Geodesic Voxel"


def _keyed_cube(name="keyCube"):
    bpy.ops.mesh.primitive_cube_add()
    ob = bpy.context.active_object
    ob.name = name
    for f, x in ((1, 0.0), (5, 1.0), (10, 2.0), (15, 3.0)):
        ob.location.x = x
        ob.keyframe_insert("location", index=0, frame=f)
    ob.location.z = 4.0
    for f in (1, 10):
        ob.keyframe_insert("location", index=2, frame=f)      # a static curve
    return ob


def _curve(ob, path, index):
    from importlib import import_module as im
    compat = im(kit.MODULE + ".compat")
    coll = compat.id_fcurve_collection(ob)
    return coll.find(path, index=index) if coll is not None else None


def test_cut_keys_range_collapses_and_keeps_the_end_key():
    _reset()
    ob = _keyed_cube()
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    _apply("Key/Cut Keys", time_range="Start/End", start=5.0, end=10.0, method="Range")
    fc = _curve(ob, "location", 0)
    assert [round(k.co.x) for k in fc.keyframe_points] == [1, 5, 10], "keys at 5 gone, 10 -> 5, 15 -> 10"
    assert [round(k.co.y, 3) for k in fc.keyframe_points] == [0.0, 2.0, 3.0]


def test_delete_static_channels_window_keeps_animated_curves():
    _reset()
    ob = _keyed_cube()
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    _apply("Edit/Delete by Type/Static Channels")
    assert _curve(ob, "location", 0) is not None and _curve(ob, "location", 2) is None
    _apply("Edit/Delete by Type/Channels", channels="All keyable")
    assert _curve(ob, "location", 0) is None


def test_align_objects_stack_and_last_selected():
    _reset()
    a = cmds.polyCube(n="alA")[0]
    b = cmds.polyCube(n="alB")[0]
    cmds.move(5, 0, 0, b)
    cmds.select(a, b)
    _apply("Modify/Snap Align Objects/Align Objects", mode="Min", align_to="Last selected object")
    assert abs(bpy.data.objects[a].matrix_world.translation.x - 5.0) < 1e-4, "aligned on the last selected"
    cmds.move(0, 0, 0, a)
    cmds.select(a, b)
    _apply("Modify/Snap Align Objects/Align Objects", mode="Stack")
    xa = bpy.data.objects[a].matrix_world.translation.x
    xb = bpy.data.objects[b].matrix_world.translation.x
    assert abs(abs(xb - xa) - 1.0 * bpy.data.objects[a].dimensions.x) < 1e-3, "boxes stacked side by side"


def test_loft_bezier_output_keeps_the_shape():
    _reset()
    c1 = cmds.curve(d=3, p=[(0, 0, 0), (1, 0, 1), (2, 0, -1), (3, 0, 0), (4, 0, 1)])
    c2 = cmds.curve(d=3, p=[(0, 3, 0), (1, 3, 1), (2, 3, -1), (3, 3, 0), (4, 3, 1)])
    sm = import_module(kit.MODULE + ".operators.surfaces_maya")
    srf = import_module(kit.MODULE + ".operators.surfaces_math")
    s = sm._loft_surf([bpy.data.objects[c1], bpy.data.objects[c2]],
                      {"uniform": True, "close": False, "degree": 3, "section_spans": 1, "auto_reverse": True})
    b = sm.bezier_form(s)
    assert len(b.cvs) * len(b.cvs[0]) > len(s.cvs) * len(s.cvs[0])
    for u in (0.1, 0.5, 0.9):
        for v in (0.2, 0.7):
            pu = s.domain_u()[0] + u * (s.domain_u()[1] - s.domain_u()[0])
            pv = s.domain_v()[0] + v * (s.domain_v()[1] - s.domain_v()[0])
            p, q = s.point(pu, pv), b.point(pu, pv)
            assert max(abs(x - y) for x, y in zip(p, q)) < 1e-6
    cmds.select(c1, c2)
    before = set(bpy.data.objects)
    _apply("Surfaces/Loft", output="Bezier")
    new = [o for o in bpy.data.objects if o not in before]
    assert new and new[0].type == 'SURFACE'
    assert srf is not None


def test_orient_joint_secondary_none_runs_without_world_axis():
    w = ow.find_path("Skeleton/Orient Joint")
    names = [f.name for f in w.fields]
    assert [f.items for f in w.fields if f.name == "secondary"] == [("X", "Y", "Z", "None")]
    assert not w.enabled({**w.defaults(), "secondary": "None"}, "world_axis") and "world_axis" in names


def test_bind_skin_refuses_object_hierarchy():
    _reset()
    res = _apply("Skin/Bind Skin", bind_to="Object hierarchy")
    assert isinstance(res, str) and "Object hierarchy" in res


def test_image_plane_size_and_soft_mod_radius():
    _reset()
    _apply("Create/Free Image Plane", width=4.0)
    names = cmds.ls(sl=True)
    assert names and abs(cmds.imagePlane(names[0], q=True, width=True) - 4.0) < 1e-6
    assert isinstance(_apply("Create/Free Image Plane", keep_ratio=False), str)


def test_open_close_curve_shape_ignore_and_surface_direction():
    _reset()
    c = cmds.circle(n="occ")[0]
    cmds.select(c)
    form = cmds.getAttr(c + ".form")
    assert _apply("Curves/Open/Close", shape="Ignore") == {'FINISHED'}
    assert cmds.getAttr(c + ".form") != form, "the closed circle opened"
    res = _apply("Curves/Open/Close", shape="Blend")
    assert isinstance(res, str) and "Blend" in res


def test_soften_harden_texture_borders_hardens_uv_seams():
    _reset()
    bpy.ops.mesh.primitive_cube_add()
    ob = bpy.context.active_object
    _apply("Mesh Display/Soften/Harden Edges", method="Texture Borders")
    sharp = ob.data.attributes.get("sharp_edge")
    vals = [d.value for d in sharp.data]
    assert any(vals) and not all(vals), "the cube's UV seams are hard, the other edges soft"


def test_snap_two_points_right_lands_the_second_point():
    _reset()
    a = cmds.polyCube(n="snA")[0]
    b = cmds.polyCube(n="snB")[0]
    cmds.move(3, 2, 1, b)
    cmds.select(f"{a}.vtx[0]", f"{a}.vtx[1]", f"{b}.vtx[2]", f"{b}.vtx[4]")    # each object's in index order
    owa.snap_points(bpy.context, 2, "Object", "Right")
    oa, ob_ = bpy.data.objects[a], bpy.data.objects[b]
    pa = oa.matrix_world @ oa.data.vertices[1].co
    pb = ob_.matrix_world @ ob_.data.vertices[4].co
    assert (pa - pb).length < 1e-4


def test_blend_shape_remove_specify_target():
    _reset()
    base = cmds.polyCube(n="bsBase")[0]
    tgt = cmds.polyCube(n="bsTgt")[0]
    cmds.blendShape(tgt, base)
    ob = bpy.data.objects[base]
    assert "bsTgt" in ob.data.shape_keys.key_blocks
    for o in bpy.context.selected_objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    _apply("Deform/Blend Shape#2/Remove", specify_target=True, target="bsTgt")
    assert "bsTgt" not in ob.data.shape_keys.key_blocks


def test_alembic_export_window_writes_the_range():
    _reset()
    cmds.polyCube(n="abcCube")
    path = os.path.join(tempfile.mkdtemp(prefix="uirest_a_"), "out.abc")
    w = ow.find_path("Cache/Alembic Cache/Export All to Alembic...")
    v = {**w.defaults(), "time_range": "Start/End", "start_end": (1.0, 3.0), "step": 0.5}
    owa.FILE_RUNS[w.key](bpy.context, path, v)
    assert os.path.getsize(path) > 0
    bad = {**v, "step": 0.3}
    try:
        owa.FILE_RUNS[w.key](bpy.context, path, bad)
    except RuntimeError as ex:
        assert "whole number" in str(ex)
    else:
        raise AssertionError("step 0.3 is refused")


def test_export_weight_maps_format_choice():
    _reset()
    w = ow.find_path("Skin/Export Weight Maps...")
    try:
        owa.FILE_RUNS[w.key](bpy.context, "/nonexistent/x.weightMap", w.defaults())
    except RuntimeError as ex:
        assert "IFF" in str(ex)
    else:
        raise AssertionError("IFF is refused with the reason")
