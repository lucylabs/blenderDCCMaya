"""Maya parity round 15c (dynamics, fluids, effects; parity scenarios 2561, 2676-2713): emitters on particle
objects and Per-Point Emission Rates, nParticle to Polygons, fluid gradients / With Curve / Make Motion Field /
Dynamic Surface buoy / Set Initial State, field ownership, initial states, Set From Mesh, New Solver, Shatter /
Smoke / Delete Selected Flow, MEL exists. Values from Maya 2027.3."""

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


def test_emitters_and_npolygons():
    _new()
    pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0)], n="src")[0]
    e = cmds.emitter(pt, type="omni", n="em")[-1]
    assert cmds.listRelatives(e, parent=True) == ["src"]                                         # row 2676
    assert [round(v, 4) for v in cmds.getAttr(e + ".translate")[0]] == [0.5, 0.0, 0.0]
    cmds.select(e)
    cmds.PerPointEmissionRates()
    attrs = [a for a in cmds.listAttr("srcShape") if "Rate" in a and "PP" in a]
    assert attrs == ["emRatePP", "emRatePP0"]
    _new()
    n = cmds.nParticle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)])[0]
    cmds.select(n)
    cmds.NParticleToPolygons()
    assert cmds.ls(type="mesh") == ["polySurfaceShape1"]                                          # row 2561
    assert cmds.ls(sl=True) == ["polySurface1"]
    assert "nParticle1" in _transforms()


def test_fluids():
    _new()
    cmds.Create3DContainer()
    fs = cmds.ls(type="fluidShape")[0]
    assert cmds.getAttr(fs + ".densityMethod") == 2
    cmds.select("fluid1")
    cmds.FluidGradients()
    assert (cmds.getAttr(fs + ".densityMethod"), cmds.getAttr(fs + ".densityGradient")) == (3, 6)  # row 2677
    c = cmds.curve(n="path", d=1, p=[(-3, 0.5, 0.5), (3, 0.5, 0.5)])
    cmds.select(c, "fluid1")
    cmds.SetFluidAttrFromCurve()
    assert cmds.getFluidAttr(fs, at="density", xi=5, yi=5, zi=5) == [1.0]
    assert cmds.getFluidAttr(fs, at="density", xi=5, yi=2, zi=5) == [0.0]
    cmds.select("fluid1")
    cmds.SetInitialState()
    assert sorted(cmds.nodeType(n) for n in cmds.listConnections(fs, source=True, destination=False)) == \
        ["diskCache", "time"]                                                                      # row 2707
    s = cmds.polySphere(n="ball")[0]
    cmds.select(s, "fluid1")
    cmds.MakeMotionField()
    assert cmds.ls(sl=True) == ["motionField1"]                                                    # row 2681
    assert cmds.nodeType("motionField1") == "dragField"
    assert cmds.listRelatives("motionField1", parent=True) == ["ball"]


def test_fields_and_states():
    _new()
    pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
    f = cmds.gravity(n="grav")[0]
    cmds.select(pt, f)
    cmds.AffectSelectedObject()
    assert cmds.listRelatives(f, parent=True) == ["pts"]                                          # row 2701
    assert cmds.listConnections("ptsShape", type="gravityField") == ["grav"] * 5
    assert cmds.ls(sl=True) == ["pts"]
    cmds.setDynStartState()
    cmds.clearDynStartState()
    assert cmds.particle(pt, q=True, count=True) == 0                                              # row 2703
    _new()
    pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
    cmds.move(0, 2, 0, pl)
    cmds.select(pl)
    cmds.nClothCreate()
    cs = cmds.ls(type="nCloth")[0]
    r = cmds.polyPlane(n="shapeMesh", w=2, h=2, sx=4, sy=4)[0]
    cmds.move(0, 3, 0, r)
    cmds.select(r, pl)
    cmds.SetNClothStartFromMesh()
    assert [round(v, 4) for v in cmds.pointPosition(pl + ".vtx[12]", world=True)] == [0.0, 5.0, 0.0]  # row 2704
    cmds.select(pl)
    cmds.assignNSolver('""')
    assert sorted(cmds.ls(type="nucleus")) == ["nucleus1", "nucleus2"]                             # row 2708
    assert cmds.listConnections(cs, type="nucleus") == ["nucleus2"] * 4


def test_effects_and_exists():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.select(b)
    cmds.Shatter()
    assert cmds.ls(sl=True) == [] and _transforms() == ["box"]                                    # row 2710
    cmds.select(b)
    cmds.Smoke()
    assert cmds.ls(sl=True) == ["box"]                                                           # row 2713
    assert cmds.exists('"Shatter"') == 1 and cmds.exists('"noSuchCommandHere"') == 0
