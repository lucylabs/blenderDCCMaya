"""Arnold for Maya (MtoA 5.6.4) layer: node tables, connections, Blender shader / light / render-settings mapping,
the mtoa Python API, Maya ASCII round trip and the Arnold menu operators. Values from Maya 2027.3 + MtoA (parity
3800-3892)."""

import math
import os
import tempfile
from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
ops = import_module(kit.MODULE + ".command_line.cmds_arnold_ops")
mtoa_api = import_module(kit.MODULE + ".command_line.mtoa_api")
ad = import_module(kit.MODULE + ".command_line.arnold_data")
ma_io = import_module(kit.MODULE + ".mel.ma_io")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)
    cmds.loadPlugin("mtoa", quiet=True)


def _mods():
    return mtoa_api.modules()


def _close(a, b, tol=1e-4):
    return all(abs(x - y) < tol for x, y in zip(a, b))


def _principled(mat):
    return next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')


def test_standard_surface_table_and_defaults():
    _new()
    n = cmds.shadingNode("aiStandardSurface", asShader=True)
    assert n == "aiStandardSurface1"
    assert cmds.nodeType(n) == "aiStandardSurface"
    assert cmds.nodeType(n, inherited=True) == ["THdependNode", "aiStandardSurface"]
    assert cmds.getAttr(n + ".base") == 1.0
    assert _close(cmds.getAttr(n + ".baseColor")[0], (0.8, 0.8, 0.8))
    assert cmds.getAttr(n + ".subsurfaceType") == 1
    assert cmds.listAttr(n, keyable=True) == ["normalCamera", "normalCameraX", "normalCameraY", "normalCameraZ"]
    assert cmds.listAttr(n)[:6] == ["message", "caching", "frozen", "isHistoricallyInteresting", "nodeState",
                                    "binMembership"]
    assert cmds.listConnections(n, c=True, p=True) == [n + ".message", "defaultShaderList1.shaders[6]"]
    assert cmds.attributeQuery("baseColor", node=n, shortName=True) == "base_color"
    assert cmds.attributeQuery("base", node=n, maximum=True) == [1.0]
    assert cmds.ls(sl=True) == [n]


def test_set_values_and_ranges():
    _new()
    n = cmds.shadingNode("aiStandardSurface", asShader=True)
    cmds.setAttr(n + ".metalness", 0.9)
    cmds.setAttr(n + ".base_color", 0.2, 0.4, 0.6)
    cmds.setAttr(n + ".specularRotation", 0.5)
    try:
        cmds.setAttr(n + ".base", 2.0)
        raised = False
    except RuntimeError:
        raised = True
    assert raised and cmds.getAttr(n + ".base") == 1.0
    cmds.setAttr(n + ".aovId1", "id_one", type="string")
    assert cmds.getAttr(n + ".aovId1") == "id_one"
    bsdf = _principled(bpy.data.materials[n])
    assert abs(bsdf.inputs["Metallic"].default_value - 0.9) < 1e-5
    assert _close(bsdf.inputs["Base Color"].default_value[:3], (0.2, 0.4, 0.6))
    assert abs(bsdf.inputs["Anisotropic Rotation"].default_value - 0.25) < 1e-5     # 0-1 = 180 degrees


def test_network_builds_blender_nodes():
    _new()
    sh = cmds.shadingNode("aiStandardSurface", asShader=True)
    img = cmds.shadingNode("aiImage", asTexture=True)
    cmds.setAttr(img + ".filename", "textures/missing_wood.png", type="string")
    nm = cmds.shadingNode("aiNormalMap", asUtility=True)
    cmds.connectAttr(img + ".outColor", sh + ".baseColor")
    cmds.connectAttr(img + ".outColor", nm + ".input")
    cmds.connectAttr(nm + ".outValue", sh + ".normalCamera")
    tree = bpy.data.materials[sh].node_tree
    types = {n.type for n in tree.nodes}
    assert 'TEX_IMAGE' in types and 'NORMAL_MAP' in types
    bsdf = _principled(bpy.data.materials[sh])
    assert bsdf.inputs["Base Color"].is_linked and bsdf.inputs["Normal"].is_linked
    assert cmds.listConnections(nm, c=True, p=True) == [
        nm + ".message", "defaultRenderUtilityList1.utilities[0]", nm + ".input", img + ".outColor",
        nm + ".outValue", sh + ".normalCamera"]
    assert cmds.isConnected(img + ".outColor", sh + ".baseColor")
    cmds.disconnectAttr(img + ".outColor", sh + ".baseColor")
    assert not cmds.isConnected(img + ".outColor", sh + ".baseColor")
    assert _close(cmds.getAttr(sh + ".baseColor")[0], (0.0, 0.0, 0.0))     # the last value the texture gave


def test_mix_shader_and_assignment():
    _new()
    cube = cmds.polyCube(n="box")[0]
    a = cmds.shadingNode("aiStandardSurface", asShader=True)
    b = cmds.shadingNode("aiLambert", asShader=True)
    mix = cmds.shadingNode("aiMixShader", asShader=True)
    cmds.connectAttr(a + ".outColor", mix + ".shader1")
    cmds.connectAttr(b + ".outColor", mix + ".shader2")
    cmds.setAttr(mix + ".mix", 0.3)
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=mix + "SG")
    cmds.connectAttr(mix + ".outColor", sg + ".surfaceShader")
    cmds.sets(cube, e=True, forceElement=sg)
    mat = bpy.data.materials[mix]
    mixes = [n for n in mat.node_tree.nodes if n.type == 'MIX_SHADER']
    assert mixes and abs(mixes[0].inputs[0].default_value - 0.3) < 1e-5
    assert bpy.data.objects["box"].material_slots[0].material is mat
    assert cmds.listConnections(sg + ".surfaceShader") == [mix]


def test_lights_and_world():
    _new()
    shape, tr = _mods()["mtoa.utils"].createLocator("aiAreaLight", asLight=True)
    assert (shape, tr) == ("|aiAreaLight1|aiAreaLightShape1", "aiAreaLight1")
    assert cmds.ls(sl=True) == ["aiAreaLight1"]
    assert cmds.sets("defaultLightSet", q=True) == ["aiAreaLight1"]
    cmds.setAttr("aiAreaLightShape1.intensity", 2.0)
    cmds.setAttr("aiAreaLightShape1.aiExposure", 1.0)
    light = bpy.data.objects["aiAreaLight1"].data
    assert light.type == 'AREA' and abs(light.energy - math.pi * 4.0) < 1e-4
    assert cmds.ls(lights=True) in (None, [])
    dome, _dtr = _mods()["mtoa.utils"].createLocator("aiSkyDomeLight", asLight=True)
    cmds.setAttr(dome.rsplit("|", 1)[-1] + ".intensity", 0.5)
    bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND')
    assert abs(bg.inputs["Strength"].default_value - 0.5) < 1e-6


def test_render_options_and_aovs():
    _new()
    m = _mods()
    m["mtoa.core"].createOptions()
    assert cmds.objExists("defaultArnoldRenderOptions")
    assert cmds.getAttr("defaultArnoldDisplayDriver.aiTranslator") == "maya"
    cmds.setAttr("defaultArnoldRenderOptions.AASamples", 5)
    cmds.setAttr("defaultArnoldRenderOptions.GIDiffuseDepth", 3)
    assert bpy.context.scene.cycles.samples == 25
    assert bpy.context.scene.cycles.diffuse_bounces == 3
    iface = m["mtoa.aovs"].AOVInterface()
    a = iface.addAOV("diffuse")
    z = iface.addAOV("Z")
    assert (a.node, a.index, z.index) == ("aiAOV_diffuse", 0, 1)
    assert cmds.getAttr(z.node + ".type") == 4
    vl = bpy.context.view_layer
    assert vl.use_pass_diffuse_direct and vl.use_pass_z
    iface.removeAOV("Z")
    assert [x.name for x in iface.getAOVs()] == ["diffuse"]
    assert cmds.getAttr("defaultArnoldRenderOptions.aovList", mi=True) == [0, 1]    # the element stays (Maya)
    assert not vl.use_pass_z


def test_mesh_ai_attributes_need_plugin():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)
    ops.set_loaded(False)
    cube = cmds.polyCube(n="box")[0]
    shape = cmds.listRelatives(cube, s=True)[0]
    assert not [a for a in (cmds.listAttr(shape) or []) if a.startswith("aiSubdiv")]
    cmds.loadPlugin("mtoa", quiet=True)
    assert "aiSubdivType" in cmds.listAttr(shape)
    cmds.setAttr(shape + ".aiSubdivType", 1)
    cmds.setAttr(shape + ".aiSubdivIterations", 2)
    mod = bpy.data.objects["box"].modifiers.get("Arnold Subdivision")
    assert mod is not None and mod.render_levels == 2 and not mod.show_viewport


def test_maya_ascii_round_trip():
    _new()
    cube = cmds.polyCube(n="box")[0]
    sh = cmds.shadingNode("aiStandardSurface", asShader=True, n="wood_mtl")
    cmds.setAttr(sh + ".coat", 0.5)
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name="wood_mtlSG")
    cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader")
    img = cmds.shadingNode("aiImage", asTexture=True, n="wood_tex")
    cmds.connectAttr(img + ".outColor", sh + ".baseColor")
    cmds.sets(cube, e=True, forceElement=sg)
    _mods()["mtoa.utils"].createLocator("aiAreaLight", asLight=True)
    path = os.path.join(tempfile.mkdtemp(prefix="arnold_ma_"), "scene.ma")
    ma_io.export_ma(path)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert 'createNode aiStandardSurface -n "wood_mtl";' in text and '"mtoa"' in text
    assert 'connectAttr "wood_tex.outColor" "wood_mtl.baseColor";' in text
    ma_io.open_ma(path)
    assert cmds.nodeType("wood_mtl") == "aiStandardSurface"
    assert cmds.getAttr("wood_mtl.coat") == 0.5
    assert cmds.listConnections("wood_mtl.baseColor") == ["wood_tex"]
    assert cmds.nodeType("aiAreaLightShape1") == "aiAreaLight"


def test_menu_operators():
    _new()
    bpy.ops.allset.arnold_create_node(node_type="aiFlat")
    assert cmds.nodeType("aiFlat1") == "aiFlat"
    assert cmds.listConnections("aiFlat1SG.surfaceShader") == ["aiFlat1"]
    bpy.ops.allset.arnold_create_node(node_type="aiPhotometricLight")
    assert bpy.data.objects["aiPhotometricLight1"].data.type == 'POINT'
    bpy.ops.allset.arnold_flush_caches(cache="textures")
    bpy.ops.allset.arnold_render_settings()
    assert cmds.getAttr("defaultRenderGlobals.currentRenderer") == "arnold"
    assert bpy.context.scene.render.engine == 'CYCLES'


def test_mtoa_modules_and_data():
    names = sorted(mtoa_api.install_modules({}))
    assert names == ["mtoa", "mtoa.aovs", "mtoa.core", "mtoa.utils"]
    assert ad.version() == "5.6.4"
    assert len(ad.types()) == 175
    assert ad.is_material("aiStandardSurface") and not ad.is_material("aiImage")
    assert ad.resolve("aiAreaLight", "aiExposure").name == "exposure"
