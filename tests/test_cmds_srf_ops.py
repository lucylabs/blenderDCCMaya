"""maya.cmds look-alike: Surfaces menu tools and curves on surfaces (command_line/cmds_srf_ops.py on
operators/surfaces_math_tools.py): Extend, Align, Global Stitch, Circular Fillet, Project Curve, Extend Curve On
Surface, Project Tangent, Trim / Untrim, Intersect names. The expected values are Maya 2027.3's (parity rows
1650-1663)."""

from importlib import import_module

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")

UP_AXIS = 'Y'          # the numbers below are Maya's (Y up), like the parity harness


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-4):
    a, b = list(a), list(b)
    assert len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b)), (a, b)


def _plane(name, **kw):
    return cmds.nurbsPlane(n=name, ax=kw.pop("ax", (0, 1, 0)), w=4, u=2, v=2)[0]


def test_extend_surface_adds_a_tangent_span():
    _new()
    a = _plane("srfA")
    assert cmds.extendSurface(a, distance=1, extendSide=0, extendDirection=1, ch=True) == ["srfA", "extendSurface1"]
    assert cmds.getAttr(a + ".spansUV") == [(2, 5)]
    for j, z in enumerate((2.0, 1.3333333, 0.0, -1.3333333, -2.0, -2.3333333, -2.6666667, -3.0)):
        _close(cmds.pointPosition(a + ".cv[0][%d]" % j), (-2, 0, z))


def test_align_moves_the_first_surface():
    _new()
    a, b = _plane("srfA"), _plane("srfB")
    cmds.move(5, 1, 0, b)
    assert cmds.alignSurface(a + ".u[1]", b + ".u[0]", ch=True) == ["srfA", "srfB", "alignSurface1"]
    _close(cmds.pointPosition(a + ".cv[0][0]"), (-1, 1, 2))
    _close(cmds.pointPosition(a + ".cv[4][4]"), (3, 1, -2))
    assert cmds.ls(sl=True) == ["srfB"]


def test_global_stitch_meets_halfway():
    _new()
    a, b = _plane("srfA"), _plane("srfB")
    cmds.move(4.05, 0.05, 0, b)
    out = cmds.globalStitch(a, b, ch=True)
    assert out == ["srfAglobalStitchedSurface1", "srfBglobalStitchedSurface1", "globalStitch1"]
    _close(cmds.pointPosition(out[0] + ".cv[4][2]"), (2.025, 0.025, 0))
    _close(cmds.pointPosition(out[1] + ".cv[0][2]"), (2.025, 0.025, 0))
    _close(cmds.pointPosition(a + ".cv[4][2]"), (2, 0, 0))            # the originals are kept


def test_circular_fillet_of_two_planes():
    _new()
    a = _plane("srfA")
    b = _plane("srfB", ax=(1, 0, 0))
    _close(cmds.pointPosition(b + ".cv[0][1]"), (0, -1.3333333, 2))   # Maya's U / V of a plane about X
    cmds.move(0, 2, 0, b)
    out = cmds.circularFillet(a, b, primaryRadius=0.5, secondaryRadius=0.5, ch=True)
    assert out == ["circularFilletSurface1", "rbfSrf1"]
    assert cmds.nodeType(out[0]) == "surfaceVarGroup"
    s = "circularFilletSurface1_1"
    _close(cmds.pointPosition(s + ".cv[0][0]"), (0.5, 0, -2))
    _close(cmds.pointPosition(s + ".cv[0][1]"), (0.22386, 0, -2))
    _close(cmds.pointPosition(s + ".cv[3][2]"), (0, 0.22386, 2))


def test_project_curve_and_trim_names():
    _new()
    a = _plane("srfA")
    c = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]
    cmds.move(0, 2, 0, c)
    out = cmds.projectCurve(c, a, direction=(0, -1, 0), un=False, ch=True)
    assert out == ["srfA->projectionCurve1", "projectCurve1"]
    assert cmds.nodeType("projectionCurve1") == "curveVarGroup"
    assert sorted(cmds.ls(type="nurbsCurve")) == ["ringShape", "srfAShape->projectionCurve1_Shape1"]
    cvs = cmds.getAttr("projectionCurve1_1.cv[*]")
    assert len(cvs) == 25
    _close(cvs[0], (0, 0, -1))
    _close(cvs[1], (-0.26120, 0, -1))
    _close(cvs[2], (-0.52241, 0, -0.89181))
    cmds.trim(a, locatorU=0.1, locatorV=0.1, ch=True)
    assert cmds.listRelatives(a, shapes=True) == ["srfAtrimmedSurfaceShape1"]
    assert cmds.getAttr("projectionCurve1_1.visibility") is False
    assert cmds.untrim(a, ch=True) == ["srfA", "untrim1"]


def test_extend_curve_on_surface_in_uv():
    _new()
    a = _plane("srfA")
    c = cmds.curveOnSurface(a, uv=[(0.2, 0.2), (0.4, 0.5), (0.6, 0.5), (0.8, 0.2)], d=3)
    assert cmds.extendCurve(c, cos=1, distance=0.5, ch=True) == ["srfA->curve1"]
    cvs = cmds.getAttr("curve1.cv[*]")
    assert len(cvs) == 7
    for got, want in zip(cvs, [(-2, 0, 2), (-1.97658, 0, 2), (-1.60678, 0, 1.81017), (-1.16302, 0, 1.14453),
                               (-0.32, 0, 0), (0.48, 0, 0.12), (1.2, 0, 1.2)]):
        _close(got, want)


def test_project_tangent_turns_the_end():
    _new()
    a = _plane("srfA")
    c = cmds.curve(n="ca", d=3, p=[(-4, 1, 0), (-3, 1, 0), (-2.5, 0.5, 0), (-2, 0, 0)])
    assert cmds.projectTangent(c, a, ch=True) == ["ca", "srfA", "projectTangent1"]
    _close(cmds.getAttr(c + ".cv[2]")[0], (-2, 0, 0.70711))


def test_intersect_names():
    _new()
    a = _plane("srfA")
    s = cmds.sphere(n="ball", r=1)[0]
    assert cmds.intersect(a, s, fs=True, ch=True) == ["srfA->intersectionCurve1", "intersectSurface1"]
    assert sorted(cmds.ls(type="nurbsCurve")) == ["srfAShape->intersectionCurve1_Shape1",
                                                  "srfAShape->intersectionCurve1_Shape2"]
    first = cmds.getAttr("intersectionCurve1_1.cv[*]")
    assert len(first) == 13
    _close(first[0], (1, 0, 0))
    _close(first[6], (0, 0, 1))
