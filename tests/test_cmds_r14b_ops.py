"""Parity round 14b (parity scenarios 2440-2558): nHair Create Hair, Delete Hair / Entire Hair System, Set Start /
Rest Position, Convert Selection, Smooth; fluid emitters, Make Collide, Pond, fluid texture / heightField shading
nodes; Ocean, preview planes, dynamic locators, boats, wake. Values from Maya 2027.3."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _transforms():
    return sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))


def _hair():
    pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
    cmds.select(pl)
    cmds.CreateHair()
    hs = cmds.ls(type="hairSystem")[0]
    fol = sorted(cmds.listRelatives(cmds.ls(type="follicle"), parent=True))
    return hs, fol


def test_create_hair():
    _new()
    hs, fol = _hair()
    assert hs == "hairSystemShape1"                                                              # row 2440
    assert len(cmds.ls(type="follicle")) == 64
    assert cmds.ls(type="nucleus") == ["nucleus1"]
    assert cmds.ls(sl=True) == ["hairSystemShape1"]
    assert fol[0] == "scalpFollicle1906"
    assert [round(v, 4) for v in cmds.xform("scalpFollicle606", q=True, ws=True, t=True)] == [-0.875, 0.0, 0.875]
    f = cmds.listRelatives(fol[0], shapes=True)[0]
    assert cmds.listConnections(f + ".startPosition", source=True, destination=False) == ["curve9"]
    assert cmds.listConnections(f + ".restPosition", source=True, destination=False) is None
    assert cmds.getAttr(f + ".restPose") == 0
    assert cmds.nodeType(cmds.listRelatives("curve9", shapes=True)[0]) == "nurbsCurve"


def test_set_positions_and_convert():
    _new()
    hs, fol = _hair()
    cmds.select(fol)
    cmds.SetHairRestPositionFromStart()
    f = cmds.listRelatives(fol[0], shapes=True)[0]
    assert sorted(cmds.listRelatives(fol[0], children=True, type="transform")) == ["curve65", "curve9"]   # 2544
    assert cmds.getAttr(f + ".restPose") == 3
    assert cmds.ls(sl=True) == []
    cmds.select(fol)
    cmds.SetHairStartPositionFromCurrent()
    assert cmds.listConnections(f + ".startPosition", source=True, destination=False) == ["curve130"]   # 2542
    assert cmds.ls(sl=True) == ["curve193"]
    cmds.select(cmds.listRelatives(hs, parent=True))
    cmds.ConvertHairSelectionToFollicles()
    assert len(cmds.ls(sl=True)) == 64 and cmds.ls(sl=True)[0] == "scalpFollicle606"           # row 2546
    cmds.select("hairSystem1")
    cmds.ConvertHairSelectionToHairSystems()
    assert cmds.ls(sl=True) == ["hairSystemShape1"]                                              # row 2549


def test_delete_hair():
    _new()
    hs, fol = _hair()
    cmds.select(fol[:2])
    cmds.DeleteHair()
    assert len(cmds.ls(type="follicle")) == 62                                                   # row 2535
    assert cmds.nodeType(cmds.listRelatives("curve1", shapes=True)[0]) == "nurbsCurve"
    cmds.select("hairSystem1")
    cmds.DeleteEntireHairSystem()
    assert cmds.ls(type="hairSystem") == []                                                      # row 2534
    assert _transforms() == ["nucleus1", "scalp"]


def test_smooth_hair_curves():
    _new()
    c = cmds.curve(n="strand", d=3, p=[(0, 0, 0), (0.5, 1, 0), (-0.5, 2, 0.3), (0.4, 3, -0.2), (0, 4, 0)])
    cmds.select(c)
    cmds.SmoothHairCurves()
    cv = [[round(v, 4) for v in p] for p in cmds.getAttr(c + ".cv[*]")]
    assert cv[1] == [0.0189, 1.0, 0.0224] and cv[2] == [0.0259, 2.0, 0.0302]                     # row 2443


def test_fluids_and_shading_nodes():
    _new()
    cmds.Create3DContainer()
    cmds.select("fluid1")
    cmds.FluidEmitter()
    assert cmds.ls(type="fluidEmitter") == ["fluidEmitter1"]                                     # row 2449
    assert cmds.listRelatives("fluidEmitter1", parent=True) == ["fluid1"]
    b = cmds.polyCube(n="box")[0]
    cmds.select("fluid1", b)
    cmds.MakeFluidCollide()
    assert cmds.ls(type="geoConnector") == ["geoConnector1"]                                     # row 2455
    assert cmds.ls(sl=True) == ["geoConnector1"]
    _new()
    cmds.CreatePond()
    assert cmds.getAttr("PondShape1.resolution") == [(100, 100, 1)]                              # row 2452
    assert cmds.getAttr("PondShape1.dimensions") == [(20.0, 20.0, 3.0)]
    _new()
    n = cmds.shadingNode("fluidTexture3D", asTexture=True)
    assert n == "fluidTexture3DShape1" and cmds.nodeType(n) == "fluidTexture3D"                  # row 2485
    n = cmds.shadingNode("heightField", asUtility=True)
    assert n == "heightField1" and cmds.listRelatives(n, parent=True) == ["transform1"]          # row 2486


def test_ocean():
    _new()
    cmds.CreateOcean()
    assert cmds.ls(type="oceanShader") == ["oceanShader1"]                                       # row 2451
    assert _transforms() == ["oceanPlane1", "transform1"]
    assert cmds.ls(sl=True) == ["oceanPreviewPlane1"]
    cmds.select("oceanPlane1")
    cmds.AddOceanPreviewPlane()
    assert cmds.ls(sl=True) == ["transform2|oceanPreviewPlane1"]                                 # row 2554
    b = cmds.polyCube(n="boat")[0]
    cmds.select(b, "oceanPlane1")
    cmds.MakeBoats()
    assert cmds.ls(sl=True) == ["locator1"]                                                      # row 2556
    assert cmds.listRelatives(b, parent=True) == ["locator1"]
    assert cmds.getAttr("locator1.rotateOrder") == 2
    cmds.select("oceanPlane1")
    cmds.CreateOceanWake()
    assert cmds.ls(sl=True) == ["OceanWakeEmitter2"]                                             # row 2558
    assert cmds.nodeType("OceanWakeTexture1") == "fluidTexture3D"
