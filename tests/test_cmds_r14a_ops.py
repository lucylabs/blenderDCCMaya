"""Parity round 14a (Nucleus): nCloth input shape / Display Input Mesh / Delete History / Rest Shape / output space,
nConstraints and their members, Evaluate Nodes, Hide / Show dynamics, Volume Curve, Connect to Time, Barrier / Nail
constraint types, Goal, Springs, emitters. Values from Maya 2027.3 (parity 2400-2513)."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _cloth():
    _new()
    pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
    cmds.move(0, 2, 0, pl)
    cmds.select(pl)
    cmds.nClothCreate()
    return pl, cmds.ls(type="nCloth")[0]


def _round(vals):
    return [round(v, 4) + 0.0 for v in vals]


def _shapes(pl):
    return sorted((s, cmds.getAttr(s + ".intermediateObject")) for s in cmds.listRelatives(pl, shapes=True))


def test_ncloth_input_shape_and_display():
    pl, cs = _cloth()
    assert cs == "nClothShape1" and cmds.getAttr(cs + ".localSpaceOutput") is True
    assert _shapes(pl) == [("clothShape", True), ("outputCloth1", False)]
    assert cmds.nodeType("clothShape") == "mesh" and cmds.objExists("clothShape")
    cmds.select(pl)
    cmds.nClothDisplayInputMesh()
    assert _shapes(pl) == [("clothShape", False), ("outputCloth1", True)]
    hist = cmds.listHistory(pl, pruneDagObjects=True)
    assert "polyPlane1" in hist and "time1" not in hist, hist
    cmds.nClothDisplayCurrentMesh()
    assert _shapes(pl) == [("clothShape", True), ("outputCloth1", False)]


def test_ncloth_delete_history_keeps_cloth():
    pl, cs = _cloth()
    cmds.select(pl)
    cmds.nClothDeleteHistory()
    assert cmds.ls(type="nCloth") == ["nClothShape1"]
    assert "polyPlane1" not in (cmds.listHistory(pl) or [])


def test_ncloth_rest_shape():
    pl, cs = _cloth()
    cmds.select(pl)
    cmds.nClothRestToInput()
    assert cmds.listConnections(cs + ".restShapeMesh", source=True, destination=False, shapes=True) == ["clothShape"]
    cmds.nClothRestToInputStart()
    assert cmds.listConnections(cs + ".restShapeMesh", source=True, destination=False, shapes=True) is None
    r = cmds.polyPlane(n="restMesh", w=2, h=2, sx=4, sy=4)[0]
    cmds.select(r, pl)
    cmds.nClothRestToMesh()
    assert cmds.listConnections(cs + ".restShapeMesh", source=True, destination=False,
                                shapes=True) == ["restMeshShape"]


def test_ncloth_output_space():
    pl, cs = _cloth()
    cmds.select(pl)
    cmds.nClothLocalToWorld()
    assert cmds.getAttr(cs + ".localSpaceOutput") is False
    assert cmds.ls(sl=True) == ["outputCloth1"]
    assert cmds.listRelatives("outputCloth1", parent=True) == ["polySurface1"]
    assert _round(cmds.xform("polySurface1.vtx[0]", q=True, ws=True, t=True)) == [-1.0, 2.0, 1.0]
    assert _round(cmds.xform("polySurface1", q=True, ws=True, t=True)) == [0.0, 0.0, 0.0]
    assert round(cmds.getAttr(pl + ".translateY"), 4) == 2.0, cmds.getAttr(pl + ".translateY")
    cmds.select(pl)
    cmds.nClothWorldToLocal()
    assert cmds.getAttr(cs + ".localSpaceOutput") is True
    assert not cmds.objExists("polySurface1")
    assert cmds.listRelatives("outputCloth1", parent=True) == ["cloth"]


def test_nconstraint_component_members():
    pl, cs = _cloth()
    cmds.select(pl + ".vtx[0:4]")
    cmds.nConstraintComponent()
    assert cmds.ls(type="dynamicConstraint") == ["dynamicConstraintShape1"]
    assert cmds.getAttr("dynamicConstraintShape1.constraintMethod") == 1
    assert cmds.getAttr("dynamicConstraintShape1.connectionMethod") == 0
    cmds.select("dynamicConstraint1", pl + ".vtx[10:11]")
    cmds.nConstraintAddMembers()
    cmds.select("dynamicConstraint1", pl + ".vtx[0]")
    cmds.nConstraintRemoveMembers()
    cmds.select("dynamicConstraint1")
    cmds.nConstraintSelectMembers()
    assert cmds.ls(sl=True, flatten=True) == [f"cloth.vtx[{i}]" for i in range(1, 12)]
    cmds.select("dynamicConstraint1")
    cmds.dynamicConstraintRemove()
    assert cmds.ls(type="dynamicConstraint") == [] and cmds.ls(sl=True) == []


def test_nconstraint_kinds():
    pl, cs = _cloth()
    cmds.select(pl + ".vtx[0:4]")
    cmds.nConstraintTransform()
    assert _round(cmds.xform("dynamicConstraint1", q=True, ws=True, t=True)) == [0.0, 2.0, 1.0]
    b = cmds.polyCube(n="box")[0]
    cmds.select(pl + ".vtx[0:4]", b)
    cmds.nConstraintPointToSurface()
    assert cmds.ls(type="nRigid") == ["nRigidShape1"]
    cmds.select(pl)
    cmds.nConstraintWeldBorders()
    assert cmds.getAttr("dynamicConstraint3.constraintMethod") == 0
    assert cmds.getAttr("dynamicConstraint3.connectionMethod") == 1
    cmds.select(clear=True)
    cmds.SelectAllDynamicConstraints()
    assert cmds.ls(sl=True) == ["dynamicConstraint1", "dynamicConstraint2", "dynamicConstraint3"]
    cmds.DeleteAllDynamicConstraints()
    assert cmds.ls(type="dynamicConstraint") == []


def test_evaluate_nodes_and_hide_show():
    pl, cs = _cloth()
    cmds.doEnableNodeItems("false", "nCloth")
    assert cmds.getAttr(cs + ".isDynamic") is True and cmds.getAttr(cs + ".nodeState") == 1
    cmds.doEnableNodeItems("true", "nCloth")
    assert cmds.getAttr(cs + ".nodeState") == 0
    cmds.HideNCloths()
    assert not cmds.getAttr("nCloth1.visibility") and cmds.getAttr(pl + ".visibility")
    assert cmds.ls(sl=True) == []
    cmds.ShowNCloths()
    assert cmds.getAttr("nCloth1.visibility")


def test_fields_solvers():
    _new()
    c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 2, 0), (2, 0, 0), (3, 2, 0)])
    cmds.select(c)
    cmds.CreateCurveField()
    assert cmds.ls(type="volumeAxisField") == ["volumeAxisField1"] and cmds.ls(sl=True) == ["volumeAxisField1"]
    pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
    cmds.disconnectAttr("time1.outTime", "ptsShape.currentTime")
    assert cmds.listConnections("ptsShape.currentTime", source=True, destination=False) is None
    cmds.select(pt)
    cmds.ConnectToTime()
    assert cmds.listConnections("ptsShape.currentTime", source=True, destination=False) == ["time1"]
    cmds.particle(pt, e=True, order=1, attribute="position", vectorValue=(2, 3, 4))
    cmds.SaveInitialStateAll()
    assert [round(v, 4) for v in cmds.particle(pt, q=True, order=1, attribute="position")] == [2.0, 3.0, 4.0]
    for cmd, want in (("CreateNailConstraint", 2), ("CreateBarrierConstraint", 5)):
        b = cmds.polyCube()[0]
        cmds.rigidBody(b, active=True)
        cmds.select(b)
        getattr(cmds, cmd)()
        assert cmds.getAttr(cmds.ls(sl=True)[0] + ".constraintType") == want


def test_nparticles_goal_spring_emitter():
    _new()
    pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
    s = cmds.polySphere(n="ball")[0]
    cmds.select(pt, s)
    cmds.Goal()
    assert cmds.goal(pt, q=True, goal=True) == ["ballShape"] and cmds.getAttr("ptsShape.goalWeight[0]") == 0.5
    cmds.select(pt)
    cmds.CreateSpring()
    assert cmds.ls(type="spring") == ["springShape1"] and cmds.ls(sl=True) == ["spring1"]
    e = cmds.emitter(n="em", pos=(0, 0, 0))[0]
    cmds.select(pt, e)
    cmds.UseSelectedEmitter()
    assert set(cmds.listConnections("ptsShape", type="pointEmitter")) == {"em"}
    cmds.select(clear=True)
    cmds.NCreateEmitter()
    assert cmds.ls(sl=True) == ["emitter1"] and cmds.ls(type="nParticle") == ["nParticleShape1"]
    assert cmds.getAttr("emitter1.rate") == 100.0
