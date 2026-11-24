"""maya.cmds look-alike: NURBS curve / surface commands (command_line/cmds_curve_ops.py) on the kit's Curves and
Surfaces maths: exact knot edits (reverse, insert knot, detach, attach, bezier, open a circle), queries (arclen,
pointOnCurve, pointOnSurface, getAttr spans / ranges), surfaces (loft orientation, revolve, boundary), CV components.
The expected values are Maya 2027's (parity goldens 620-675)."""

from importlib import import_module

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")

UP_AXIS = 'Y'          # the numbers below are Maya's (Y up), like the parity harness
P5 = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-3):
    a, b = list(a), list(b)
    assert len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b)), (a, b)


def _cvs(name):
    return cmds.getAttr(name + ".cv[*]")


def test_insert_knot_and_detach_are_exact():
    _new()
    crv = cmds.curve(d=3, p=P5, n="crv")
    cmds.insertKnotCurve(crv + ".u[0.5]", ch=True, rpo=True, nk=1, add=True)
    assert cmds.getAttr(crv + ".spans") == 3
    for got, want in zip(_cvs(crv), [(0, 0, 0), (1, 1.5, 0), (2.5, 2, 0), (4.5, -0.25, 0), (6, 2, 0), (8, 0, 0)]):
        _close(got, want)
    assert cmds.getAttr(crv + ".minMaxValue")[0] == (0.0, 2.0)
    _new()
    crv = cmds.curve(d=3, p=P5, n="crv")
    out = cmds.detachCurve(crv + ".u[0.75]", ch=True, rpo=True)
    assert out == ["crvdetachedCurve2", "crv"]
    assert cmds.getAttr(crv + ".spans") == 1 and cmds.getAttr("crvdetachedCurve2.spans") == 2
    _close(_cvs(crv)[-1], (3.234375, 1.16015625, 0))
    _close(_cvs("crvdetachedCurve2")[0], (3.234375, 1.16015625, 0))


def test_reverse_attach_and_bezier():
    _new()
    crv = cmds.curve(d=3, p=P5, n="crv")
    cmds.reverseCurve(crv, ch=True, rpo=True)
    _close(cmds.pointOnCurve(crv, pr=0.0, p=True), (8, 0, 0))
    _new()
    a = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n="cA")
    b = cmds.curve(d=3, p=[(5, 0, 0), (6, -2, 0), (8, -2, 0), (9, 0, 0)], n="cB")
    assert cmds.attachCurve(a, b, rpo=True, m=1, bb=0.5, kmk=False) == ["cA", "cB"]
    for got, want in zip(_cvs(a), [(0, 0, 0), (1, 2, 0), (4.5, 0, 0), (8, -2, 0), (9, 0, 0)]):
        _close(got, want)
    _new()
    bez = cmds.curve(bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0),
                                          (6, 0, 0)], k=[0, 0, 0, 1, 1, 1, 2, 2, 2], n="bez")
    assert cmds.nodeType(cmds.listRelatives(bez, s=True)[0]) == "bezierCurve"
    cmds.select(bez)
    cmds.bezierCurveToNurbs()
    assert cmds.nodeType(cmds.listRelatives(bez, s=True)[0]) == "nurbsCurve"
    assert cmds.getAttr(bez + ".spans") == 4
    _close(cmds.pointOnCurve(bez, pr=1.0, p=True), (3, 0, 0))


def test_queries_and_open_circle():
    _new()
    crv = cmds.curve(d=3, p=P5, n="crv")
    assert abs(cmds.arclen(crv) - 9.249894795693598) < 1e-3
    _close(cmds.pointOnCurve(crv, pr=0.5, nt=True), (0.970142500145332, -0.242535625036333, 0))
    _close(cmds.pointOnCurve(crv, pr=0.5, nn=True), (-0.2425356250363329, -0.9701425001453319, 0))
    assert abs(cmds.pointOnCurve(crv, pr=0.5, cr=True) - 1.4667856229527112) < 1e-3
    _close(cmds.pointOnCurve(crv, top=True, pr=0.25, p=True), (2.375, 1.59375, 0))
    info = cmds.pointOnCurve(crv, ch=True, pr=1.2)
    assert cmds.nodeType(info) == "pointOnCurveInfo"
    _close(cmds.getAttr(info + ".position")[0], (4.608, 0.768, 0))
    ring = cmds.circle(nr=(0, 1, 0), r=2, n="ring")[0]
    assert cmds.listRelatives(ring, s=True) == ["ringShape"]
    assert abs(cmds.arclen(ring) - 12.558762657673592) < 1e-3
    cmds.closeCurve(ring, ps=1, rpo=True)
    assert cmds.getAttr(ring + ".form") == 0 and cmds.getAttr(ring + ".spans") == 5
    _close(_cvs(ring)[0], (0, 0, -2))


def test_loft_orientation_revolve_and_surface_queries():
    _new()
    a = cmds.circle(nr=(0, 1, 0), r=2, n="c0")[0]
    assert cmds.listRelatives(a, s=True) == ["c0Shape"]
    b = cmds.circle(nr=(0, 1, 0), r=1, n="c1")[0]
    cmds.move(0, 4, 0, b)
    c = cmds.circle(nr=(0, 1, 0), r=3, n="c2")[0]
    cmds.move(0, 8, 0, c)
    out = cmds.loft(a, b, c, u=True, d=3, ss=1)
    assert out == ["loftedSurface1", "loft1"]
    assert cmds.getAttr(out[0] + ".spansUV")[0] == (2, 8)          # U across the curves, V along them
    assert cmds.getAttr(out[0] + ".formV") == 2
    srf = cmds.loft(a, b, rsn=True)[0]
    assert cmds.getAttr(srf + ".spansUV")[0] == (8, 1)             # -rsn 1: swapped
    _new()
    prof = cmds.curve(d=3, p=[(1, 0, 0), (3, 1, 0), (2, 3, 0), (3, 5, 0), (1, 6, 0)], n="profile")
    srf = cmds.revolve(prof, ssw=0, esw=180, s=4, ax=(0, 1, 0))[0]
    assert cmds.getAttr(srf + ".spansUV")[0] == (2, 4)
    assert cmds.getAttr(srf + ".degreeUV")[0] == (3, 3)
    _new()
    ball = cmds.sphere(r=2, n="ball")[0]
    _close(cmds.pointOnSurface(ball, u=0.3, v=0.6, p=True), (-1.9432863632885145, -0.20871931040061698,
                                                              -0.409484149468333))
    _close(cmds.pointOnSurface(ball, u=0.3, v=0.6, nn=True), (-0.9712303992148104, -0.10765778010447924,
                                                               -0.2124177817980779))
    pl = cmds.nurbsPlane(ax=(0, 1, 0), w=4, u=3, v=2, n="pl")[0]
    assert cmds.getAttr(pl + ".minMaxRangeU")[0] == (0.0, 1.0)
    cmds.reverseSurface(pl, d=3, rpo=True)
    assert cmds.getAttr(pl + ".spansUV")[0] == (2, 3)


def test_surface_cv_move_and_point_position():
    _new()
    pl = cmds.nurbsPlane(ax=(0, 1, 0), w=6, u=3, v=3, n="pl")[0]
    before = cmds.pointPosition(pl + ".cv[1][1]")
    cmds.move(0, 2, 0, pl + ".cv[1][1]", r=True)
    after = cmds.pointPosition(pl + ".cv[1][1]")
    _close(after, (before[0], before[1] + 2, before[2]))
    assert cmds.getAttr(pl + ".spansUV")[0] == (3, 3)
    crv = cmds.curve(d=3, p=P5, n="crv")
    cmds.move(0, 1, 0, crv + ".cv[2]", r=True)
    _close(cmds.pointPosition(crv + ".cv[2]"), (4, 0, 0))


def test_extend_close_preserve_and_general_tessellation_order():
    # Maya's extend: knot at 10 % of both joint spans, joint knot removed twice (left solution kept); circular = an
    # exact rational arc. Close -ps 1: knots run on 0.05 past both ends, CVs = the original pieces' polar forms.
    _new()
    crv = cmds.curve(d=3, p=P5, n="crv")
    cmds.extendCurve(crv, d=2, em=0, et=0, s=1, rpo=True)
    for got, want in zip(_cvs(crv), [(-1.1094, -1.664101, 0), (-0.77658, -1.16487, 0), (-0.40678, -0.61017, 0),
                                     (-0.01849, -0.027735, 0), (2.1, 2.8, 0), (4.1, -0.85, 0), (6, 2, 0), (8, 0, 0)]):
        _close(got, want, 1e-4)
    _new()
    crv = cmds.curve(d=3, p=P5, n="crv")
    cmds.extendCurve(crv, d=1, et=1, s=0, rpo=True)
    assert cmds.getAttr(crv + ".spans") == 5
    for got, want in zip(_cvs(crv)[4:], [(7.99, 0.035, 0), (8.257707, -0.261179, 0), (8.473736, -0.515395, 0),
                                         (8.652563, -0.756541, 0)]):
        _close(got, want, 1e-4)
    _new()
    crv = cmds.curve(d=3, p=P5, n="crv")
    cmds.closeCurve(crv, ch=True, ps=1, rpo=True, bb=0.5, bki=False, p=0.1)
    assert cmds.getAttr(crv + ".form") == 2 and cmds.getAttr(crv + ".spans") == 5
    for got, want in zip(_cvs(crv), [(-0.305, -0.475, 0), (1.95, 3.1, 0), (4, -1, 0), (6.05, 2.075, 0),
                                     (8.305, -0.3175, 0)]):
        _close(got, want, 1e-4)
    # nurbsToPoly General on an open surface: Maya's recursive split order (vertices / faces), parity row 675
    _new()
    pl = cmds.nurbsPlane(ax=(0, 1, 0), w=4, u=2, v=2, n="pl")[0]
    poly = cmds.nurbsToPoly(pl, f=2, pt=1, un=6, vn=6, ut=3, vt=3)[0]
    assert cmds.polyEvaluate(poly, v=True, f=True) == {"vertex": 169, "face": 144}
    for i, want in ((4, (2, 0, 0)), (7, (0, 0, 0)), (8, (0, 0, 1)), (18, (-5 / 3, 0, 1)), (19, (-2, 0, 4 / 3))):
        _close(cmds.pointPosition(f"{poly}.vtx[{i}]"), want, 1e-4)
