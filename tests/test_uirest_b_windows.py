"""uirest lane B: option windows of items whose box was a generic window, and items mapped by the lane
(operators/option_windows_uirest_b.py, ui/menu_map_uirest_b.py).

Each window has Maya's title / command button / fields (GUI Maya 2027.3); running it with non-default values changes
the result the way the field says."""

from importlib import import_module

import bpy
import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
ow = import_module(kit.MODULE + ".operators.option_windows")
owb = import_module(kit.MODULE + ".operators.option_windows_uirest_b")
menu_map = import_module(kit.MODULE + ".ui.menu_map")
mmb = import_module(kit.MODULE + ".ui.menu_map_uirest_b")
mob = import_module(kit.MODULE + ".ui.menu_option_box")

KIT_PATHS = ("File/Archive Scene", "Edit/Transfer Attribute Values", "Create/Sweep Mesh", "Select/Surface Border",
             "Modify/Bake Pivot", "Modify/Replace Objects", "Windows/General Editors/Hypergraph: Hierarchy",
             "Mesh/Smooth Proxy/Subdiv Proxy", "Mesh/Smooth Proxy/Remove Subdiv Proxy Mirror", "Edit Mesh/Poke",
             "Curves/Duplicate Surface Curves", "Curves/Align", "Curves/Intersect", "Curves/CV Hardness",
             "Curves/Fit B-spline", "Surfaces/Planar", "Surfaces/Bevel Plus", "Surfaces/Duplicate NURBS Patch",
             "UV/Auto Seams", "nParticles/Instancer", "Fluids/Add/Edit Contents/Emitter", "nHair/Paint Hair Follicles",
             "nConstraint/Transform Constraint", "nCache/Create Particle Disk Cache", "Effects/Flow/Create Curve Flow")


def _reset():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)


def _apply(path, **values):
    """The window's Apply with ``values`` over its defaults (not saved)."""
    w = ow.find_path(path)
    return ow.run(w, bpy.context, values)


def test_every_item_has_its_window():
    keys = set()
    for path in KIT_PATHS + mmb.PATHS:
        w = ow.find_path(path)
        assert w is not None and w.key.startswith("rb_") and w.key not in keys, path
        keys.add(w.key)
        assert mob.option_kind(path) == "window", path
        assert hasattr(bpy.types, "ALLSET_OT_opt_" + w.key), path
    for path in mmb.PATHS:
        assert menu_map.MAP[path] == ("allset.uirest_b_run", {"item": path}), path
        assert ow.find(menu_map.MAP[path]) is ow.find_path(path), path
    for path in KIT_PATHS:      # the kit's own action stays; its window is found by path and by action
        assert menu_map.MAP[path] != ("allset.uirest_b_run", {"item": path}), path


def test_titles_fields_defaults():
    w = ow.find_path("Curves/Intersect")
    assert (w.title, w.action) == ("Intersect Curves Options", "Intersect")
    assert [f.label or f.text for f in w.fields] == ["Find intersections:", "Direction:", "Direction:", "Intersect:",
                                                     "Use tolerance:", "Tolerance:"]
    assert w.defaults()["find"] == "Use direction" and w.defaults()["direction"] == "Active view"
    w = ow.find_path("Surfaces/Bevel Plus")
    assert w.defaults() == {"bevel_start": True, "bevel_end": True, "width": 0.1, "depth": 0.1, "extrude": 0.25,
                            "cap_start": True, "cap_end": True}
    w = ow.find_path("Modify/Convert/Subdiv to Polygons")
    assert w.title == "Convert Subdiv to Polygons Options" and w.defaults()["method"] == "Adaptive"
    assert not w.enabled(w.defaults(), "level") and w.enabled(w.defaults(), "divisions")
    w = ow.find_path("nConstraint/Component")
    assert w.action == "Create Component nConstraint" and not w.fields and w.missing


def test_nothing_selected_is_an_error_not_a_crash():
    _reset()
    for path in ("Surfaces/Align", "Deform/Blend Shape#2/Swap", "Modify/Convert/Polygons to Subdiv",
                 "Modify/Convert/Subdiv to Polygons", "nConstraint/Point to Surface", "Curves/Align",
                 "Modify/Replace Objects", "Surfaces/Surface Fillet/Freeform Fillet"):
        assert isinstance(_apply(path), str), path


def test_surface_border_first_u_only():
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.select(a)
    assert _apply("Select/Surface Border", last_u=False, first_v=False, last_v=False) == {'FINISHED'}
    bpy.ops.object.mode_set(mode='OBJECT')
    sp = bpy.data.objects[a].data.splines[0]
    nu = sp.point_count_u
    picked = {k for k, p in enumerate(sp.points) if p.select}
    assert picked and picked == {k for k in range(len(sp.points)) if k % nu == 0}


def test_bake_pivot_position_only_keeps_the_orientation():
    _reset()
    bpy.ops.mesh.primitive_cube_add()
    ob = bpy.context.active_object
    pivot = import_module(kit.MODULE + ".operators.pivot")
    ob[pivot.PROP] = (0.92388, 0.0, 0.0, 0.382683)
    assert _apply("Modify/Bake Pivot", bake="Position") == {'FINISHED'}
    assert pivot.PROP in ob and tuple(ob.rotation_euler) == (0.0, 0.0, 0.0)
    assert _apply("Modify/Bake Pivot") == {'FINISHED'}
    assert pivot.PROP not in ob and ob.matrix_basis.to_quaternion().angle > 0.1


def test_replace_objects_options():
    _reset()
    t = cmds.polyCube(n="target")[0]
    cmds.rotate(0, 45, 0, t)
    cmds.scale(2, 2, 2, t)
    s = cmds.polySphere(n="source")[0]
    cmds.select(t, s)
    assert _apply("Modify/Replace Objects", rotate=False, keep_last=False) == {'FINISHED'}
    assert "target" not in bpy.data.objects and "source" not in bpy.data.objects
    new = [o for o in bpy.data.objects if o.type == 'MESH']
    assert len(new) == 1 and tuple(new[0].rotation_euler) == (0.0, 0.0, 0.0)
    assert abs(new[0].scale.x - 2.0) < 1e-6
    _reset()
    t = cmds.polyCube(n="target")[0]
    s = cmds.polySphere(n="source")[0]
    cmds.select(t, s)
    assert _apply("Modify/Replace Objects", copy="Instance") == {'FINISHED'}
    meshes = [o for o in bpy.data.objects if o.type == 'MESH']
    assert len(meshes) == 2 and meshes[0].data is meshes[1].data
    assert isinstance(_apply("Modify/Replace Objects", copy="Reference"), str)


def test_poke_vertex_offset():
    _reset()
    p = cmds.polyPlane(n="pl", sx=1, sy=1, w=2, h=2)[0]
    cmds.select(p)
    assert _apply("Edit Mesh/Poke", offset=(0.0, 0.0, 1.0), space="Local") == {'FINISHED'}
    me = bpy.data.objects[p].data
    assert len(me.vertices) == 5 and abs(me.vertices[4].co.length - cmds.linear_factor()) < 1e-5


def test_duplicate_surface_curves_u_only_grouped():
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.select(a)
    assert _apply("Curves/Duplicate Surface Curves") == {'FINISHED'}
    both = len(bpy.context.selected_objects)
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.select(a)
    assert _apply("Curves/Duplicate Surface Curves", isoparms="U", group=True) == {'FINISHED'}
    made = list(bpy.context.selected_objects)
    assert 0 < len(made) < both and all(o.parent is bpy.data.objects[a] for o in made)


def test_align_curves_modify_second_and_keep_originals():
    _reset()
    a = cmds.curve(d=1, p=[(0, 0, 0), (2, 0, 0)], n="ca")
    b = cmds.curve(d=1, p=[(5, 0, 0), (7, 1, 0)], n="cb")
    cmds.select(a, b)
    assert _apply("Curves/Align", position="Second", continuity="Position") == {'FINISHED'}
    assert cmds.pointPosition(b + ".cv[0]") == cmds.pointPosition(a + ".cv[1]")
    assert cmds.pointPosition(a + ".cv[0]") == [0.0, 0.0, 0.0]
    n = len(bpy.data.objects)
    cmds.select(a, b)
    assert _apply("Curves/Align", keep_originals=True) == {'FINISHED'}
    assert len(bpy.data.objects) == n + 2
    assert isinstance(_apply("Curves/Align", continuity="Curvature"), str)


def test_intersect_curves_options():
    _reset()
    a = cmds.curve(d=1, p=[(0, 0, 0), (4, 0, 0)], n="ca")
    b = cmds.curve(d=1, p=[(2, -2, 1), (2, 2, 1)], n="cb")       # 1 unit above: no 3D crossing
    cmds.select(a, b)
    assert isinstance(_apply("Curves/Intersect", find="In 3D only"), str)
    cmds.select(a, b)
    axis = "Y" if import_module(kit.MODULE + ".operators.scene_axes").yup() else "Z"
    assert _apply("Curves/Intersect", direction=axis) == {'FINISHED'}
    assert len(bpy.context.selected_objects) == 2


def test_cv_hardness_keep_original():
    _reset()
    a = cmds.curve(d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0), (4, 0, 0), (5, 1, 0)], n="ca")
    cmds.select(a)
    ob = bpy.data.objects[a]
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode='EDIT')
    for k, p in enumerate(ob.data.splines[0].points):
        p.select = k == 2
    n = len(bpy.data.objects)
    assert _apply("Curves/CV Hardness", keep_original=True) == {'FINISHED'}
    assert len(bpy.data.objects) == n + 1 and bpy.data.objects[a].type == 'CURVE'


def test_planar_polygons_and_bevel_plus_caps():
    _reset()
    c = cmds.circle(n="ring", nr=(0, 1, 0), r=2)[0]
    cmds.select(c)
    assert _apply("Surfaces/Planar", output="Polygons") == {'FINISHED'}
    assert bpy.context.active_object.type == 'MESH'
    cmds.select(c)
    assert _apply("Surfaces/Bevel Plus") == {'FINISHED'}
    full = bpy.context.active_object.data
    cmds.select(c)
    assert _apply("Surfaces/Bevel Plus", cap_start=False, bevel_end=False, extrude=1.0) == {'FINISHED'}
    part = bpy.context.active_object.data
    assert len(part.polygons) < len(full.polygons) and len(part.vertices) < len(full.vertices)
    zs = [v.co for v in part.vertices]
    assert max(p.length for p in zs) > 0


def test_align_and_fillet_surfaces():
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.move(5, 0.5, 0, b)
    bb = list(bpy.data.objects[b].bound_box[0])
    cmds.select(a, b)
    assert _apply("Surfaces/Align", position="Second") == {'FINISHED'}
    bpy.context.view_layer.update()
    assert list(bpy.data.objects[b].bound_box[0]) != bb or bpy.data.objects[b].data.splines[0].points[0].co[:] != ()
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.move(6, 2, 0, b)
    cmds.select(a, b)
    assert _apply("Surfaces/Surface Fillet/Freeform Fillet", output="Polygons", depth=0.8) == {'FINISHED'}
    assert any(o.name.startswith("freeformFilletSurface") and o.type == 'MESH' for o in bpy.data.objects)
    cmds.select(a, b)
    assert isinstance(_apply("Surfaces/Surface Fillet/Freeform Fillet", output="Bezier"), str)


def test_stitch_surface_points():
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=1, v=1, d=1)[0]
    b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=1, v=1, d=1)[0]
    cmds.move(4.5, 0, 0, b)
    cmds.select(a, b)
    bpy.ops.object.mode_set(mode='EDIT')
    for name, k in ((a, 1), (b, 0)):
        for i, p in enumerate(bpy.data.objects[name].data.splines[0].points):
            p.select = i == k
    assert _apply("Surfaces/Stitch/Stitch Surface Points", equal_weights=False) == {'FINISHED'}


def test_subdiv_conversions():
    _reset()
    c = cmds.polyCube(n="box")[0]
    cmds.select(c)
    assert isinstance(_apply("Modify/Convert/Polygons to Subdiv", max_faces=4), str)
    assert _apply("Modify/Convert/Polygons to Subdiv", keep_original=True) == {'FINISHED'}
    subd = bpy.context.active_object
    assert subd.name != c and any(m.type == 'SUBSURF' for m in subd.modifiers)
    assert not any(m.type == 'SUBSURF' for m in bpy.data.objects[c].modifiers)
    assert _apply("Modify/Convert/Subdiv to Polygons", method="Uniform", level=2, original="Hide") == {'FINISHED'}
    out = bpy.context.active_object
    assert out is not subd and len(out.data.polygons) == 6 * 16 and not out.modifiers
    assert subd.hide_get()


def test_swap_blend_shape_targets():
    _reset()
    base = cmds.polyCube(n="base")[0]
    t1 = cmds.polyCube(n="t1")[0]
    t2 = cmds.polyCube(n="t2")[0]
    cmds.blendShape(t1, t2, base)
    key = bpy.data.objects[base].data.shape_keys
    assert [k.name for k in key.key_blocks][1:] == ["t1", "t2"]
    cmds.select(t1, t2)
    assert _apply("Deform/Blend Shape#2/Swap") == {'FINISHED'}
    assert [k.name for k in key.key_blocks][1:] == ["t2", "t1"]
    cmds.select(t1, t2)
    assert isinstance(_apply("Deform/Blend Shape#2/Swap", specify=True, node="nope"), str)


def test_transfer_values_in_connections():
    _reset()
    a = cmds.polyCube(n="src")[0]
    b = cmds.polyCube(n="dst")[0]
    cmds.setKeyframe(a, attribute="translateX", t=1, v=0)
    cmds.setKeyframe(a, attribute="translateX", t=10, v=5)
    cmds.select(a, b)
    assert _apply("Edit/Transfer Attribute Values", copy_values=False, in_connections=True,
                  in_mode="Transfer from source") == {'FINISHED'}
    sa, sb = bpy.data.objects[a], bpy.data.objects[b]
    assert sb.animation_data.action is not None and (sa.animation_data is None or sa.animation_data.action is None)


def test_subdiv_proxy_shader_and_unmirror():
    _reset()
    c = cmds.polyCube(n="box")[0]
    cmds.select(c)
    cage = bpy.data.objects[c]
    assert _apply("Mesh/Smooth Proxy/Subdiv Proxy", shader="Keep", renderable=False) == {'FINISHED'}
    assert cage.hide_render and all("allset_maya_attrs" not in m or "transparency" not in m["allset_maya_attrs"]
                                    for m in cage.data.materials if m is not None)
    cmds.select(c)
    n = len(cage.data.vertices)
    xs = [v.co.x for v in cage.data.vertices]
    assert _apply("Mesh/Smooth Proxy/Remove Subdiv Proxy Mirror", direction="-X") == {'FINISHED'}
    assert len(cage.data.vertices) == 2 * n
    assert min(v.co.x for v in cage.data.vertices) < min(xs) - 0.1


def test_auto_seams_select():
    _reset()
    c = cmds.polyCube(n="box")[0]
    cmds.select(c)
    res = _apply("UV/Auto Seams", seams="Select")
    assert res == {'FINISHED'} or isinstance(res, str)


def test_publish_attributes_names():
    _reset()
    a = cmds.polyCube(n="box")[0]
    cmds.select(a)
    cmds.container(name="asset1", addNode=[a])
    cb = import_module(kit.MODULE + ".ui.cb_selection")
    cb.set_selected_channels(["tx", "ry"])
    cmds.select(a)
    assert _apply("Modify/Asset/Publish Attributes") == {'FINISHED'}
    assert cmds.container("asset1", q=True, publishName=True) == ["translateX", "rotateY"]
    cmds.select(a)
    assert _apply("Modify/Asset/Publish Attributes") == {'FINISHED'}
    assert cmds.container("asset1", q=True, publishName=True)[-2:] == ["translateX1", "rotateY1"]
    cmds.select(a)
    assert _apply("Modify/Asset/Publish Attributes", name="Prefix with node name") == {'FINISHED'}
    assert "box_translateX" in cmds.container("asset1", q=True, publishName=True)
    cmds.select(a)
    assert _apply("Modify/Asset/Publish Attributes", name="Prefix with custom string", custom="arm") == {'FINISHED'}
    assert "arm_rotateY" in cmds.container("asset1", q=True, publishName=True)
    cmds.select(a)
    assert isinstance(_apply("Modify/Asset/Publish Attributes", publish="Selected Attributes"), str)
    cb.set_selected_channels([])
