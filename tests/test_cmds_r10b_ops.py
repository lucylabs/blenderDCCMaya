"""Parity round 10b: Fire's rig group pivot, stitchSurfacePoints -replaceOriginal, the displacementShader node and
Modify > Convert > Displacement to Polygons. Values from Maya 2027.3 (parity 1729, 1660, 1685; probes p64-p67)."""

from importlib import import_module


import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _close(a, b, tol=1e-4):
    return all(abs(x - y) < tol for x, y in zip(a, b))


def test_fire_rig_group_pivot():
    _new()
    s = cmds.polySphere(n="ball", r=3)[0]
    cmds.move(5, 2, -1, s)
    cmds.select(s)
    cmds.Fire()
    assert _close(cmds.xform("group1", q=True, ws=True, rp=True), (-0.125, 119.0 / 480.0 - 0.625, -0.25))


def test_stitch_surface_points_replace_original():
    _new()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.move(4.5, 0.5, 0, b)
    out = cmds.stitchSurfacePoints(a + ".cv[4][0]", b + ".cv[0][0]", ch=True, rpo=True)
    assert out == ["srfA", "srfB", "avgNurbsSurfacePoints1", "stitchSrf2", "stitchSrf3"]
    assert _close(cmds.pointPosition(a + ".cv[4][0]"), (2.25, 0.25, 2.0))
    assert _close(cmds.pointPosition(b + ".cv[0][0]"), (2.25, 0.25, 2.0))


def test_displacement_shader_and_displacement_to_polygons():
    _new()
    p = cmds.polyPlane(n="p", w=4, h=4, sx=2, sy=2)[0]
    m = cmds.shadingNode("lambert", asShader=True, n="dispMat")
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="dispMatSG")
    cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
    ds = cmds.shadingNode("displacementShader", asShader=True)
    assert ds == "displacementShader1" and cmds.nodeType(ds) == "displacementShader"
    assert cmds.getAttr(ds + ".scale") == 1.0 and cmds.getAttr(ds + ".yIsUp") is True
    assert cmds.getAttr(ds + ".vectorSpace") == 1
    cmds.setAttr(ds + ".displacement", 0.5)
    cmds.connectAttr(ds + ".displacement", sg + ".displacementShader")
    cmds.sets(p, e=True, forceElement=sg)
    cmds.select(p)
    cmds.DisplacementToPolygon()
    assert cmds.ls(sl=True) == ["p_displacement1"]
    assert cmds.listRelatives("p_displacement1", s=True) == ["pShape_displacement1"]
    bb = cmds.exactWorldBoundingBox("p_displacement1")
    assert abs(bb[1] - 0.5) < 1e-4 and abs(bb[4] - 0.5) < 1e-4
