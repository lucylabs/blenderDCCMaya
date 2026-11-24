"""maya.cmds look-alike: Hypershade textures / utilities (command_line/cmds_shading_nodes.py), Render Settings nodes
(cmds_render_globals.py) and display attributes / commands (cmds_display_ops.py). Expected values are Maya 2027's
(parity goldens 500-541)."""

from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")
sn = import_module(kit.MODULE + ".command_line.cmds_shading_nodes")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-4):
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    return abs(a - b) < tol


def test_utility_math_and_names():
    _new()
    md = cmds.shadingNode("multiplyDivide", asUtility=True)
    assert md == "multiplyDivide1" and cmds.ls(sl=True) == [md] and cmds.nodeType(md) == "multiplyDivide"
    assert cmds.getAttr(md + ".operation") == 1 and cmds.getAttr(md + ".input2") == [(1.0, 1.0, 1.0)]
    cmds.setAttr(md + ".input1", 2, 9, -3, type="double3")
    cmds.setAttr(md + ".input2", 4, 0.5, 2, type="double3")
    expected = {0: (2, 9, -3), 1: (8, 4.5, -6), 2: (0.5, 18, -1.5), 3: (16, 3, 9)}
    for op, want in expected.items():
        cmds.setAttr(md + ".operation", op)
        assert _close(cmds.getAttr(md + ".output")[0], want), op
    c = cmds.shadingNode("condition", asUtility=True)
    cmds.setAttr(c + ".firstTerm", 3)
    cmds.setAttr(c + ".secondTerm", 5)
    cmds.setAttr(c + ".colorIfTrue", 1, 0, 0, type="double3")
    cmds.setAttr(c + ".colorIfFalse", 0, 0, 1, type="double3")
    got = []
    for op in range(6):
        cmds.setAttr(c + ".operation", op)
        got.append(cmds.getAttr(c + ".outColorR"))
    assert got == [0.0, 1.0, 0.0, 0.0, 1.0, 1.0]
    r = cmds.shadingNode("remapValue", asUtility=True)
    assert cmds.getAttr(r + ".value", multiIndices=True) == [0, 1]
    cmds.setAttr(r + ".inputMax", 10)
    cmds.setAttr(r + ".outputMin", 2)
    cmds.setAttr(r + ".outputMax", 4)
    cmds.setAttr(r + ".inputValue", 7.5)
    cmds.setAttr(r + ".value[2].value_Position", 0.5)
    cmds.setAttr(r + ".value[2].value_FloatValue", 0.2)
    cmds.setAttr(r + ".value[2].value_Interp", 1)
    assert _close(cmds.getAttr(r + ".outValue"), 3.2)
    p = cmds.shadingNode("plusMinusAverage", asUtility=True)
    for i, v in enumerate((1.5, 4.0, -2.0)):
        cmds.setAttr("%s.input1D[%d]" % (p, i), v)
    cmds.setAttr(p + ".operation", 3)
    assert _close(cmds.getAttr(p + ".output1D"), 3.5 / 3)
    assert sorted(cmds.ls(type="multiplyDivide")) == [md]


def test_utility_chain_drives_transforms():
    _new()
    a = cmds.polyCube(n="src")[0]
    b = cmds.polyCube(n="dst")[0]
    c = cmds.polyCube(n="vis")[0]
    md = cmds.shadingNode("multiplyDivide", asUtility=True)
    cmds.setAttr(md + ".input2X", 2)
    cmds.connectAttr(a + ".translateX", md + ".input1X")
    cmds.connectAttr(md + ".outputX", b + ".translateY")
    cmds.setAttr(a + ".translateX", 1.5)
    assert _close(cmds.getAttr(b + ".translateY"), 3.0)
    assert _close(cmds.getAttr(md + ".outputX"), 3.0)
    fc = bpy.data.objects[b].animation_data.drivers[0]
    assert fc.driver.is_simple_expression and fc.driver.is_valid
    assert cmds.listConnections(md, connections=True, plugs=True) == [
        md + ".message", "defaultRenderUtilityList1.utilities[0]", md + ".input1X", a + ".translateX",
        md + ".outputX", b + ".translateY"]
    cmds.setAttr(md + ".input2X", 4)                       # the driver follows the node's values
    assert _close(cmds.getAttr(b + ".translateY"), 6.0)
    cond = cmds.shadingNode("condition", asUtility=True)
    cmds.setAttr(cond + ".operation", 2)
    cmds.setAttr(cond + ".secondTerm", 1)
    cmds.setAttr(cond + ".colorIfTrue", 1, 1, 1, type="double3")
    cmds.setAttr(cond + ".colorIfFalse", 0, 0, 0, type="double3")
    cmds.connectAttr(a + ".translateY", cond + ".firstTerm")
    cmds.connectAttr(cond + ".outColorR", c + ".visibility")
    assert cmds.getAttr(c + ".visibility") is False
    cmds.setAttr(a + ".translateY", 2)
    assert cmds.getAttr(c + ".visibility") is True
    cmds.disconnectAttr(md + ".outputX", b + ".translateY")
    assert _close(cmds.getAttr(b + ".translateY"), 6.0)      # keeps its last value
    assert cmds.listConnections(b + ".translateY") is None


def test_texture_network_in_material():
    _new()
    cube = cmds.polyCube(n="box")[0]
    m = cmds.shadingNode("lambert", asShader=True, n="boxMat")
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="boxMatSG")
    cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
    cmds.sets(cube, e=True, forceElement=sg)
    chk = cmds.shadingNode("checker", asTexture=True)
    assert chk == "checker1" and cmds.ls(textures=True) == [chk]
    assert cmds.getAttr(chk + ".color1") == [(1.0, 1.0, 1.0)] and cmds.getAttr(chk + ".contrast") == 1.0
    rv = cmds.shadingNode("reverse", asUtility=True)
    cmds.connectAttr(chk + ".outColor", rv + ".input")
    cmds.connectAttr(rv + ".output", m + ".color")
    assert cmds.listConnections(m + ".color", plugs=True) == [rv + ".output"]
    tree = bpy.data.materials[m].node_tree
    groups = {n.name: n for n in tree.nodes if n.type == 'GROUP'}
    assert set(groups) == {chk, rv}
    assert groups[rv].inputs["input"].links[0].from_node == groups[chk]
    assert any(n.type == 'TEX_CHECKER' for n in bpy.data.node_groups[chk].nodes)
    assert any(n.type == 'MATH' for n in bpy.data.node_groups[rv].nodes)
    cmds.disconnectAttr(rv + ".output", m + ".color")
    assert cmds.listConnections(m + ".color", plugs=True) is None
    assert not [n for n in tree.nodes if n.type == 'GROUP']


def test_create_render_node_wires_place2d():
    _new()
    tex = sn.create_render_node("file")
    assert tex.name == "file1"
    place = "place2dTexture1"
    assert cmds.listConnections("file1.uvCoord", source=True, destination=False, plugs=True) == [place + ".outUV"]
    assert sorted(cmds.listConnections(place, source=False, destination=True)).count("file1") == 18
    cmds.setAttr(place + ".repeatUV", 4, 2, type="double2")
    assert cmds.getAttr("file1.repeatUV") == [(4.0, 2.0)]
    chk = sn.create_render_node("checker")
    assert cmds.listConnections(chk.name, source=True, destination=False) == ["place2dTexture2", "place2dTexture2"]
    plain = cmds.shadingNode("place2dTexture", asUtility=True)
    assert plain == "place2dTexture3" and cmds.listConnections(plain, source=False, destination=True) == \
        ["defaultRenderUtilityList1"]


def test_render_globals_new_scene():
    _new()
    assert cmds.getAttr("defaultResolution.width") == 960 and cmds.getAttr("defaultResolution.height") == 540
    assert _close(cmds.getAttr("defaultResolution.deviceAspectRatio"), 1.7778)
    assert cmds.getAttr("defaultRenderGlobals.startFrame") == 1.0
    assert cmds.getAttr("defaultRenderGlobals.endFrame") == 10.0
    assert cmds.getAttr("defaultRenderGlobals.imageFormat") == 32
    assert cmds.nodeType("defaultRenderGlobals") == "renderGlobals"
    cmds.setAttr("defaultResolution.width", 1920)
    assert bpy.context.scene.render.resolution_x == 1920
    cmds.setAttr("defaultRenderGlobals.imageFormat", 8)
    assert bpy.context.scene.render.image_settings.file_format == 'JPEG'
    cmds.setAttr("defaultRenderGlobals.currentRenderer", "arnold", type="string")
    assert bpy.context.scene.render.engine == 'CYCLES'
    assert cmds.getAttr("defaultRenderGlobals.currentRenderer") == "arnold"


def test_display_attributes_and_commands():
    _new()
    a = cmds.polyCube(n="boxA")[0]
    b = cmds.polyCube(n="boxB")[0]
    shp = cmds.listRelatives(a, shapes=True)[0]
    assert [cmds.getAttr(a + ".overrideEnabled"), cmds.getAttr(a + ".overrideDisplayType")] == [False, 0]
    cmds.setAttr(a + ".overrideEnabled", 1)
    cmds.setAttr(a + ".overrideDisplayType", 2)
    ob = bpy.data.objects[a]
    assert ob.hide_select and cmds.getAttr(a + ".overrideDisplayType") == 2
    cmds.setAttr(a + ".overrideEnabled", 0)
    assert not ob.hide_select
    cmds.setAttr(shp + ".overrideEnabled", 1)
    cmds.setAttr(shp + ".overrideColor", 13)
    assert cmds.getAttr(shp + ".overrideColor") == 13 and cmds.getAttr(a + ".overrideColor") == 0
    cmds.toggle(a, b, template=True, state=True)
    assert cmds.getAttr(a + ".template") and ob.display_type == 'WIRE'
    cmds.toggle(a, template=True, state=False)
    assert not cmds.getAttr(a + ".template") and ob.display_type != 'WIRE'
    cmds.displaySmoothness(a, polygonObject=3)
    cmds.setAttr(shp + ".smoothLevel", 3)
    assert cmds.getAttr(shp + ".displaySmoothMesh") == 2 and cmds.getAttr(shp + ".smoothLevel") == 3
    assert cmds.polyEvaluate(a, vertex=True) == 8
    cmds.select(a)
    cmds.polyOptions(displayNormal=True, facet=True)
    cmds.polyOptions(sizeNormal=2.5)
    assert cmds.getAttr(shp + ".displayNormal") and cmds.getAttr(shp + ".normalType") == 1
    assert cmds.polyOptions(q=True, sizeNormal=True) == [2.5]
    g = cmds.group(b, n="grp")
    assert cmds.ls(assemblies=True) == ["persp", "top", "front", "side", a, g]
    cmds.hide(g)
    assert cmds.getAttr(b + ".visibility") is True and cmds.ls([b, g], visible=True) == []
    cmds.showHidden(all=True)
    assert cmds.getAttr(g + ".visibility") is True and cmds.ls([b, g], visible=True) == [b, g]
