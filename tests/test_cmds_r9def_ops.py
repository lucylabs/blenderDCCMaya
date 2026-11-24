"""Maya parity round 9 (deformer edits, parity scenarios 1629-1705): wire -q / -e -wire, Add / Remove / Reset Wire,
Wire Dropoff Locator, Add / Remove Wrap Influence, performMaxInfluences, skinCluster -moveJointsMode, Morph,
CreatePoseInterpolator, CurveWarp. Values from Maya 2027.3."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
r9 = import_module(kit.MODULE + ".command_line.cmds_r9def_ops")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _wired():
    p = cmds.polyPlane(w=4, h=4, sx=8, sy=8, n="p")[0]
    c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
    c2 = cmds.curve(p=[(-2, 0, 1.5), (-0.7, 0, 1.5), (0.7, 0, 1.5), (2, 0, 1.5)], degree=3, n="c2")
    w = cmds.wire(p, wire=c1, dropoffDistance=(0, 1))[0]
    return p, c1, c2, w


def _y(p, i):
    return cmds.pointPosition("%s.vtx[%d]" % (p, i), world=True)[1]


def test_base_wire_shape_name():
    assert r9.base_shape_name("c1", "curveShape1") == "c1BaseWireurveShape"       # parity 1633
    assert r9.base_shape_name("curve1", "curveShape1") == "curve1BaseWireShape"
    assert r9.base_shape_name("wire_crv", "curveShape1") == "curveShape1"          # parity 472


def test_wire_add_query_remove():
    _new()
    p, c1, c2, w = _wired()
    assert cmds.wire(w, q=True, wire=True) == ["curveShape1"]
    cmds.select(c2, p)
    cmds.AddWire()
    assert cmds.ls(sl=True) == ["c2", "p"]
    assert cmds.wire(w, q=True, wire=True) == ["curveShape1", "curveShape2"]      # parity 1633
    cmds.move(0, 1, 0, c1 + ".cv[1:2]", c2 + ".cv[1:2]", r=True)
    assert abs(_y(p, 40) - 0.75) < 1e-3 and abs(_y(p, 4) - 0.5625) < 1e-3
    cmds.select(c2)
    cmds.RemoveWire()
    assert cmds.wire(w, q=True, wire=True) == ["curveShape1"]                      # parity 1634
    assert not cmds.objExists("c2BaseWire")
    assert abs(_y(p, 4)) < 1e-3


def test_wire_edit_add_and_reset():
    _new()
    p, c1, c2, w = _wired()
    cmds.wire(w, e=True, wire=c2)
    assert cmds.wire(w, q=True, wire=True) == ["curveShape1", "curveShape2"]
    cmds.move(0, 1, 0, c1 + ".cv[1:2]", r=True)
    assert abs(_y(p, 40) - 0.75) < 1e-3
    cmds.select(c1)
    cmds.ResetWire()
    assert abs(_y(p, 40)) < 1e-3                                                   # parity 1635
    assert cmds.ls(sl=True) == ["c1"]


def test_wire_dropoff_locator():
    _new()
    p, c1, _c2, _w = _wired()
    cmds.select(c1 + ".u[0.5]")
    cmds.WireDropoffLocator()
    assert cmds.ls(type="dropoffLocator") == ["curveShape1->locatorShape1"]       # parity 1636
    assert cmds.listRelatives(c1, children=True) == ["curveShape1"]
    assert [o.name for o in bpy.context.selected_objects] == ["locator1"]


def test_wrap_add_remove_influence():
    _new()
    drv_geo = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n="driven")[0]
    drv = cmds.polyPlane(w=2.2, h=2.2, sx=1, sy=1, n="driver")[0]
    drv2 = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n="driver2")[0]
    cmds.move(0, 0.1, 0, drv2)
    cmds.select(drv_geo, drv)
    bpy.context.view_layer.objects.active = bpy.data.objects[drv]
    from importlib import import_module as im
    im(kit.MODULE + ".operators.deformers").create(bpy.context, 'WRAP')
    cmds.select(drv_geo, drv2)
    cmds.AddWrapInfluence()
    assert cmds.ls(sl=True) == ["driven"] and cmds.objExists("driver2Base")      # parity 1637
    cmds.select(drv_geo, drv2)
    cmds.RemoveWrapInfluence()
    assert not cmds.objExists("driver2Base")                                       # parity 1638
    cmds.move(0, 1, 0, drv2 + ".vtx[0]", r=True)
    assert abs(_y(drv_geo, 6)) < 1e-3


def _skinned():
    cmds.select(clear=True)
    js = [cmds.joint(n="j%d" % (i + 1), p=(0, 2 * i, 0)) for i in range(4)]
    m = cmds.polyCylinder(n="arm", h=6, sy=6, sx=6)[0]
    cmds.move(0, 3, 0, m)
    sk = cmds.skinCluster(*(js + [m]), n="sk", maximumInfluences=4, dropoffRate=4, toSelectedBones=True)[0]
    return js, m, sk


def test_set_max_influences_and_move_joints_mode():
    _new()
    js, m, sk = _skinned()
    cmds.select(m)
    cmds.performMaxInfluences(0)
    assert cmds.skinCluster(sk, q=True, maximumInfluences=True) == 5                # parity 1666
    cmds.skinCluster(sk, e=True, moveJointsMode=True)
    cmds.move(1, 0, 0, js[2], r=True, ws=True)
    cmds.skinCluster(sk, e=True, moveJointsMode=False)
    assert abs(cmds.getAttr(js[2] + ".translateX") - 1) < 1e-6
    p = cmds.pointPosition(m + ".vtx[36]", world=True)
    assert abs(p[0] - 0.5) < 1e-3 and abs(p[1] - 6) < 1e-3                        # the mesh stayed
    cmds.rotate(0, 0, 20, js[1])
    p = cmds.pointPosition(m + ".vtx[36]", world=True)
    assert abs(p[0] + 0.8959) < 1e-3 and abs(p[1] - 5.9299) < 1e-3                # parity 1667


def test_morph_pose_interpolator_curve_warp():
    _new()
    base = cmds.polyCube(n="base")[0]
    t = cmds.polyCube(n="tgt")[0]
    cmds.move(0, 0.5, 0, t + ".vtx[2:3]", r=True)
    cmds.move(3, 0, 0, t)
    cmds.select(t, base)
    cmds.Morph()
    assert cmds.ls(type="morph") == ["morph1"]
    assert cmds.ls(sl=True) == ["tgt", "base", "morph1"]                          # parity 1705
    assert abs(cmds.pointPosition(t + ".vtx[2]", world=True)[1] - 0.5) < 1e-4
    cmds.select(clear=True)
    cmds.joint(n="ja", p=(0, 0, 0))
    jb = cmds.joint(n="jb", p=(0, 2, 0))
    cmds.select(jb)
    cmds.CreatePoseInterpolator()
    assert cmds.ls(type="poseInterpolator") == ["jb_poseInterpolatorShape"]       # parity 1640
    m = cmds.polyCylinder(n="tube", h=6, sy=6, r=0.5)[0]
    crv = cmds.curve(n="path", d=3, p=[(-3, 0, 0), (-1, 1, 0), (1, 1, 0), (3, 0, 0)])
    cmds.select(m, crv)
    cmds.CurveWarp()
    assert cmds.ls(type="curveWarp") == ["curveWarp1"]                            # parity 1704


def test_blend_shape_add_keeps_selection():
    _new()
    base = cmds.polyCube(n="base")[0]
    t1 = cmds.duplicate(base, n="t1")[0]
    t2 = cmds.duplicate(base, n="t2")[0]
    bs = cmds.blendShape(t1, base, n="bs")[0]
    cmds.select(t1)
    cmds.blendShape(bs, e=True, t=(base, 1, t2, 1.0))
    assert cmds.ls(sl=True) == ["t1"]                                              # parity 1629
