"""maya.cmds look-alike: multi-target constraint nodes (one node, weights W0 / W1 keyable, Maya's weighted average,
interpType Average = normalised weighted quaternion sum, Maintain Offset per target), geometry / normal / tangent
constraints (command_line/cmds_constraints.py, cmds_rig_ops2.py). The expected values are Maya 2027's (parity goldens
242, 243, 600-610)."""

from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-3):
    a, b = list(a), list(b)
    assert len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b)), (a, b)


def test_parent_two_targets_one_node():
    _new()
    a = cmds.spaceLocator(n="tgtA")[0]
    b = cmds.spaceLocator(n="tgtB")[0]
    cmds.move(-2, 0, 0, a)
    cmds.move(6, 0, 2, b)
    c = cmds.polyCube(n="box")[0]
    con = cmds.parentConstraint(a, b, c)[0]
    assert con == "box_parentConstraint1"
    assert cmds.ls(type="parentConstraint") == [con]
    _close(cmds.xform(c, q=True, ws=True, t=True), (2, 0, 1))
    aliases = cmds.parentConstraint(con, q=True, weightAliasList=True)
    assert aliases == ["tgtAW0", "tgtBW1"]
    assert cmds.parentConstraint(con, q=True, targetList=True) == ["tgtA", "tgtB"]
    cmds.parentConstraint(a, c, edit=True, weight=0)
    assert [cmds.getAttr(con + "." + w) for w in aliases] == [0.0, 1.0]
    _close(cmds.xform(c, q=True, ws=True, t=True), (6, 0, 2))
    cmds.setAttr(con + ".tgtAW0", 1)
    _close(cmds.xform(c, q=True, ws=True, t=True), (2, 0, 1))
    assert cmds.getAttr(con + ".interpType") == 1


def test_weighted_rotation_average_and_added_target():
    _new()
    a = cmds.spaceLocator(n="a")[0]
    b = cmds.spaceLocator(n="b")[0]
    cmds.rotate(0, 80, 0, b)
    cube = cmds.polyCube()[0]
    cmds.orientConstraint(a, cube, weight=1)
    con = cmds.orientConstraint(b, cube, weight=3)[0]
    assert cmds.ls(type="orientConstraint") == [con]
    assert cmds.orientConstraint(con, q=True, weight=True) == [1.0, 3.0]
    _close(cmds.xform(cube, q=True, ws=True, ro=True), (0, 60.6282, 0))      # Maya: not the linear 60


def test_scale_geometric_mean_and_remove():
    _new()
    a = cmds.spaceLocator(n="a")[0]
    b = cmds.spaceLocator(n="b")[0]
    cmds.scale(2, 2, 2, a)
    cmds.scale(4, 1, 4, b)
    cube = cmds.polyCube()[0]
    con = cmds.scaleConstraint(a, b, cube)[0]
    _close(cmds.getAttr(cube + ".scale")[0], (2.8284, 1.4142, 2.8284))
    cmds.scaleConstraint(a, cube, rm=True)
    assert cmds.scaleConstraint(con, q=True, targetList=True) == ["b"]
    _close(cmds.getAttr(cube + ".scale")[0], (4, 1, 4))


def test_keyed_weights_space_switch():
    _new()
    a = cmds.spaceLocator(n="tgtA")[0]
    b = cmds.spaceLocator(n="tgtB")[0]
    cmds.move(10, 0, 0, b)
    c = cmds.polyCube(n="box")[0]
    con = cmds.pointConstraint(a, b, c)[0]
    wa, wb = cmds.pointConstraint(con, q=True, weightAliasList=True)
    cmds.setKeyframe(con, attribute=wa, t=1, v=1)
    cmds.setKeyframe(con, attribute=wa, t=10, v=0)
    cmds.setKeyframe(con, attribute=wb, t=1, v=0)
    cmds.setKeyframe(con, attribute=wb, t=10, v=1)
    cmds.currentTime(1)
    _close(cmds.xform(c, q=True, ws=True, t=True), (0, 0, 0))
    cmds.currentTime(10)
    _close(cmds.xform(c, q=True, ws=True, t=True), (10, 0, 0))
    cmds.currentTime(4)
    x = cmds.xform(c, q=True, ws=True, t=True)[0]
    assert 0.5 < x < 9.5


def test_geometry_and_tangent_constraints():
    _new()
    s = cmds.polySphere(r=2, sx=24, sy=16, n="ball")[0]
    loc = cmds.spaceLocator(n="stick")[0]
    cmds.move(4, 0, 0, loc)
    con = cmds.geometryConstraint(s, loc)[0]
    assert con == "stick_geometryConstraint1" and cmds.nodeType(con) == "geometryConstraint"
    assert cmds.ls(type="geometryConstraint") == [con]
    t = cmds.getAttr(loc + ".translate")[0]
    assert abs(t[0] - 2.0) < 0.05 and abs(t[1]) < 1e-3 and abs(t[2]) < 1e-3
    crv = cmds.curve(d=3, p=[(0, 0, 0), (3, 0, 2), (6, 0, -2), (9, 0, 0)], n="path")
    cube = cmds.polyCube(n="rider")[0]
    cmds.move(4.5, 0, 0, cube)
    n = cmds.tangentConstraint(crv, cube, aimVector=(1, 0, 0), upVector=(0, 1, 0))[0]
    assert n == "rider_tangentConstraint1"
    assert cmds.tangentConstraint(n, q=True, targetList=True) == ["path"]
    # the helper empty is not a scene object (Maya: one constraint node, no extra transform)
    assert not any(o.name.endswith("Aim") for o in bpy.context.scene.objects)
    assert abs(cmds.xform(cube, q=True, ws=True, ro=True)[1]) > 1.0
