"""Parity coverage batch 15 (parity scenarios 2400-2568): Toon fill shaders and Reverse Surfaces, Select > To Face
Path, Strokes, fluid containers, Remove nCloth, Set Rigid Body Collision, Hair Physical Shader, the startup cameras'
background colour, asset anchors and Publish Connections, Delete All Bookmarks. Values from Maya 2027.3."""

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


def bpy_objects():
    import bpy
    return list(bpy.data.objects)


def test_toon_fill_shaders():
    _new()
    s = cmds.polySphere(n="ball")[0]
    cmds.select(s)
    cmds.AssignToonShaderSolid()
    sg = cmds.listConnections("ballShape", type="shadingEngine")
    assert sg == ["surfaceShader1SG"]                                                            # row 2456
    assert cmds.listConnections(sg[0] + ".surfaceShader") == ["solidShader"]
    assert cmds.nodeType("solidShader") == "surfaceShader"
    cmds.select(s)
    cmds.AssignToonShaderLightAngle()
    sg = cmds.listConnections("ballShape", type="shadingEngine")
    assert sg == ["rampShader1SG"]                                                               # row 2457
    assert cmds.nodeType(cmds.listConnections(sg[0] + ".surfaceShader")[0]) == "rampShader"
    assert cmds.ls(sl=True) == ["ball"]


def test_face_path_strokes_fluids():
    _new()
    g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
    cmds.select(g + ".e[16]")
    cmds.SelectFacePath()
    assert cmds.ls(sl=True, flatten=True) == ["grid.f[4]", "grid.f[5]", "grid.f[6]", "grid.f[7]"]   # row 2490
    cmds.select(g)
    cmds.SelectAllStrokes()
    assert cmds.ls(sl=True) == []                                                                # row 2493
    cmds.DeleteAllStrokes()
    assert _transforms() == ["grid"]                                                             # row 2494
    cmds.Create3DContainer()
    f = cmds.ls(type="fluidShape")[0]
    assert cmds.getAttr(f + ".resolution") == [(10, 10, 10)]                                     # row 2447
    assert cmds.getAttr(f + ".dimensions") == [(10.0, 10.0, 10.0)]
    cmds.Create2DContainer()
    f2 = [n for n in cmds.ls(type="fluidShape") if n != f][0]
    assert cmds.getAttr(f2 + ".resolution") == [(40, 40, 1)]                                     # row 2448
    assert cmds.getAttr(f2 + ".dimensions") == [(10.0, 10.0, 0.25)]


def test_remove_ncloth_rigid_collision():
    _new()
    pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
    cmds.select(pl)
    cmds.nClothCreate()
    assert cmds.ls(type="nCloth") == ["nClothShape1"]
    cmds.select(pl)
    cmds.nClothRemove()
    assert cmds.ls(type="nCloth") == []                                                          # row 2402
    assert cmds.listRelatives(pl, shapes=True) == ["clothShape"]
    _new()
    a = cmds.polyCube(n="boxA")[0]
    b = cmds.polyCube(n="boxB")[0]
    cmds.rigidBody(a, active=True)
    cmds.rigidBody(b, active=True)
    helpers = len(bpy_objects())
    cmds.select(a, b)
    cmds.SetRigidBodyInterpenetration()
    assert len(bpy_objects()) == helpers + 1
    cmds.select(a, b)
    cmds.SetRigidBodyCollision()
    assert len(bpy_objects()) == helpers                                                         # row 2508
    assert sorted(cmds.ls(type="rigidBody")) == ["rigidBody1", "rigidBody2"]


def test_hair_shader_camera_background():
    _new()
    n = cmds.shadingNode("hairPhysicalShader", asShader=True)
    assert n == "hairPhysicalShader1" and cmds.nodeType(n) == "hairPhysicalShader"              # row 2483
    assert cmds.listRelatives(n, parent=True) is None
    assert cmds.ls(sl=True) == ["hairPhysicalShader1"]
    assert cmds.getAttr("perspShape.backgroundColor") == [(0.0, 0.0, 0.0)]
    cmds.setAttr("topShape.backgroundColor", 0.2, 0.4, 0.6, type="double3")
    assert [round(v, 4) for v in cmds.getAttr("topShape.backgroundColor")[0]] == [0.2, 0.4, 0.6]  # row 2467


def test_asset_anchors_connections():
    _new()
    a = cmds.polyCube(n="box")[0]
    c = cmds.polySphere(n="ball")[0]
    ct = cmds.container(n="asset1", addNode=[a, c])
    cmds.select(a)
    cmds.PublishRootTransform()
    assert cmds.container(ct, q=True, publishAsRoot=True) == "box"                               # row 2562
    assert cmds.container(ct, q=True, publishAsParent=True) == ["rootParent", "box"]
    assert cmds.container(ct, q=True, publishAsChild=True) == ["rootChild", "box"]
    _new()
    a = cmds.polyCube(n="box")[0]
    c = cmds.polySphere(n="ball")[0]
    ct = cmds.container(n="asset1", addNode=[a, c])
    cmds.select(c)
    cmds.PublishChildAnchor()
    assert cmds.container(ct, q=True, publishAsChild=True) == ["child", "ball"]                  # row 2564
    cmds.select(c)
    cmds.UnpublishChildAnchor()
    assert cmds.container(ct, q=True, publishAsChild=True) is None                               # row 2566
    loc = cmds.spaceLocator(n="drv")[0]
    cmds.connectAttr(loc + ".tx", a + ".tx")
    cmds.select(ct)
    cmds.PublishConnections()
    assert cmds.container(ct, q=True, bindAttr=True) == ["box.translateX", "translateX"]         # row 2568


def test_delete_all_bookmarks():
    _new()
    for nm, s, e in (("bmA", 10, 20), ("bmB", 40, 60)):
        n = cmds.createNode("timeSliderBookmark", n=nm)
        cmds.setAttr(n + ".timeRangeStart", s)
        cmds.setAttr(n + ".timeRangeStop", e)
    assert sorted(cmds.ls(type="timeSliderBookmark")) == ["bmA", "bmB"]
    cmds.DeleteAllBookmarks()
    assert cmds.ls(type="timeSliderBookmark") == []                                              # row 2527
