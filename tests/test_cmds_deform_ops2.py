"""maya.cmds look-alike, deformer parity (command_line/cmds_deform_ops2.py): deltaMush / tension / softMod /
proximityWrap / wire / sculpt commands, deformer node attributes in getAttr / setAttr, ``ls -type`` and nodeType on
deformer nodes, the Channel Box INPUTS (listHistory) order newest first with the blendShape node and its targets'
history, Maya's wrap base and nonlinear handle shape."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
rmb_nodes = import_module(kit.MODULE + ".marking.rmb_nodes")


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _inputs(name):
    return [n[0] for n in rmb_nodes.input_nodes(bpy.data.objects[name])]


def _close(a, b, tol=1e-4):
    return all(abs(x - y) < tol for x, y in zip(a, b)), (a, b)


def test_delta_mush_tension_nodes_attrs_and_history():
    _new()
    p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="sheet")[0]
    cl, clh = cmds.cluster(p + ".vtx[12]", n="c1")
    cmds.move(0, 1, 0, clh, r=True)
    dm = cmds.deltaMush(p, smoothingIterations=20)[0]
    assert dm == "deltaMush1" and cmds.ls(sl=True) == ["deltaMush1"]           # Maya selects the node
    assert cmds.getAttr(dm + ".smoothingIterations") == 20
    assert cmds.getAttr(dm + ".smoothingStep") == 0.5
    assert cmds.getAttr(dm + ".inwardConstraint") == 0.0                       # kept beside the modifier
    cmds.setAttr(dm + ".inwardConstraint", 0.4)
    assert abs(cmds.getAttr(dm + ".inwardConstraint") - 0.4) < 1e-6
    assert cmds.nodeType(dm) == "deltaMush"
    t = cmds.tension(p)[0]
    assert t == "tension1" and cmds.getAttr(t + ".smoothingStep") == 1.0      # Maya's default step
    cmds.setAttr(t + ".squashConstraint", 0.5)
    assert abs(cmds.getAttr(t + ".squashConstraint") - 0.5) < 1e-6
    # history newest first, like Maya's listHistory
    assert cmds.ls(cmds.listHistory(p), type="geometryFilter") == ["tension1", "deltaMush1", "c1"]
    assert _inputs("sheet")[:3] == ["tension1", "deltaMush1", "c1"]
    assert [len(cmds.ls(type=k)) for k in ("cluster", "deltaMush", "tension", "softMod")] == [1, 1, 1, 0]


def test_soft_mod_pivot_at_falloff_centre():
    _new()
    p = cmds.polyPlane(w=6, h=6, sx=12, sy=12, n="sheet")[0]
    sm, smh = cmds.softMod(p, falloffRadius=1.5, falloffCenter=(2, 0, 0))
    assert (sm, smh) == ("softMod1", "softMod1Handle") and cmds.ls(sl=True) == [smh]
    assert cmds.getAttr(smh + ".rotateOrder") == 0                              # Maya xyz
    assert _close(cmds.xform(smh, q=True, ws=True, rp=True), (2, 0, 0))[0]
    assert abs(cmds.getAttr(sm + ".falloffRadius") - 1.5) < 1e-6
    assert cmds.getAttr(sm + ".falloffMode") == 0 and cmds.getAttr(sm + ".falloffAroundSelection") is False
    n = len(bpy.data.objects[p].data.vertices)
    pts = [cmds.pointPosition(f"{p}.vtx[{i}]", world=True) for i in range(n)]
    vi = min(range(n), key=lambda i: sum((a - b) ** 2 for a, b in zip(pts[i], (2, 0, 0))))
    cmds.setAttr(smh + ".translate", 0, 0.5, 0)
    cmds.setAttr(smh + ".rotate", 0, 0, 20)
    # the point at the falloff centre turns about the pivot (stays) and moves by the translate, like Maya
    ok, why = _close(cmds.pointPosition(f"{p}.vtx[{vi}]", world=True), (2, 0.5, 0), 1e-3)
    assert ok, why
    ok, why = _close(cmds.xform(smh, q=True, ws=True, t=True), (0.1206, -0.184, 0), 1e-3)   # Maya's worldMatrix
    assert ok, why


def test_proximity_wrap_waits_for_its_driver():
    _new()
    driven = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n="driven")[0]
    drv = cmds.polyPlane(w=2.2, h=2.2, sx=1, sy=1, n="driver")[0]
    pw = cmds.proximityWrap(driven)[0]
    assert pw == "proximityWrap1" and cmds.nodeType(pw) == "proximityWrap"
    cmds.proximityWrap(pw, edit=True, addDrivers=cmds.listRelatives(drv, shapes=True))
    assert cmds.ls(sl=True) == ["driver"]
    assert bpy.data.objects["driven"].modifiers.get(pw) is not None
    assert cmds.ls(type="proximityWrap") == [pw]
    assert _inputs("driven") == ["proximityWrap1", "polyPlane1", "polyPlane2"]   # the driver's history too


def test_wire_moves_with_curve_cvs():
    _new()
    p = cmds.polyPlane(w=4, h=4, sx=8, sy=8, n="p")[0]
    crv = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="wire_crv")
    w = cmds.wire(p, wire=crv, dropoffDistance=(0, 2))[0]
    assert w == "wire1" and cmds.ls(sl=True) == [crv]
    base = bpy.data.objects["wire_crvBaseWire"]
    assert base.hide_viewport and cmds.getAttr(base.name + ".rotateOrder") == 0
    cmds.move(0, 1, 0, crv + ".cv[1:2]", r=True)
    ok, why = _close(cmds.pointPosition(p + ".vtx[40]", world=True), (0, 0.75, 0), 1e-3)   # Maya's value
    assert ok, why


def test_sculpt_returns_maya_nodes():
    _new()
    s = cmds.polySphere(r=1, sx=12, sy=8, n="s")[0]
    out = cmds.sculpt(s)
    assert out == ["sculpt1", "sculptor1", "sculpt1StretchOrigin"] and cmds.ls(sl=True) == ["sculptor1"]
    assert cmds.nodeType("sphereShape1") == "implicitSphere"      # Maya names the sculptor's shape sphereShape1
    assert cmds.nodeType("sculpt1StretchOriginShape") == "locator"
    assert abs(cmds.getAttr("sculpt1.maximumDisplacement") - 1.0) < 1e-6     # the command's default (Maya 2027)


def test_blend_shape_and_nonlinear_handle_in_history():
    _new()
    base = cmds.polyCube(n="base")[0]
    full = cmds.polyCube(n="full")[0]
    mid = cmds.polyCube(n="mid")[0]
    bs = cmds.blendShape(full, base, n="bs")[0]
    cmds.blendShape(bs, e=True, inBetween=True, target=(base, 0, mid, 0.5))
    # Maya: the blendShape node, the base's history, then the targets' (in-between first)
    assert _inputs("base") == ["bs", "polyCube1", "polyCube3", "polyCube2"]
    c = cmds.polyCylinder(n="tube")[0]
    _bend, bh = cmds.nonLinear(c, type="bend", curvature=60)
    assert cmds.listRelatives(bh, shapes=True) == ["bend1HandleShape"]
    assert cmds.nodeType("bend1HandleShape") == "deformBend"


def test_wrap_makes_maya_driver_base():
    _new()
    drv_geo = cmds.polyCube(w=1, h=1, d=1, sx=2, sy=2, sz=2, n="driven")[0]
    drv = cmds.polyCube(w=1.2, h=1.2, d=1.2, n="driver")[0]
    cmds.select(drv_geo, drv)
    deformers = import_module(kit.MODULE + ".operators.deformers")
    deformers.create(bpy.context, 'WRAP')
    base = bpy.data.objects["driverBase"]
    assert base.data.name == "driverBaseShape" and base.hide_viewport and len(base.data.vertices) == 8
    assert cmds.ls(type="wrap") == ["wrap1"]
    assert _inputs("driven") == ["wrap1", "polyCube1", "polyCube2"]
    assert _inputs("driverBase") == []
