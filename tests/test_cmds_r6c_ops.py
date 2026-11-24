"""maya.cmds look-alike, parity round 6 (command_line/cmds_r6c_ops.py and small fixes): fitBspline, alignCurve,
LockCurveLength with a move command, polyLayoutUV along U stretched, sets -q -text, curve -bezier's name and move -a
of a group turned about its pivot. The expected values are Maya 2027's (parity goldens 301, 338, 911, 914, 1012,
1016, 1147)."""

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


def test_fit_bspline_and_align():
    _new()
    crv = cmds.curve(n="crv", d=1, p=[(0, 0, 0), (2, 2, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)])
    assert cmds.fitBspline(crv, ch=True, tolerance=0.01) == ["fitBsplineCurve1", "fitBspline1"]
    assert cmds.getAttr("fitBsplineCurve1.spans") == 4
    _close(cmds.pointPosition("fitBsplineCurve1.cv[3]"), (4, -3.6485, 0))
    assert cmds.ls(sl=True) == ["fitBsplineCurve1"]
    _new()
    a = cmds.curve(n="crvA", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
    b = cmds.curve(n="crvB", d=3, p=[(5, 2, 0), (6, 1, 0), (7, 2, 0), (8, 0, 0)])
    assert cmds.alignCurve(a, b, ch=True, replaceOriginal=True) == ["crvA", "crvB", "alignCurve1"]
    _close(cmds.pointPosition("crvA.cv[2]"), (4, 3, 0))
    _close(cmds.pointPosition("crvA.cv[3]"), (5, 2, 0))
    assert cmds.ls(sl=True) == ["crvB"]


def test_lock_length_move_command():
    _new()
    crv = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (2, 2, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)])
    cmds.select(crv)
    cmds.LockCurveLength()
    cmds.move(0, 3, 0, crv + ".cv[4]", relative=True)
    # Maya: a move command isn't held by lockLength (the manipulator is)
    _close(cmds.pointPosition(crv + ".cv[0]"), (0, 0, 0))
    _close(cmds.pointPosition(crv + ".cv[4]"), (8, 3, 0))
    cmds.UnlockCurveLength()


def test_layout_along_u_stretched():
    _new()
    cyl = cmds.polyCylinder(sx=6, sy=1)[0]
    cmds.polyLayoutUV(cyl + ".f[*]", layout=1, scale=2, separate=2, percentageSpace=2)
    uvs = [cmds.polyEditUV(cyl + ".map[%d]" % i, q=True) for i in range(cmds.polyEvaluate(cyl, uv=True))]
    us = [p[0] for p in uvs]
    vs = [p[1] for p in uvs]
    _close((min(us), max(us), min(vs), max(vs)), (0, 1, 0, 1))
    _close(cmds.polyEditUV(cyl + ".map[1]", q=True), (1 / 18, 0))


def test_small_fixes():
    _new()
    a = cmds.polyCube(n="boxA")[0]
    cmds.select(a)
    s = cmds.sets(text="gCharacterSet", n="quick")
    assert cmds.sets(s, q=True, text=True) == "gCharacterSet"
    assert cmds.curve(bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0)]) == "bezier1"
    _new()
    cyl = cmds.polyCylinder(r=0.5, h=2, sx=8)[0]
    cmds.move(0, 1, 0, cyl)
    grp = cmds.group(cyl, n="innerGrp")
    cmds.rotate(0, 0, 30, grp)
    cmds.move(2, 0, 0, grp)
    _close(cmds.getAttr(grp + ".translate")[0], (2, 0, 0))
