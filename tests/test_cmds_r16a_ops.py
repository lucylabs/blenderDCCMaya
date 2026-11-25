"""Maya parity round 16a (parity scenarios 2612-2742): Set NURBS Tessellation's time, Texture to Geometry, joints
picked beside components, Interactive Bind Skin, Curve Warp alignment, Fireworks and Curve Flow rigs. Values from
Maya 2027.3."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _close(a, b, tol=1e-3):
    return all(abs(x - y) <= tol for x, y in zip(a, b))


def test_tessellation_setup_ends_on_render_range():
    _new()
    s = cmds.sphere(n="ns")[0]
    cmds.select(s)
    cmds.PerformTessellationSetup()
    assert cmds.currentTime(q=True) == cmds.getAttr("defaultRenderGlobals.endFrame") == 10      # row 2742


def test_texture_to_geometry_default_options_change_nothing():
    _new()
    p = cmds.polyPlane(n="pl", w=2, h=2)[0]
    cmds.select(p)
    cmds.TextureToGeometry()
    assert cmds.polyEvaluate(p, vertex=True) == 121 and cmds.ls(sl=True) == ["pl"]             # row 2612


def _arm():
    m = cmds.polyCylinder(n="arm", h=4, sy=4)[0]
    cmds.select(clear=True)
    j1 = cmds.joint(n="j1", p=(0, -2, 0))
    cmds.joint(n="j2", p=(0, 0, 0))
    j3 = cmds.joint(n="j3", p=(0, 2, 0))
    return m, j1, j3


def test_joints_picked_beside_components_listed():
    _new()
    m, j1, j3 = _arm()
    cmds.skinCluster(j1, m, toSelectedBones=False)
    cmds.select(m + ".vtx[10:13]", j1, j3)
    assert cmds.ls(sl=True) == ["arm.vtx[10:13]", "j1", "j3"]                                  # row 2667
    cmds.MoveInfluence()
    assert cmds.ls(sl=True) == ["arm.vtx[10:13]", "j1", "j3"]
    cmds.select(m)
    assert cmds.ls(sl=True) == ["arm"]


def test_interactive_bind_skin():
    _new()
    m, j1, _j3 = _arm()
    cmds.select(j1, m)
    cmds.InteractiveBindSkin()
    sc = cmds.ls(type="skinCluster")
    assert sc == ["skinCluster1"] and cmds.getAttr(sc[0] + ".bindMethod") == 0                  # row 2666
    assert cmds.ls(sl=True) == ["j1"]


def test_curve_warp_auto_alignment():
    _new()
    m = cmds.polyCylinder(n="tube", h=4, sy=8)[0]
    c = cmds.curve(n="path", d=3, p=[(0, -2, 0), (1, -1, 0), (1, 1, 0), (0, 2, 0)])
    cmds.select(m, c)
    cmds.CurveWarp()
    md = next(md for md in bpy.data.objects["tube"].modifiers if md.type == 'CURVE')
    assert md.deform_axis == 'POS_Z'                         # Maya Y (the tube's length) = Blender Z
    ring = [cmds.pointPosition(m + ".vtx[%d]" % i, world=True) for i in range(20)]
    bottom = [sum(p[k] for p in ring) / 20.0 for k in range(3)]   # the bottom ring's centre: the curve's start
    assert _close(bottom, (0, -2, 0), 0.02)                                                      # row 2642


def test_fireworks_rig():
    _new()
    cmds.Fireworks()
    assert cmds.ls(sl=True) == ["Fireworks"]                                                    # row 2709
    assert cmds.listRelatives("FireworksRocketsEmitter", parent=True) == ["FireworksRockets"]
    assert len(cmds.listRelatives("FireworksBurstSparksColorCones", children=True)) == 32
    assert len(cmds.listRelatives("FireworksRocketTrailsColorCones", children=True)) == 5
    assert cmds.nodeType("FireworksBurstSparksInstancer") == "instancer"
    assert cmds.getAttr("FireworksSparksGravity.visibility") is False
    assert _close(cmds.xform("FireworksRocketsHeadLocator", q=True, ws=True, t=True), (0, -1, 0))


def test_curve_flow_rig():
    _new()
    c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (2, 2, 0), (4, 0, 0), (6, 2, 0)])
    cmds.select(c)
    cmds.CurveFlow()
    assert cmds.ls(sl=True) == ["Flow"]                                                         # row 2711
    assert _close(cmds.getAttr("Flow_circle_0_1.translate")[0], (0.3, 0.271, 0))
    assert _close(cmds.getAttr("Flow_circle_0_1.rotate")[0], (-39.007, 90, 0), 0.01)
    assert cmds.listRelatives("Flow_circle_0_4", parent=True) == ["Flow_controlCircles"]
    assert _close(cmds.xform("Circles", q=True, ws=True, rp=True), (3, 1, 0))
    assert len(cmds.listRelatives("Flow_scalableCircles", children=True)) == 6
