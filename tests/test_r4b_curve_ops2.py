"""maya.cmds look-alike: the round-4 curve / surface commands (command_line/cmds_curve_ops2.py): duplicateCurve,
curveIntersect, nurbsCurveToBezier, polyToCurve, duplicateSurface, detachSurface, closeSurface, bevelPlus. The
expected values are Maya 2027's (parity goldens 876, 877, 1014-1026)."""

from importlib import import_module

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-3):
    a, b = list(a), list(b)
    assert len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b)), (a, b)


def test_curve_commands():
    _new()
    srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.move(0, 1, 0, srf)
    out = cmds.duplicateCurve(srf + ".u[0.5]", ch=True, rn=False, local=False)
    assert out == ["duplicatedCurve1", "curveFromSurfaceIso1"]
    _close(cmds.getAttr("duplicatedCurve1.cv[0]")[0], (0, 1, 2))
    a = cmds.curve(n="a", d=1, p=[(0, 0, 0), (4, 0, 0)])
    b = cmds.curve(n="b", d=1, p=[(1, -1, 0), (1, 1, 0)])
    assert cmds.curveIntersect(a, b, useDirection=False) == "0.25 0.5 "
    crv = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0), (6, 1, 0)])
    cmds.select(crv)
    cmds.nurbsCurveToBezier()
    assert cmds.nodeType(cmds.listRelatives(crv, shapes=True)[0]) == "bezierCurve"
    assert cmds.getAttr(crv + ".spans") == 4


def test_poly_to_curve():
    _new()
    c = cmds.polyCylinder(n="cyl", sx=8)[0]
    out = cmds.polyToCurve(c + ".e[0:7]", form=2, degree=3)
    assert out == ["polyToCurve1", "polyEdgeToCurve1"]
    assert cmds.getAttr("polyToCurve1.form") == 2 and cmds.getAttr("polyToCurve1.spans") == 8
    _close(cmds.getAttr("polyToCurve1.cv[0]")[0], (1.1082, -1, 0))


def test_surface_commands():
    _new()
    srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    out = cmds.duplicateSurface(srf + ".sf[0][0]", ch=True)
    assert out == ["duplicatedSurface1", "subSurface1"]
    assert cmds.getAttr("duplicatedSurface1.spansUV")[0] == (1, 1)
    assert cmds.getAttr(srf + ".spansUV")[0] == (2, 2)          # the input stays as it was
    _new()
    srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), w=4, u=4, v=2)[0]
    out = cmds.detachSurface(srf + ".u[0.5]", ch=True, rpo=True)
    assert out == ["detachedSurface1", "srf", "detachSurface1"]
    assert cmds.getAttr(srf + ".spansUV")[0] == (2, 2)
    _new()
    srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), w=4, u=4, v=2)[0]
    out = cmds.closeSurface(srf, ch=True, ps=0, rpo=True)
    assert out == ["srf", "closeSurface1"]
    assert cmds.getAttr(srf + ".formU") == 2 and cmds.getAttr(srf + ".spansU") == 7


def test_bevel_plus_counts():
    _new()
    crv = cmds.circle(n="ring", nr=(0, 1, 0), r=2)[0]
    out = cmds.bevelPlus(crv, ch=True)
    assert out == ["bevelPolygon1", "bevelPlus1"]
    assert cmds.polyEvaluate(out[0], v=True, e=True, f=True) == {"vertex": 528, "edge": 1008, "face": 482} or \
        (cmds.polyEvaluate(out[0], v=True), cmds.polyEvaluate(out[0], f=True)) == (528, 482)
