"""Hypershade parity, batch 9: the other Create nodes (2D / 3D / environment textures, layeredTexture,
place3dTexture, colour / scalar / math utilities, volumetric materials, Shading Map, Hair Tube Shader, Use Background)
with Maya's names and defaults, their outputs, duplicate of materials and networks, Delete Unused Nodes, Delete All
Shading Groups and Materials and Modify > Replace Objects (command_line/cmds_shading_nodes.py,
cmds_hypershade_ops.py, operators/hypershade_more.py). Expected values are Maya 2027's (parity goldens 1130-1319)."""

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


_TEXTURES = ("fractal", "grid", "mountain", "water", "movie", "psdFileTex", "brownian", "cloud", "granite",
             "leather", "marble", "rock", "solidFractal", "stucco", "volumeNoise", "wood", "envSky", "envBall",
             "layeredTexture")
_UTILITIES = ("bump3d", "samplerInfo", "contrast", "gammaCorrect", "hsvToRgb", "rgbToHsv", "luminance", "remapColor",
              "remapHsv", "blendTwoAttr", "absolute", "sum", "multiply", "divide", "lerp")
_MATERIALS = ("lightFog", "volumeFog", "volumeShader", "shadingMap", "hairTubeShader", "useBackground")


def test_every_create_node_has_maya_name_and_type():
    _new()
    for t in _TEXTURES:
        n = cmds.shadingNode(t, asTexture=True)
        assert n == t + "1" and cmds.nodeType(n) == t, (t, n)
        assert cmds.ls(sl=True) == [n]
    for t in _UTILITIES:
        n = cmds.shadingNode(t, asUtility=True)
        assert n == t + "1" and cmds.nodeType(n) == t, (t, n)
    for t in _MATERIALS:
        n = cmds.shadingNode(t, asShader=True)
        assert n == t + "1" and cmds.nodeType(n) == t, (t, n)
        assert n in cmds.ls(materials=True), n
    assert "brownian1" in cmds.ls(textures=True)
    assert cmds.nodeType("brownian1", inherited=True)[-2:] == ["texture3d", "brownian"]
    assert cmds.nodeType("movie1", inherited=True)[-2:] == ["file", "movie"]


def test_defaults_match_maya():
    _new()
    expect = {
        "fractal": {"amplitude": 1.0, "ratio": 0.707, "threshold": 0.0},
        "grid": {"lineColor": [(1.0, 1.0, 1.0)], "uWidth": 0.1},
        "mountain": {"rockColor": [(0.262, 0.102, 0.0)]},
        "water": {"numberOfWaves": 8, "waveTime": 0.0},
        "brownian": {"lacunarity": 4.0, "increment": 0.1, "octaves": 3.0},
        "cloud": {"contrast": 0.5, "color2": [(1.0, 1.0, 1.0)]},
        "leather": {"cellSize": 0.5}, "marble": {"veinWidth": 0.1}, "rock": {"grainSize": 0.01},
        "stucco": {"shaker": 20.0, "channel1": [(1.0, 0.0, 0.0)]}, "wood": {"veinSpread": 0.25},
        "envSky": {"elevation": 45.0}, "envBall": {"reflect": True, "eyeSpace": False},
        "contrast": {"contrast": [(2.0, 2.0, 2.0)], "bias": [(0.5, 0.5, 0.5)]},
        "divide": {"input2": 1.0}, "lightFog": {"color": [(1.0, 1.0, 1.0)], "density": 1.0},
        "volumeFog": {"color": [(0.9, 0.9, 0.9)]}, "shadingMap": {"color": [(0.5, 0.5, 0.5)]},
        "hairTubeShader": {"specularPower": 20.0}, "useBackground": {"reflectivity": 0.5},
    }
    for t, attrs in expect.items():
        n = cmds.shadingNode(t, asShader=True) if t in _MATERIALS else cmds.shadingNode(t, asUtility=True)
        for a, v in attrs.items():
            got = cmds.getAttr(f"{n}.{a}")
            if isinstance(v, bool) or isinstance(v, int) and not isinstance(v, float):
                assert got == v, (n, a, got)
            else:
                assert _close(got[0] if isinstance(v, list) else got, v[0] if isinstance(v, list) else v), (n, a, got)


def test_utility_outputs():
    _new()
    c = cmds.shadingNode("contrast", asUtility=True)
    cmds.setAttr(c + ".value", 0.25, 0.5, 0.75, type="double3")
    assert _close(cmds.getAttr(c + ".outValue")[0], (0.125, 0.5, 0.875))
    g = cmds.shadingNode("gammaCorrect", asUtility=True)
    cmds.setAttr(g + ".value", 0.25, 0.25, 0.25, type="double3")
    cmds.setAttr(g + ".gamma", 2.0, 2.0, 2.0, type="double3")
    assert _close(cmds.getAttr(g + ".outValueX"), 0.5)
    lum = cmds.shadingNode("luminance", asUtility=True)
    cmds.setAttr(lum + ".value", 1.0, 0.0, 0.0, type="double3")
    assert _close(cmds.getAttr(lum + ".outValue"), 0.3)
    h = cmds.shadingNode("hsvToRgb", asUtility=True)
    cmds.setAttr(h + ".inHsv", 120.0, 1.0, 1.0, type="double3")
    assert _close(cmds.getAttr(h + ".outRgb")[0], (0.0, 1.0, 0.0))
    r = cmds.shadingNode("rgbToHsv", asUtility=True)
    cmds.setAttr(r + ".inRgb", 0.0, 0.0, 1.0, type="double3")
    assert _close(cmds.getAttr(r + ".outHsv")[0], (240.0, 1.0, 1.0))
    rc = cmds.shadingNode("remapColor", asUtility=True)
    cmds.setAttr(rc + ".color", 0.25, 0.5, 1.0, type="double3")
    cmds.setAttr(rc + ".outputMax", 2.0)
    assert _close(cmds.getAttr(rc + ".outColor")[0], (0.5, 1.0, 2.0))
    s = cmds.shadingNode("sum", asUtility=True)
    m = cmds.shadingNode("multiply", asUtility=True)
    for i, v in enumerate((2.0, 3.0, 4.0)):
        cmds.setAttr(f"{s}.input[{i}]", v)
        cmds.setAttr(f"{m}.input[{i}]", v)
    assert _close(cmds.getAttr(s + ".output"), 9.0) and _close(cmds.getAttr(m + ".output"), 24.0)
    d = cmds.shadingNode("divide", asUtility=True)
    cmds.setAttr(d + ".input1", 3.0)
    cmds.setAttr(d + ".input2", 4.0)
    assert _close(cmds.getAttr(d + ".output"), 0.75)
    a = cmds.shadingNode("absolute", asUtility=True)
    cmds.setAttr(a + ".input", -2.5)
    assert _close(cmds.getAttr(a + ".output"), 2.5)
    lp = cmds.shadingNode("lerp", asUtility=True)
    cmds.setAttr(lp + ".input2", 10.0)
    cmds.setAttr(lp + ".weight", 0.25)
    assert _close(cmds.getAttr(lp + ".output"), 2.5)
    b = cmds.shadingNode("blendTwoAttr", asUtility=True)
    cmds.setAttr(b + ".input[0]", 2.0)
    cmds.setAttr(b + ".input[1]", 6.0)
    cmds.setAttr(b + ".attributesBlender", 0.5)
    assert _close(cmds.getAttr(b + ".output"), 4.0)
    lt = cmds.shadingNode("layeredTexture", asTexture=True)
    cmds.setAttr(lt + ".inputs[0].color", 1.0, 0.0, 0.0, type="double3")
    cmds.setAttr(lt + ".inputs[0].alpha", 0.5)
    cmds.setAttr(lt + ".inputs[1].color", 0.0, 0.0, 1.0, type="double3")
    assert _close(cmds.getAttr(lt + ".outColor")[0], (0.5, 0.0, 0.5))


def test_math_node_drives_an_object():
    _new()
    src = cmds.polyCube(n="src")[0]
    dst = cmds.polyCube(n="dst")[0]
    s = cmds.shadingNode("sum", asUtility=True)
    cmds.connectAttr(src + ".tx", s + ".input[0]")
    cmds.setAttr(s + ".input[1]", 2.0)
    cmds.connectAttr(s + ".output", dst + ".ty")
    cmds.setAttr(src + ".tx", 3.0)
    bpy.context.view_layer.update()
    assert _close(cmds.getAttr(dst + ".ty"), 5.0)


def test_every_texture_builds_into_a_material():
    _new()
    mat = cmds.shadingNode("lambert", asShader=True)
    for t in _TEXTURES:
        tex = sn.create_render_node(t).name
        cmds.connectAttr(tex + ".outColor", mat + ".color", force=True)
        tree = bpy.data.materials[mat].node_tree
        assert any(n.type == 'GROUP' and n.node_tree is not None and n.node_tree.name == tex for n in tree.nodes), t
        assert bpy.data.node_groups[tex].nodes, t
    for t in ("samplerInfo", "hsvToRgb", "rgbToHsv", "remapHsv", "contrast", "bump3d"):
        n = cmds.shadingNode(t, asUtility=True)
        plug = {"samplerInfo": "facingRatio", "bump3d": "outNormal"}.get(t, "outValue" if t == "contrast" else
                                                                         "outHsv" if t == "rgbToHsv" else
                                                                         "outRgb" if t == "hsvToRgb" else "outColor")
        dst = mat + (".diffuse" if t == "samplerInfo" else ".normalCamera" if t == "bump3d" else ".color")
        cmds.connectAttr(f"{n}.{plug}", dst, force=True)
        assert bpy.data.node_groups[n].nodes, t


def test_place3d_texture():
    _new()
    p = cmds.shadingNode("place3dTexture", asUtility=True)
    assert p == "place3dTexture1" and cmds.nodeType(p) == "place3dTexture"
    assert bpy.data.objects[p].type == 'EMPTY' and cmds.ls(sl=True) == [p]
    assert cmds.getAttr(p + ".rotateOrder") == 0
    tex = sn.create_render_node("marble")
    assert tex.name == "marble1" and "place3dTexture2" in bpy.data.objects
    assert cmds.listConnections(tex.name + ".placementMatrix") == ["place3dTexture2"]
    w = cmds.shadingNode("wood", asTexture=True)
    cmds.connectAttr(p + ".worldInverseMatrix[0]", w + ".placementMatrix")
    mat = cmds.shadingNode("lambert", asShader=True)
    cmds.connectAttr(w + ".outColor", mat + ".color")
    coords = [n for n in bpy.data.node_groups[w].nodes if n.type == 'TEX_COORD']
    assert coords and coords[0].object == bpy.data.objects[p]


def test_volume_material_values_live_on_blender_nodes():
    _new()
    fog = cmds.shadingNode("lightFog", asShader=True)
    cmds.setAttr(fog + ".density", 0.25)
    vol = next(n for n in bpy.data.materials[fog].node_tree.nodes if n.bl_idname == "ShaderNodeVolumeScatter")
    assert _close(vol.inputs["Density"].default_value, 0.25)
    assert _close(cmds.getAttr(fog + ".density"), 0.25)
    sm = cmds.shadingNode("shadingMap", asShader=True)
    cmds.setAttr(sm + ".color", 1.0, 0.0, 0.0, type="double3")
    diff = next(n for n in bpy.data.materials[sm].node_tree.nodes if n.bl_idname == "ShaderNodeBsdfDiffuse")
    assert _close(diff.inputs["Color"].default_value[:3], (1.0, 0.0, 0.0))


def test_duplicate_material_and_network():
    _new()
    m = cmds.shadingNode("blinn", asShader=True)
    t = cmds.shadingNode("checker", asTexture=True)
    cmds.connectAttr(t + ".outColor", m + ".color")
    assert cmds.duplicate(m) == ["blinn2"]
    assert cmds.listConnections("blinn2.color") is None
    assert cmds.duplicate(m, upstreamNodes=True) == ["blinn3", "checker2"]
    assert cmds.listConnections("blinn3.color") == ["checker2"]
    assert cmds.ls(sl=True) == [t]                     # Maya: duplicating DG nodes keeps the selection
    assert sorted(cmds.ls(materials=True)) == ["blinn1", "blinn2", "blinn3", "lambert1", "openPBR_shader1",
                                               "particleCloud1", "standardSurface1"]


def test_delete_unused_and_delete_all_materials():
    _new()
    ops = import_module(kit.MODULE + ".command_line.cmds_hypershade_ops")
    c = cmds.polyCube(n="box")[0]
    m = cmds.shadingNode("blinn", asShader=True)
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n=m + "SG")
    cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
    cmds.sets(c, e=True, forceElement=sg)
    p = cmds.shadingNode("phong", asShader=True)
    t = cmds.shadingNode("checker", asTexture=True)
    cmds.connectAttr(t + ".outColor", p + ".color")
    ops.delete_unused()
    assert sorted(cmds.ls(materials=True)) == ["blinn1", "lambert1", "openPBR_shader1", "particleCloud1",
                                               "standardSurface1"]
    assert not cmds.ls(textures=True) and cmds.ls(sl=True) == []
    bpy.ops.allset.delete_all_materials()
    assert sorted(cmds.ls(materials=True)) == ["lambert1", "openPBR_shader1", "particleCloud1", "standardSurface1"]
    shape = cmds.listRelatives(c, shapes=True)[0]
    assert cmds.listConnections(shape, type="shadingEngine") == ["initialShadingGroup"]
    assert sorted(cmds.ls(type="shadingEngine")) == ["initialParticleSE", "initialShadingGroup"]


def test_replace_objects():
    _new()
    ball = cmds.polySphere(n="ball")[0]
    box = cmds.polyCube(n="box")[0]
    cmds.move(4, 1, 0, box)
    cmds.move(0, 2, 0, ball)
    cmds.select(ball, box)
    bpy.ops.allset.replace_objects()
    names = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
    assert names == ["box", "box1"], names
    assert _close(cmds.getAttr("box1.ty"), 2.0) and cmds.ls(sl=True) == []
    assert len(bpy.data.objects["box1"].data.vertices) == 8


def test_batch10_math_and_lookdev_utilities():
    _new()
    for t in ("equal", "average", "inverseLerp", "clampRange", "smoothStep", "crossProduct", "rotateVector",
              "vectorProduct", "atan2", "pi", "addDL", "multDL", "sumDL", "floatMath", "colorCorrect", "channels",
              "uvChooser", "particleSamplerInfo"):
        n = cmds.shadingNode(t, asUtility=True)
        assert n == t + "1" and cmds.nodeType(n) == t, (t, n)
    for t in ("envCube", "envSphere", "simplexNoise"):
        assert cmds.shadingNode(t, asTexture=True) == t + "1"
    assert cmds.shadingNode("envFog", asShader=True) == "envFog1" and "envFog1" in cmds.ls(materials=True)
    for name in ("add", "mult"):                       # Math Linear only
        try:
            cmds.shadingNode(name, asUtility=True)
        except RuntimeError:
            pass
        else:
            raise AssertionError(name)
    cmds.setAttr("addDL1.input1", 2.0)
    cmds.setAttr("addDL1.input2", 3.0)
    assert _close(cmds.getAttr("addDL1.output"), 5.0)
    cmds.setAttr("smoothStep1.input", 0.5)
    assert _close(cmds.getAttr("smoothStep1.output"), 0.5)
    cmds.setAttr("crossProduct1.input1", 1, 0, 0, type="double3")
    cmds.setAttr("crossProduct1.input2", 0, 1, 0, type="double3")
    assert _close(cmds.getAttr("crossProduct1.output")[0], (0.0, 0.0, 1.0))
    assert _close(cmds.getAttr("pi1.output"), 3.14159265)
    cmds.setAttr("floatMath1.floatA", 3.0)
    assert _close(cmds.getAttr("floatMath1.outFloat"), 3.0)          # operation 2 = multiply by floatB 1
    cmds.setAttr("channels1.inColor", 0.1, 0.2, 0.3, type="double3")
    cmds.setAttr("channels1.channelR", 2)
    assert _close(cmds.getAttr("channels1.outColor")[0], (0.3, 0.2, 0.3))


def test_select_materials_from_objects():
    _new()
    boxes = [cmds.polyCube(n="box%d" % i)[0] for i in range(2)]
    for b, name in zip(boxes, ("red", "blue")):
        m = cmds.shadingNode("blinn", asShader=True, n=name)
        sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n=name + "SG")
        cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
        cmds.sets(b, e=True, forceElement=sg)
    cmds.select(*boxes)
    cmds.hyperShade(smn=True)
    assert sorted(cmds.ls(sl=True)) == ["blue", "red"]
