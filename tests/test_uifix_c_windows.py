"""uifix lane C: option boxes of Maya commands the menus left greyed (operators/option_windows_uifix_c.py).

Each item is mapped to ``allset.uifix_c_run`` and has its Maya option window (title / button / fields as GUI Maya
2027.3 shows them). The plain click runs the same maya.cmds look-alike command the parity scenarios check, with the
window's values; values set in the window drive the command's flags."""

from importlib import import_module

import bpy
import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
ow = import_module(kit.MODULE + ".operators.option_windows")
owc = import_module(kit.MODULE + ".operators.option_windows_uifix_c")
menu_map = import_module(kit.MODULE + ".ui.menu_map")
mmc = import_module(kit.MODULE + ".ui.menu_map_uifix_c")
mob = import_module(kit.MODULE + ".ui.menu_option_box")


def _reset():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)


def _click(path):
    """The plain menu click (no saved option values: Maya's defaults)."""
    return bpy.ops.allset.uifix_c_run(item=path)


def _apply(path, **values):
    """The window's Apply with ``values`` over its defaults (not saved)."""
    w = ow.find_path(path)
    return ow.run(w, bpy.context, values)


def test_every_item_is_mapped_with_its_window():
    assert len(mmc.PATHS) == len(set(mmc.PATHS)) >= 75
    keys = set()
    for path in mmc.PATHS:
        assert menu_map.MAP[path] == ("allset.uifix_c_run", {"item": path}), path
        w = ow.find_path(path)
        assert w is not None and w.key.startswith("c_") and w.key not in keys, path
        keys.add(w.key)
        assert mob.option_kind(path) == "window", path
        assert hasattr(bpy.types, "ALLSET_OT_opt_" + w.key), path
        assert ow.find(menu_map.MAP[path]) is w, path


def test_window_titles_and_buttons():
    w = ow.find_path("Surfaces/Extend")
    assert (w.title, w.action) == ("Extend Surface Options", "Extend")
    assert [f.label or f.text for f in w.fields] == ["Extension type:", "Distance:", "Extend side:",
                                                     "Extend direction:", "Keep original"]
    assert w.defaults() == {"extension_type": "Tangent", "distance": 1.0, "extend_side": "End",
                            "extend_direction": "U", "keep_original": False}
    w = ow.find_path("Edit Mesh/Project Curve on Mesh")
    assert (w.action, w.apply_text) == ("Project Curve And Close", "Project Curve")
    w = ow.find_path("Effects/Shatter")
    assert w.title == "Create Shatter Effect Options" and not w.fields and w.missing


def test_nothing_selected_is_a_maya_error_not_a_crash():
    _reset()
    for path in ("Surfaces/Extend", "Curves/Project Tangent", "Skin/Interactive Bind Skin",
                 "Effects/Shatter", "Modify/Asset/Remove from Asset"):
        try:
            res = _click(path)
        except RuntimeError:
            continue            # reported as an Error, like Maya
        assert res == {'CANCELLED'}, path


def test_extend_surface_click_and_options():
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.select(a)
    assert _click("Surfaces/Extend") == {'FINISHED'}
    assert cmds.getAttr(a + ".spansU") > 2 and cmds.getAttr(a + ".spansV") == 2, "extended along U"
    one = cmds.getAttr(a + ".spansU")
    b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.select(b)
    assert _apply("Surfaces/Extend", extend_side="Both", extend_direction="V") == {'FINISHED'}
    assert cmds.getAttr(b + ".spansU") == 2 and cmds.getAttr(b + ".spansV") > one, "both ends of V"
    c = cmds.nurbsPlane(n="srfC", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.select(c)
    assert _apply("Surfaces/Extend", keep_original=True) == {'FINISHED'}
    assert "srfCextendedSurface" in [o.name.rstrip("0123456789") for o in bpy.data.objects]
    assert cmds.getAttr(c + ".spansU") == 2


def test_offset_bevel_intersect_project_stitch_fillet():
    _reset()
    s = cmds.sphere(n="ball", r=2)[0]
    cmds.select(s)
    assert _click("Surfaces/Offset") == {'FINISHED'} and "offsetNurbsSurface1" in cmds.ls(type="nurbsSurface")
    _reset()
    c = cmds.circle(n="ring", nr=(0, 1, 0), r=2)[0]
    cmds.select(c)
    assert _click("Surfaces/Bevel") == {'FINISHED'} and cmds.ls(sl=True) == ["beveledSurface1"]
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    b = cmds.sphere(n="ball", r=1)[0]
    cmds.select(a, b)
    assert _apply("Surfaces/Intersect", create_for="First surface") == {'FINISHED'}
    crvs = cmds.ls(type="nurbsCurve")
    assert crvs and all(n.startswith("srfA") for n in crvs), crvs
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    r = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]
    cmds.move(0, 2, 0, r)
    cmds.select(r, a)
    assert _apply("Surfaces/Project Curve on Surface", project_along="Surface normal") == {'FINISHED'}
    assert any("projectionCurve1" in n for n in cmds.ls(type="nurbsCurve"))
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.move(4.05, 0.05, 0, b)
    cmds.select(a, b)
    assert _click("Surfaces/Stitch/Global Stitch") == {'FINISHED'}
    assert cmds.ls(sl=True) == ["srfAglobalStitchedSurface1", "srfBglobalStitchedSurface1"]
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    b = cmds.nurbsPlane(n="srfB", ax=(1, 0, 0), w=4, u=2, v=2)[0]
    cmds.move(0, 2, 0, b)
    cmds.select(a, b)
    assert _apply("Surfaces/Surface Fillet/Circular Fillet", radius=0.5) == {'FINISHED'}
    assert cmds.ls(sl=True) == ["circularFilletSurface1"]


def test_birail2_picks_profiles_and_rails_from_the_selection():
    _reset()
    r1 = cmds.curve(d=1, p=[(0, 0, 0), (0, 0, 10)], n='rail1')
    r2 = cmds.curve(d=1, p=[(4, 0, 0), (4, 0, 10)], n='rail2')
    p1 = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n='prof1')
    p2 = cmds.curve(d=3, p=[(0, 0, 10), (1, 0.5, 10), (3, 0.5, 10), (4, 0, 10)], n='prof2')
    roles = owc.birail2_roles([bpy.data.objects[n] for n in (p2, p1, r2, r1)])
    assert [o.name for o in roles] == ["prof1", "prof2", "rail1", "rail2"], "profiles first, then the rails"
    cmds.select(p2, p1, r2, r1)
    assert _click("Surfaces/Birail/Birail 2 Tool") == {'FINISHED'}
    assert cmds.ls(type="nurbsSurface") == ["dpsBirailSurfaceShape1"]


def test_curves_on_surface_and_project_tangent():
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    c = cmds.curveOnSurface(a, uv=[(0.2, 0.2), (0.4, 0.5), (0.6, 0.5), (0.8, 0.2)], d=3)
    cmds.select(c)
    assert _click("Curves/Offset/Offset Curve On Surface") == {'FINISHED'}
    assert any("offsetNurbsCos" in n for n in cmds.ls(type="nurbsCurve"))
    cmds.select(c)
    assert _click("Curves/Extend/Extend Curve On Surface") == {'FINISHED'}
    _reset()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    c = cmds.curve(n="ca", d=3, p=[(-4, 1, 0), (-3, 1, 0), (-2.5, 0.5, 0), (-2, 0, 0)])
    before = cmds.getAttr("ca.cv[2]")
    cmds.select(c, a)
    assert _click("Curves/Project Tangent") == {'FINISHED'}
    assert cmds.getAttr("ca.cv[2]") != before


def test_edit_mesh_items():
    _reset()
    b = cmds.polyCube(n="box")[0]
    cmds.select(b + ".f[1]")
    assert _click("Edit Mesh/Assign Invisible Faces") == {'FINISHED'}
    assert cmds.ls(type="polyHoleFace") == ["polyHoleFace1"]
    _reset()
    p = cmds.polyPlane(n="p", w=4, h=4, sx=4, sy=4)[0]
    c = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]
    cmds.move(0, 2, 0, c)
    cmds.select(c, p)
    assert _apply("Edit Mesh/Project Curve on Mesh", along="ZX plane") == {'FINISHED'}
    assert any("polyProjectionCurve" in n for n in cmds.ls(type="nurbsCurve"))


def test_create_items_use_their_options():
    _reset()
    cmds.select(clear=True)
    assert _click("Create/Construction Plane") == {'FINISHED'}
    plane = cmds.ls(sl=True)[0]
    assert cmds.ls(type="plane") and cmds.getAttr(plane + ".scale")[0][:2] == (12.0, 12.0)
    assert _apply("Create/Construction Plane", size=10.0) == {'FINISHED'}
    assert cmds.getAttr(cmds.ls(sl=True)[0] + ".scale")[0][:2] == (5.0, 5.0)
    assert _apply("Create/Lights/Ambient Light", intensity=0.5) == {'FINISHED'}
    assert cmds.getAttr(cmds.ls(type="ambientLight")[0] + ".intensity") == 0.5
    assert _apply("Create/Lights/Volume Light", intensity=2.0) == {'FINISHED'}
    assert cmds.getAttr(cmds.ls(type="volumeLight")[0] + ".intensity") == 2.0
    assert _apply("Create/Sets/Partition", name="myPartition") == {'FINISHED'}
    assert "myPartition" in cmds.ls(type="partition")


def test_display_nurbs_smoothness():
    _reset()
    s = cmds.sphere(n="ns")[0]
    t = cmds.sphere(n="other")[0]
    cmds.select(s)
    assert _apply("Display/NURBS/Custom Smoothness", div_u=2, div_v=3, curve_div=8, shaded_div=2) == {'FINISHED'}
    q = [cmds.displaySmoothness(s, q=True, **{k: True}) for k in ("divisionsU", "divisionsV", "pointsWire",
                                                                  "pointsShaded")]
    assert q == [[2], [3], [8], [2]]
    assert cmds.displaySmoothness(t, q=True, pointsWire=True) == [4], "Active: the selected only"
    assert _apply("Display/NURBS/Fine", affected="All") == {'FINISHED'}
    assert bpy.data.objects[t].data.resolution_u == 12


def test_delete_expressions_below():
    _reset()
    b = cmds.polyCube(n="box")[0]
    c = cmds.polyCube(n="box2")[0]
    cmds.parent(c, b)
    cmds.expression(s="box.translateY = frame * 0.5;", n="ex1")
    cmds.expression(s="box2.translateX = frame;", n="ex2")
    cmds.select(b)
    assert _click("Edit/Delete by Type/Non-particle Expressions") == {'FINISHED'}
    assert cmds.ls(type="expression") == ["ex2"]
    cmds.select(b)
    assert _apply("Edit/Delete by Type/Non-particle Expressions", hierarchy="Below") == {'FINISHED'}
    assert not cmds.ls(type="expression")


def test_nurbs_tessellation_options():
    _reset()
    s = cmds.sphere(n="ns")[0]
    sh = cmds.listRelatives(s, shapes=True)[0]
    cmds.select(s)
    assert _click("Render/Set NURBS Tessellation") == {'FINISHED'}
    assert [cmds.getAttr(sh + "." + a) for a in ("modeU", "numberU", "curvatureTolerance")] == [1, 7, 2]
    assert _apply("Render/Set NURBS Tessellation", u_factor=2.0, curvature="Low quality") == {'FINISHED'}
    assert [cmds.getAttr(sh + "." + a) for a in ("numberU", "curvatureTolerance")] == [9, 3]


def test_interactive_bind_skin_options():
    _reset()
    m = cmds.polyCylinder(n="arm", h=4, sy=4)[0]
    cmds.select(clear=True)
    j1 = cmds.joint(n="j1", p=(0, -2, 0))
    cmds.joint(n="j2", p=(0, 0, 0))
    cmds.joint(n="j3", p=(0, 2, 0))
    cmds.select(j1, m)
    assert _apply("Skin/Interactive Bind Skin", max_influences=2) == {'FINISHED'}
    sc = cmds.ls(type="skinCluster")
    assert sc == ["skinCluster1"] and cmds.ls(sl=True) == ["j1"]
    assert cmds.skinCluster(sc[0], q=True, maximumInfluences=True) == 2


def test_animated_sweep_time_range():
    _reset()
    c = cmds.curve(n="crv", d=1, p=[(0, 0, 0), (1, 0, 0)])
    cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
    cmds.setKeyframe(c, attribute="translateY", t=10, v=5)
    cmds.select(c)
    assert _click("Visualize/Create Animated Sweep") == {'FINISHED'}
    assert cmds.ls(sl=True) == ["loftedSurface1"]
    assert len([o for o in bpy.data.objects if o.name.startswith("transform1_")]) == 10
    cmds.select(c)
    assert _apply("Visualize/Create Animated Sweep", start=1.0, end=5.0, by=2.0) == {'FINISHED'}
    assert len([o for o in bpy.data.objects if o.name.startswith("transform2_")]) == 3


def test_assets():
    _reset()
    a = cmds.polyCube(n="box")[0]
    b = cmds.polySphere(n="ball")[0]
    cmds.polyCone(n="cone")
    cmds.select(a, b)
    assert _click("Create/Asset/Create Asset") == {'FINISHED'}
    ct = cmds.ls(type="container")
    assert ct == ["asset1"] and sorted(cmds.container(ct[0], q=True, nodeList=True)) == ["ball", "box"]
    cmds.container(ct[0], e=True, current=True)
    cmds.select("cone")
    assert _click("Modify/Asset/Add to Asset") == {'FINISHED'}
    assert sorted(cmds.container(ct[0], q=True, nodeList=True)) == ["ball", "box", "cone"]
    cmds.select(a)
    assert _click("Modify/Asset/Remove from Asset") == {'FINISHED'}
    assert sorted(cmds.container(ct[0], q=True, nodeList=True)) == ["ball", "cone"]
    cmds.select(b)
    assert _apply("Modify/Asset/Advanced Assets/Node Publishing/Publish Child Anchor", name="hand") == {'FINISHED'}
    assert cmds.container(ct[0], q=True, publishAsChild=True) == ["hand", "ball"]


def test_fx_runtime_items_run_their_command():
    _reset()
    assert _click("nParticles/Create Emitter") == {'FINISHED'}
    assert any(o.name.startswith("emitter") for o in bpy.data.objects)
    assert _click("Fluids/Pond") == {'FINISHED'}
