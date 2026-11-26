"""uifix lane A: modeling option windows matched to GUI Maya 2027.3 (parity/ui) drive their commands: New / Save
Scene, Group, Smooth, Bevel, Smart Bevel, Bridge, UV projections (new UV set, Normal-Based's own window), NURBS
primitives (degrees 2 / 5 / 7, Active view), Super Shapes, Mesh Display, Surfaces, and the new windows of
option_windows_uifix_a (Booleans, Reduce, Unsmooth, Mirror, Quadrangulate, Edit Mesh, Reverse, Lights, Cameras,
Curves, Align)."""

import os
import tempfile
from importlib import import_module

import bmesh
import bpy
from mathutils import Matrix, Vector

import kit

ow = import_module(kit.MODULE + ".operators.option_windows")
basic = import_module(kit.MODULE + ".operators.option_windows_basic")
prim_nurbs = import_module(kit.MODULE + ".operators.prim_nurbs")
menu_map = import_module(kit.MODULE + ".ui.menu_map")
menu_option_box = import_module(kit.MODULE + ".ui.menu_option_box")


def _clear():
    if bpy.context.active_object is not None and bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)


def _run(key, **values):
    res = ow.run(ow._BY_KEY[key], bpy.context, values)
    assert not isinstance(res, str) and 'FINISHED' in res, (key, res)
    return bpy.context.active_object


def _cube(name="box"):
    bpy.ops.mesh.primitive_cube_add()
    ob = bpy.context.active_object
    ob.name = name
    return ob


def _select_only(*obs):
    bpy.ops.object.select_all(action='DESELECT')
    for ob in obs:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = obs[-1]


# --- windows and paths ------------------------------------------------------------------------------------------

def test_normal_based_has_its_own_window():
    w = ow.find_path("UV/Normal-Based")
    assert w.key == "uv_normal_based" and w.title == "Normal Based Projection Options"
    assert [f.name for f in w.fields] == ["keep_ratio", "new_uv_set", "uv_set_name"]
    assert w.defaults()["keep_ratio"] is True and w.defaults()["uv_set_name"] == "uvSet"
    assert ow.find_path("UV/Planar").key == "uv_planar"
    assert menu_map.MAP["UV/Normal-Based"][1]["keep_ratio"] == 'ON'     # the plain click = the window's default


def test_new_windows_replace_the_adjust_last_operation_boxes():
    for path in ("Mesh/Booleans/Union", "Mesh/Booleans/Split Edges", "Mesh/Reduce", "Mesh/Mirror", "Mesh/Unsmooth",
                 "Edit Mesh/Add Divisions", "Edit Mesh/Wedge", "Mesh Display/Reverse", "Create/Lights/Spot Light",
                 "Create/Cameras/Camera", "Curves/Insert Knot", "UV/Cylindrical", "UV/Camera-based"):
        assert menu_option_box.option_kind(path) == "window", path


def test_platonic_plain_click_uses_one_subdivision():
    action = menu_map.spec("Create/Polygon Primitives/Platonic Solid")
    assert action[2]["overrides"] == '{"subdivisions": 1}'
    assert ow._BY_KEY["poly_platonic"].defaults()["subdivisions"] == 1
    assert ow.find_path("Create/Polygon Primitives/Platonic Solid").key == "poly_platonic"


def test_bridge_window_has_maya_fields_in_maya_order():
    w = ow._BY_KEY["bridge"]
    assert [f.label for f in w.fields] == ["Bridge type:", "Direction:", "Source:", "Target:", "Twist:", "Taper:",
                                           "Divisions:", "Smoothing angle:"]
    assert w.defaults()["divisions"] == 0


# --- File / Edit -----------------------------------------------------------------------------------------------

def test_new_scene_ranges_are_one_row_and_old_values_still_read():
    w = ow._BY_KEY["new_scene"]
    assert w.defaults()["play"] == (1, 120) and w.defaults()["anim"] == (1, 200)
    assert "29.97 df" in w.fields[3].items and w.fields[3].items[0] == "2 fps"
    scene = bpy.context.scene
    ow.apply_new_scene(scene, {**w.defaults(), "play": (5, 50), "anim": (2, 80)}, False)
    assert (scene.frame_preview_start, scene.frame_preview_end, scene.frame_start, scene.frame_end) == (5, 50, 2, 80)
    ow.apply_new_scene(scene, {**w.defaults(), "anim_end": 300}, False)      # saved by an older kit
    assert scene.frame_end == 300


def test_incremental_save_keeps_numbered_copies():
    folder = tempfile.mkdtemp(prefix="uifix_a_")
    path = os.path.join(folder, "shot.blend")
    with open(path, "w") as f:
        f.write("v1")
    for _ in range(4):
        basic.incremental_backup(path, limit=2)
    kept = sorted(os.listdir(os.path.join(folder, "incrementalSave", "shot.blend")))
    assert kept == ["shot.0003.blend", "shot.0004.blend"], kept


def test_group_preserve_position_off_keeps_local_values():
    _clear()
    parent = bpy.data.objects.new("P", None)
    bpy.context.scene.collection.objects.link(parent)
    parent.location = (5, 0, 0)
    ob = _cube()
    ob.parent = parent
    ob.location = (1, 0, 0)
    bpy.context.view_layer.update()
    _select_only(ob)
    _run("group", group_under="World", preserve=False)
    bpy.context.view_layer.update()
    assert abs(ob.matrix_world.translation.x - 1.0) < 1e-5, ob.matrix_world.translation


# --- Mesh ------------------------------------------------------------------------------------------------------

def test_smooth_linear_and_exponential():
    _clear()
    ob = _cube()
    _run("smooth", add_divisions="Linearly", lin_levels=1)
    assert len(ob.data.polygons) == 24
    _clear()
    ob = _cube()
    _run("smooth", levels=2)
    assert len(ob.data.polygons) == 96


def test_bevel_filter_hard_edges_bevels_only_hard_edges():
    _clear()
    ob = _cube()
    for e in ob.data.edges:
        e.use_edge_sharp = False
    ob.data.polygons.foreach_set("use_smooth", [True] * 6)
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.edges.ensure_lookup_table()
    for e in bm.edges:
        e.smooth = True
    bm.edges[0].smooth = False
    bm.to_mesh(me)
    bm.free()
    _select_only(ob)
    _run("bevel", filter_hard=True)
    assert len(ob.data.polygons) == 7, len(ob.data.polygons)


def test_smart_bevel_window_fields_and_union_of_filters():
    w = ow._BY_KEY["smart_bevel"]
    assert [f.text or f.label for f in w.fields][:4] == ["Width", "Segments", "Depth", "Selected Edges"]
    _clear()
    ob = _cube()
    _select_only(ob)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_mode(type='EDGE')
    bpy.ops.mesh.select_all(action='DESELECT')
    bpy.ops.object.mode_set(mode='OBJECT')
    _run("smart_bevel", selected_edges=False, angle_edges=True, filter_angle=80.0, width=0.1)
    assert len(ob.data.polygons) > 6


def test_uv_projections_into_a_new_uv_set():
    for key, extra in (("uv_planar", {}), ("uv_automatic", {"optimize": "Less distortion"}),
                       ("uv_normal_based", {}), ("uv_cylindrical", {}), ("uv_spherical", {}),
                       ("contour_stretch", {})):
        _clear()
        ob = _cube()
        _select_only(ob)
        _run(key, new_uv_set=True, uv_set_name="mySet", **extra)
        names = [uv.name for uv in ob.data.uv_layers]
        assert "mySet" in names and ob.data.uv_layers.active.name == "mySet", (key, names)


def test_planar_keep_ratio_makes_a_square_projection():
    _clear()
    ob = _cube()
    ob.scale = (2.0, 1.0, 1.0)
    bpy.ops.object.transform_apply(scale=True)
    _select_only(ob)
    _run("uv_planar", project_from="Z axis", keep_ratio=True)
    us = [d.uv.x for d in ob.data.uv_layers.active.data]
    vs = [d.uv.y for d in ob.data.uv_layers.active.data]
    assert abs((max(us) - min(us)) - 2 * (max(vs) - min(vs))) < 1e-4, (max(us) - min(us), max(vs) - min(vs))


def test_booleans_reduce_unsmooth_quadrangulate():
    _clear()
    a = _cube("A")
    b = _cube("B")
    b.location = (1, 1, 1)
    _select_only(a, b)
    _run("boolean_union")
    _clear()
    ob = _cube()
    _select_only(ob)
    _run("smooth", levels=1)
    _run("unsmooth", keep_original=True, levels=1)
    assert len([o for o in bpy.data.objects if o.type == 'MESH']) == 2
    _clear()
    bpy.ops.mesh.primitive_uv_sphere_add()
    ob = bpy.context.active_object
    n = len(ob.data.polygons)
    _run("reduce", keep_original=True, percentage=50.0)
    assert len(bpy.data.objects) == 2 and len(ob.data.polygons) == n      # the original stays
    _clear()
    ob = _cube()
    _select_only(ob)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.quads_convert_to_tris()
    bpy.ops.object.mode_set(mode='OBJECT')
    _run("quadrangulate")
    assert len(ob.data.polygons) == 6


def test_mirror_window_runs_the_mirror():
    _clear()
    ob = _cube()
    ob.location = (2, 0, 0)
    _select_only(ob)
    _run("mirror", cut=False, border="Do not merge borders")
    assert len(ob.data.polygons) == 12


# --- Edit Mesh / Mesh Display -----------------------------------------------------------------------------------

def test_chip_off_duplicate_and_extract():
    _clear()
    ob = _cube()
    _select_only(ob)
    _run("duplicate_faces", separate=True)
    assert len(bpy.data.objects) == 2 and len(ob.data.polygons) == 6
    _clear()
    ob = _cube()
    _select_only(ob)
    bpy.ops.object.mode_set(mode='EDIT')
    bm = bmesh.from_edit_mesh(ob.data)
    for f in bm.faces:
        f.select_set(f.normal.z > 0.5)
    bmesh.update_edit_mesh(ob.data)
    _run("extract_faces", separate=False, offset=0.5)
    bpy.ops.object.mode_set(mode='OBJECT')
    assert len(bpy.data.objects) == 1 and len(ob.data.vertices) == 12
    assert max(v.co.z for v in ob.data.vertices) > 1.4


def test_chamfer_vertex_remove_face():
    _clear()
    ob = _cube()
    _select_only(ob)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_mode(type='VERT')
    bpy.ops.mesh.select_all(action='DESELECT')
    bm = bmesh.from_edit_mesh(ob.data)
    bm.verts.ensure_lookup_table()
    bm.verts[0].select_set(True)
    bmesh.update_edit_mesh(ob.data)
    _run("chamfer_vertices", remove_face=True)
    bpy.ops.object.mode_set(mode='OBJECT')
    assert len(ob.data.polygons) == 6 and len(ob.data.vertices) == 10


def test_edit_mesh_windows_drive_their_operators():
    _clear()
    ob = _cube()
    _select_only(ob)
    _run("add_divisions", levels=2)
    assert len(ob.data.vertices) > 8
    _clear()
    ob = _cube()
    _select_only(ob)
    _run("average_vertices", amount=3)
    _run("reverse_normals", on="All faces in the shell")
    assert ob.data.polygons[0].normal.dot(Vector(ob.data.polygons[0].center)) < 0


def test_average_normals_zero_handling_and_vertex_normal_fields():
    w = ow._BY_KEY["average_normals"]
    assert [f.label for f in w.fields] == ["Grouping threshold:", "Zero length handling:", ""]
    assert [f.label for f in ow._BY_KEY["set_vertex_normal"].fields] == ["X value:", "Y value:", "Z value:"]
    assert ow._BY_KEY["set_to_face"].fields[0].items == ("Unlock vertex face normals", "Match face normal")
    assert ow._BY_KEY["apply_color"].defaults()["operation"] == "Replace color"


# --- Create ----------------------------------------------------------------------------------------------------

def test_light_windows_set_intensity_shadows_and_cone():
    _clear()
    ob = _run("spot_light", intensity=3.0, shadows=True, cone=60.0)
    assert ob.type == 'LIGHT' and ob.data.energy == 3.0 and ob.data.use_shadow
    assert abs(__import__("math").degrees(ob.data.spot_size) - 60.0) < 1e-3
    ob = _run("point_light", shadows=False)
    assert ob.data.type == 'POINT' and not ob.data.use_shadow


def test_camera_window_sets_the_camera_shape():
    _clear()
    _run("camera", focal=50.0, ortho=True, ortho_width=12.0)
    cam = next(o for o in bpy.data.objects if o.type == 'CAMERA')
    assert abs(cam.data.lens - 50.0) < 1e-4 and cam.data.type == 'ORTHO'


def test_nurbs_degrees_2_5_7_and_active_view():
    for d in (2, 5, 7):
        g = prim_nurbs.greville(2, d)
        assert len(g) == 2 + d and g[0] == 0.0 and g[-1] == 2.0
    _clear()
    for degree, order in (("2", 3), ("5", 6), ("7", 8)):
        ob = _run("nurbs_plane", degree=degree)
        sp = ob.data.splines[0]
        assert sp.order_u == order and len(sp.points) == (1 + int(degree)) ** 2, (degree, sp.order_u)
    ob = _run("nurbs_square", degree="5")
    assert ob is not None
    ow.run(ow._BY_KEY["nurbs_sphere"], bpy.context, {"axis": "Active view"})     # headless: the scene's up axis


def test_super_shape_windows_show_one_shape():
    names = [f.name for f in ow._BY_KEY["poly_ultra_shape"].fields]
    assert "ultra15" in names and "ellipse0" not in names and "mergeVertices" not in names
    assert [f.label for f in ow._BY_KEY["poly_super_ellipse"].fields][-1] == "Mirror:"
    _clear()
    _run("poly_ultra_shape", ultraMirror=True)


# --- Curves / Surfaces / Modify --------------------------------------------------------------------------------

def test_revolve_free_axis_and_rebuild_original_degree():
    _clear()
    bpy.ops.curve.primitive_nurbs_circle_add()
    crv = bpy.context.active_object
    crv.location = (3, 0, 0)
    _select_only(crv)
    _run("revolve", axis="Free", axis_vector=(0.0, 1.0, 0.0))
    srf = bpy.context.active_object
    assert srf.type == 'SURFACE'
    _select_only(srf)
    _run("surface_rebuild", degree_u="Original", degree_v="1 Linear")
    assert srf.data.splines[0].order_v == 2 or srf.data.splines[0].order_u == 2


def test_align_objects_window():
    _clear()
    a = _cube("a")
    b = _cube("b")
    b.location = (4, 0, 0)
    _select_only(a, b)
    _run("align_objects", mode="Min", x=True)
    assert abs(a.location.x - b.location.x) < 1e-5


def test_extend_curve_window_uses_the_maya_command():
    _clear()
    shim = import_module(kit.MODULE + ".command_line.cmds_shim")
    crv = bpy.data.objects[shim.curve(d=3, p=[(0, 0, 0), (1, 0, 0), (2, 1, 0), (3, 1, 0)])]
    bpy.context.view_layer.update()
    n = crv.dimensions.x
    _select_only(crv)
    _run("extend_curve", distance=2.0, at="Both")
    bpy.context.view_layer.update()
    assert crv.dimensions.x > n + 1.0, (n, crv.dimensions.x)      # longer at both ends
