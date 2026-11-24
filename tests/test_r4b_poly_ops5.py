"""maya.cmds look-alike, round-4 modeling parity (command_line/cmds_poly_ops5.py, prim_*.py, bridge_curve.py):
Polygon Disc vertex order (Maya's kite subdivision), Maya's face-order edge ids on Gear / Soccer Ball / Super Shape,
Super Ellipse defaults, colour sets and Apply Color, Create Polygon, Make Hole, Camera-based, Auto Seams and the
4-division Bridge taper."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
rmb_nodes = import_module(kit.MODULE + ".marking.rmb_nodes")
prim_nodes = import_module(kit.MODULE + ".operators.prim_nodes")
disc = import_module(kit.MODULE + ".operators.prim_disc_platonic")
bridge_curve = import_module(kit.MODULE + ".operators.bridge_curve")


def _new():
    prefs = bpy.context.preferences.addons[kit.MODULE].preferences
    if prefs.display_up_axis != 'Y':
        prefs.display_up_axis = 'Y'
        import_module(kit.MODULE + ".preferences").apply_up_axis(prefs)
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _inputs(name):
    return [n[0] for n in rmb_nodes.input_nodes(bpy.data.objects[name])]


def _close(a, b, tol=1e-4):
    return all(abs(x - y) < tol for x, y in zip(a, b)), (a, b)


def test_face_order_edges_number_edges_where_they_first_appear():
    assert prim_nodes.face_order_edges([[0, 1, 2], [2, 1, 3]]) == [(0, 1), (1, 2), (2, 0), (1, 3), (3, 2)]


def test_disc_kites_follow_maya_order():
    m = disc.poly_disc({"sides": 6, "subdivisionMode": 0, "subdivisions": 2, "radius": 2})
    assert len(m.verts) == 37 and len(m.faces) == 24
    assert _close(m.verts[0], (-1.0, 0.0, 3 ** 0.5))[0] and _close(m.verts[6], (0.0, 0.0, 3 ** 0.5))[0]
    assert m.faces[0] == [16, 11, 13, 17], m.faces[:2]
    m = disc.poly_disc({"sides": 3, "subdivisionMode": 4, "subdivisions": 3, "radius": 1})
    assert len(m.verts) == 61 and _close(m.verts[3], (0.0, 0.0, 1.0))[0] and _close(m.verts[7], (-1.0, 0.0, 0.0))[0]
    assert m.edges[0] == (m.faces[0][0], m.faces[0][1])


def test_primitive_commands_return_maya_nodes():
    _new()
    assert cmds.polyDisc(sides=6, subdivisionMode=0, subdivisions=2, radius=2) == ["pDisc1", "polyDisc1"]
    assert cmds.polyGear()[1] == "polyGear1"
    assert cmds.polyPrimitive(r=1, polyType=0) == ["pSolid1", "polyPrimitiveMisc1"]
    me = bpy.data.objects["pSolid1"].data
    assert sorted(me.edges[0].vertices) == [0, 1]
    name = cmds.polySuperShape(shape="SuperEllipse")[0]
    p = cmds.pointPosition(name + ".vtx[0]")
    assert sorted(round(abs(c), 4) for c in p) == [0, 1, 1], p     # exponent 0: a cube's corner, not a sphere


def test_colour_sets_and_apply_color():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.polyColorSet(c, create=True, colorSet="colorA")
    cmds.polyColorSet(c, create=True, colorSet="colorB")
    assert cmds.polyColorSet(c, q=True, currentColorSet=True) == ["colorA"]
    cmds.polyColorSet(c, currentColorSet=True, colorSet="colorB")
    cmds.polyColorSet(c, delete=True)
    cmds.polyColorSet(c, rename=True, colorSet="colorA", newColorSet="paint")
    assert cmds.polyColorSet(c, q=True, allColorSets=True) == ["paint"]
    cmds.polyColorPerVertex(c + ".vtx[3]", r=0.25, g=0.5, b=1, a=1)
    assert _close(cmds.polyColorPerVertex(c + ".vtx[3]", q=True, rgb=True), (0.25, 0.5, 1))[0]
    assert _close(cmds.polyColorPerVertex(c + ".vtx[0]", q=True, rgb=True), (1, 1, 1))[0]
    assert _inputs(c)[:3] == ["polyColorPerVertex1", "deleteColorSet1", "createColorSet2"], _inputs(c)


def test_create_facet_and_make_hole():
    _new()
    assert cmds.polyCreateFacet(p=[(0, 0, 0), (2, 0, 0), (2, 0, -2), (0, 0, -2)], n="quad") == ["quad",
                                                                                              "polyCreateFace1"]
    me = bpy.data.objects["quad"].data
    assert [sorted(e.vertices) for e in me.edges] == [[0, 1], [1, 2], [2, 3], [0, 3]]
    p = cmds.pointPosition("quad.vtx[2]")
    assert _close(p, (2, 0, -2))[0], p
    a = cmds.polyPlane(n="big", w=4, h=4, sx=1, sy=1)[0]
    b = cmds.polyPlane(n="small", w=1, h=1, sx=1, sy=1)[0]
    cmds.move(0, 0.5, 0, b)
    m = cmds.polyUnite(a, b, ch=False, n="m")[0]
    assert cmds.polyMergeFacet(m, firstFacet=0, secondFacet=1) == ["polyMergeFace1"]
    assert cmds.polyEvaluate(m, v=True) == 8


def test_camera_based_selects_the_node_and_auto_seams_runs_in_object_mode():
    _new()
    c = cmds.polyCube(n="box")[0]
    node = cmds.polyProjection(c + ".f[*]", type="Planar", ibd=True, md="z")
    assert node == ["polyPlanarProj1"] and "polyPlanarProj1" in cmds.ls(sl=True)
    s = cmds.polySphere(n="ball", sx=12, sy=8)[0]
    cmds.u3dAutoSeam(s, s=0, p=1)
    assert cmds.polyEvaluate(s, uvcoord=True) >= 115


def test_bridge_taper_four_divisions():
    for taper, r1, r2 in ((0.25, 0.5125, 0.19), (0.5, 0.65, 13 / 30), (1.0, 1.0, 1.0), (2.0, 2.0, 34 / 15)):
        assert abs(bridge_curve.taper_value(taper, 0.2, 4) - r1) < 1e-9
        assert abs(bridge_curve.taper_value(taper, 0.6, 4) - r2) < 1e-9
    assert abs(bridge_curve.taper_value(0.5, 0.5, 3) - 0.5) < 1e-9      # 3 divisions: the Hermite middle section
    assert abs(bridge_curve.taper_value(0.5, 0.25, 3) - 0.65625) < 1e-9
