"""Parity round 12a: option variants of batch 13 (parentConstraint skips with Maintain Offset, point offset with two
targets, aim objectrotation up, geometry + tangent constraint on a curve, polySplitRing on one edge, poke / chip-off
-localTranslateZ, merge with no face left, sequential collapse, triangle Add Divisions, soften normals, SC handle).
Values from Maya 2027.3 (parity 2078-2142)."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _close(a, b, tol=1e-3):
    return all(abs(x - y) < tol for x, y in zip(a, b))


def bpy_object(name):
    import bpy
    return bpy.data.objects[name]


def _targets():
    a = cmds.polyCube(n="a")[0]
    t1 = cmds.spaceLocator(n="t1")[0]
    t2 = cmds.spaceLocator(n="t2")[0]
    cmds.move(2, 3, 1, t1)
    cmds.move(-1, 0, 4, t2)
    cmds.rotate(20, 40, 0, t1)
    return a, t1, t2


def test_parent_constraint_skip_rotate_maintain_offset():
    _new()
    a, t1, _t2 = _targets()
    cmds.move(1, 0, 0, a)
    node = cmds.parentConstraint(t1, a, mo=True, skipRotate=["x", "y"])[0]
    cmds.move(3, 3, 1, t1)
    cmds.rotate(30, 60, 45, t1)
    assert _close(cmds.xform(a, q=True, ws=True, t=True), (3.7039, -0.1283, 0.1526))
    assert _close(cmds.xform(a, q=True, ws=True, ro=True), (0.0, 0.0, 38.1651))
    cmds.delete(node)
    assert not [c for c in bpy_object(a).constraints]


def test_point_constraint_offset_two_targets():
    _new()
    a, t1, t2 = _targets()
    cmds.pointConstraint(t1, t2, a, offset=(1, 0, 0))
    cmds.pointConstraint(t2, a, e=True, weight=0.25)
    got = cmds.xform(a, q=True, ws=True, t=True)
    assert _close(got, (2.4, 2.4, 1.6)), got


def test_aim_object_rotation_up():
    _new()
    a, t1, t2 = _targets()
    cmds.rotate(0, 0, 30, t2)
    cmds.aimConstraint(t1, a, aimVector=(0, 1, 0), upVector=(1, 0, 0), worldUpType="objectrotation",
                       worldUpVector=(0, 1, 0), worldUpObject=t2)
    assert _close(cmds.xform(a, q=True, ws=True, ro=True), (164.3704, 7.2525, 144.2872))


def test_geometry_and_tangent_constraint_on_a_curve():
    _new()
    a = cmds.polyCube(n="a", w=0.2, h=0.2, d=0.2)[0]
    c = cmds.curve(p=[(0, 0, 0), (2, 0, 2), (4, 0, 0), (6, 0, 2)], n="crv")
    cmds.move(2, 0, 1, a)
    cmds.geometryConstraint(c, a)
    cmds.tangentConstraint(c, a, aimVector=(0, 1, 0), upVector=(1, 0, 0))
    assert _close(cmds.xform(a, q=True, ws=True, t=True), (2.004, 0, 0.9634))
    assert _close(cmds.xform(a, q=True, ws=True, ro=True), (173.7104, 0, 90), 0.05)


def test_split_ring_one_edge_changes_nothing():
    _new()
    b = cmds.polyCube(n="box")[0]
    out = cmds.polySplitRing(b + ".e[0]", splitType=2, divisions=3)
    assert out == ["polySplitRing1"]
    assert cmds.polyEvaluate(b, v=True) == 8


def test_poke_and_chip_off_local_translate_z():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.polyPoke(b + ".f[1]", localTranslateZ=0.5)
    assert _close(cmds.pointPosition(b + ".vtx[8]"), (0, 1, 0))
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.polyChipOff(b + ".f[1]", b + ".f[2]", duplicate=False, keepFacesTogether=True, localTranslateZ=0.3)
    assert _close(cmds.pointPosition(b + ".vtx[10]"), (0.5, 0.65, -0.65))


def test_merge_with_no_face_left_and_sequential_collapse():
    _new()
    p = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n="pl")[0]
    assert cmds.polyMergeVertex(p + ".vtx[0:24]", distance=0.6) == ["polyMergeVert1"]
    assert cmds.polyEvaluate(p, v=True) == 25
    _new()
    p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
    cmds.polyCollapseEdge(p + ".e[5]", p + ".e[14]")
    assert cmds.polyEvaluate(p, v=True) == 23
    assert _close(cmds.pointPosition(p + ".vtx[2]"), (0, 0, 0.75))


def test_add_divisions_triangles():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.polySubdivideFacet(b + ".f[1]", divisions=2, mode=1)
    assert cmds.polyEvaluate(b, v=True) == 13 and cmds.polyEvaluate(b, f=True) == 17
    assert _close(cmds.pointPosition(b + ".vtx[9]"), (0, 0.5, 0.3536))


def test_soften_writes_maya_normals():
    _new()
    b = cmds.polySphere(sx=8, sy=6, n="ball")[0]
    cmds.polySoftEdge(b, angle=30)
    me = bpy_object(b).data
    assert me.has_custom_normals


def test_sc_handle_starts_unturned():
    _new()
    cmds.select(clear=True)
    j1 = cmds.joint(p=(0, 0, 0), n="j1")
    cmds.joint(p=(0, 3, 1), n="j2")
    j3 = cmds.joint(p=(0, 6, 0), n="j3")
    h = cmds.ikHandle(sj=j1, ee=j3, solver="ikSCsolver", n="ik1")[0]
    assert _close(cmds.xform(h, q=True, ws=True, ro=True), (0, 0, 0))
    cmds.move(2, 4, 0, h)
    assert _close(cmds.xform("j2", q=True, ws=True, t=True), (1.2222, 1.8889, 2.2222))
