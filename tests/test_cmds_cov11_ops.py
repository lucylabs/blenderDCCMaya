"""Parity coverage batch 11 (parity scenarios 1600-1729): blendShape -e -rm, combinationShape, lattice -e
-latticeReset / -removeTweaks, MakeShadowLinks, ToggleJointLabels, OptimizeScene. Values from Maya 2027.3."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _blend():
    base = cmds.polyCube(n="base")[0]
    ts = []
    for i, (x, y) in enumerate(((0, 0.5), (0.5, 0), (0.3, 0.3))):
        t = cmds.duplicate(base, n="t%d" % i)[0]
        cmds.move(x, y, 0, t + ".vtx[3]", r=True)
        cmds.move(3 * (i + 1), 0, 0, t)
        ts.append(t)
    return base, ts


def test_blend_shape_remove_target():
    _new()
    base, ts = _blend()
    bs = cmds.blendShape(ts[0], base, n="bs")[0]
    cmds.blendShape(bs, e=True, t=(base, 1, ts[1], 1.0))
    assert cmds.blendShape(bs, q=True, t=True) == ["t0", "t1"]
    cmds.blendShape(bs, e=True, rm=True, t=(base, 1, ts[1], 1.0))
    assert cmds.blendShape(bs, q=True, t=True) == ["t0"]                   # Maya 2027.3 (parity row 1630)


def test_combination_shape_is_the_product():
    _new()
    base, ts = _blend()
    bs = cmds.blendShape(ts, base, n="bs")[0]
    assert cmds.combinationShape(blendShape=bs, combinationTargetIndex=2, driverTargetIndex=[0, 1]) is None
    cmds.setAttr(bs + ".weight[0]", 1)
    cmds.setAttr(bs + ".weight[1]", 0.5)
    bpy.context.view_layer.update()
    assert abs(cmds.getAttr(bs + ".weight[2]") - 0.5) < 1e-6             # parity row 1670


def test_lattice_reset_puts_points_back():
    _new()
    s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
    ffd, lat, _base = cmds.lattice(s, divisions=(2, 3, 2), objectCentered=True, n="ffd")
    cmds.move(0, 0.6, 0, lat + ".pt[0:1][2][0:1]", r=True)
    pts = bpy.data.objects[lat].data.points
    assert any((p.co_deform - p.co).length > 1e-6 for p in pts)
    cmds.lattice(ffd, e=True, latticeReset=True)
    assert all((p.co_deform - p.co).length < 1e-9 for p in pts)          # parity rows 1631 / 1632


def test_make_shadow_links_and_joint_labels_and_optimize():
    _new()
    b = cmds.polySphere(n="ballB")[0]
    lamp = cmds.pointLight(n="lamp1")
    cmds.lightlink(b=True, shadow=True, light=lamp, object=b)
    assert b not in (cmds.lightlink(q=True, shadow=True, light=lamp) or [])
    cmds.select(lamp, b)
    cmds.MakeShadowLinks()
    assert b in cmds.lightlink(q=True, shadow=True, light=lamp)            # parity row 1678
    cmds.select(clear=True)
    ja = cmds.joint(n="ja", p=(0, 0, 0))
    jb = cmds.joint(n="jb", p=(0, 2, 0))
    cmds.select(ja)
    cmds.ToggleJointLabels()
    assert cmds.getAttr(ja + ".drawLabel") and cmds.getAttr(jb + ".drawLabel")   # parity row 1627
    g1 = cmds.group(empty=True, n="emptyGrp")
    g2 = cmds.group(empty=True, n="emptyGrp2")
    cmds.parent(g2, g1)
    cmds.shadingNode("lambert", asShader=True, n="unusedMat")
    cmds.OptimizeScene()
    assert not cmds.objExists("emptyGrp") and not cmds.objExists("emptyGrp2")
    assert "unusedMat" not in (cmds.ls(materials=True) or [])               # parity row 1682
    assert cmds.objExists("ballB")
