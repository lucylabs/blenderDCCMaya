"""Generate parity scenarios 3800-3899 (tag arnold): Arnold for Maya (MtoA 5.6.4, Arnold 7.5.4, the version the Maya
2027.3 bundle ships) node types, Arnold attributes on Maya nodes, shading networks and shading-group assignment,
Arnold lights, render options / drivers / filters / AOVs, and Maya ASCII files holding them.

Recording needs MtoA on MAYA_MODULE_PATH (~/apps/mtoa2027, unpacked from the Maya 2027 bundle's MtoA package;
run_maya.py adds it when the folder exists). Every scenario loads the plug-in itself (``loadPlugin mtoa``), like an
artist's script. Rows whose kit side is missing carry a ``todo`` header (added after the kit run).

    python3 tools/gen_arnold.py            # (re)writes scenarios/38??_ai_*.py, keeping existing todo headers
"""

import ast
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "scenarios")

PRE = '''import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)
'''

TABLE = '''

def node_table(n):
    """Everything listAttr / getAttr / nodeType / getClassification / listConnections say about node ``n``."""
    t = cmds.nodeType(n)
    attrs = cmds.listAttr(n) or []
    values = {}
    for a in attrs:
        if "." in a:
            continue
        try:
            values[a] = [cmds.getAttr(n + "." + a, type=True), cmds.getAttr(n + "." + a)]
        except Exception:
            values[a] = "error"
    return {"name": n, "type": t, "inherited": cmds.nodeType(n, inherited=True),
            "classification": cmds.getClassification(t), "all": attrs,
            "keyable": cmds.listAttr(n, keyable=True), "values": values,
            "connections": cmds.listConnections(n, c=True, p=True)}
'''

RANGES = '''

def ranges(n, attrs):
    """attributeQuery: short name, type, min / max / soft min / soft max, enum names of ``attrs`` on ``n``."""
    out = {}
    for a in attrs:
        r = [cmds.attributeQuery(a, node=n, shortName=True), cmds.attributeQuery(a, node=n, attributeType=True)]
        for e, v in (("minExists", "minimum"), ("maxExists", "maximum"), ("softMinExists", "softMin"),
                     ("softMaxExists", "softMax")):
            r.append(cmds.attributeQuery(a, node=n, **{v: True}) if cmds.attributeQuery(a, node=n, **{e: True})
                     else None)
        if r[1] == "enum":
            r.append(cmds.attributeQuery(a, node=n, listEnum=True))
        out[a] = r
    return out
'''

AI_ATTRS = '''

def ai_attrs(n):
    """The Arnold (ai*) attributes MtoA adds to Maya node ``n``: [names, {name: [type, value]}, keyable ai names]."""
    names = [a for a in (cmds.listAttr(n) or []) if a.startswith("ai")]
    values = {}
    for a in names:
        if "." in a:
            continue
        try:
            values[a] = [cmds.getAttr(n + "." + a, type=True), cmds.getAttr(n + "." + a)]
        except Exception:
            values[a] = "error"
    return [names, values, [a for a in (cmds.listAttr(n, keyable=True) or []) if a.startswith("ai")]]
'''

SHADER, TEXTURE, UTILITY = "asShader", "asTexture", "asUtility"


def _ident(t):
    return "out_" + t


def node_rows(types, how):
    """Scenario body: one ``out_<type>`` table per node type, made with shadingNode -<how> (or createNode)."""
    lines = []
    for t in types:
        if how == "create":
            lines.append(f'cmds.file(new=True, force=True)\nn = cmds.createNode("{t}")')
        else:
            lines.append(f'cmds.file(new=True, force=True)\nn = cmds.shadingNode("{t}", {how}=True)')
        lines.append(f'{_ident(t)} = node_table(n)\n{_ident(t)}["selection"] = cmds.ls(sl=True)')
    return "\n".join(lines) + "\n"


ROWS = {}       # name -> (description, parity dict, body)


def row(num, slug, desc, body, parity=None, helpers=(TABLE,)):
    ROWS[f"{num}_ai_{slug}"] = (desc, parity or {}, PRE + "".join(helpers) + "\n" + body)


# --- node tables -----------------------------------------------------------------------------------------------------
NODE_ROWS = [
    (3800, "standard_surface", ["aiStandardSurface"], SHADER),
    (3801, "standard_hair", ["aiStandardHair"], SHADER),
    (3802, "flat", ["aiFlat"], SHADER),
    (3803, "lambert", ["aiLambert"], SHADER),
    (3804, "toon", ["aiToon"], SHADER),
    (3805, "mix_shader", ["aiMixShader"], SHADER),
    (3806, "layer_shader", ["aiLayerShader"], SHADER),
    (3807, "matte_shaders", ["aiShadowMatte", "aiMatte"], SHADER),
    (3808, "car_paint_two_sided", ["aiCarPaint", "aiTwoSided"], SHADER),
    (3809, "utility_shaders", ["aiUtility", "aiWireframe", "aiAmbientOcclusion"], SHADER),
    (3810, "switch_shaders", ["aiRaySwitch", "aiSwitch", "aiPassthrough"], SHADER),
    (3811, "volume_shaders", ["aiStandardVolume", "aiFog", "aiAtmosphereVolume"], SHADER),
    (3812, "stylized_shaders", ["aiDiffuse", "aiFuzz", "aiRimLight", "aiSpecular", "aiToneZones"], SHADER),
    (3813, "legacy_shaders", ["aiOpenPBRSurface", "aiStandard", "aiHair", "aiSkin", "aiSky", "aiVolumeCollector"],
     SHADER),
    (3814, "other_shaders", ["aiClipGeo", "aiAxfShader", "aiMaterialXShader", "aiGaussianSplatShader"], SHADER),
    (3815, "image", ["aiImage"], TEXTURE),
    (3816, "noise", ["aiNoise", "aiCellNoise"], TEXTURE),
    (3817, "textures_a", ["aiCheckerboard", "aiCurvature", "aiFlakes"], TEXTURE),
    (3818, "textures_b", ["aiTriplanar", "aiThinFilm", "aiLine", "aiNearestPoints"], TEXTURE),
    (3819, "normal_map", ["aiNormalMap"], UTILITY),
    (3820, "bump", ["aiBump2d", "aiBump3d"], UTILITY),
    (3821, "ramps", ["aiRampRgb", "aiRampFloat"], UTILITY),
    (3822, "color_correct_range", ["aiColorCorrect", "aiRange", "aiClamp"], UTILITY),
    (3823, "layer_composite", ["aiLayerRgba", "aiLayerFloat", "aiComposite"], UTILITY),
    (3824, "facing_ratio_user_data", ["aiFacingRatio", "aiUserDataBool", "aiUserDataColor", "aiUserDataFloat",
                                      "aiUserDataInt", "aiUserDataString", "aiUserDataVec2", "aiUserDataVector"],
     UTILITY),
    (3825, "utilities_a", ["aiBlackbody", "aiCameraProjection", "aiColorConvert", "aiColorJitter", "aiComplexIor",
                           "aiDistance"], UTILITY),
    (3826, "utilities_b", ["aiMotionVector", "aiOslShader", "aiRoundCorners", "aiShuffle", "aiSpaceTransform",
                           "aiStateFloat", "aiStateInt", "aiStateVector"], UTILITY),
    (3827, "utilities_c", ["aiTraceSet", "aiUvProjection", "aiUvTransform", "aiVectorMap"], UTILITY),
    (3828, "math_a", ["aiAbs", "aiAdd", "aiAtan", "aiCompare", "aiCompareString", "aiComplement", "aiCross",
                      "aiDivide", "aiDot", "aiExp", "aiFraction", "aiIsFinite", "aiLength", "aiLog", "aiMax"],
     UTILITY),
    (3829, "math_b", ["aiMatrixInterpolate", "aiMatrixMultiplyVector", "aiMatrixTransform", "aiMin", "aiModulo",
                      "aiMultiply", "aiNegate", "aiNormalize", "aiPow", "aiRandom", "aiReciprocal", "aiSign", "aiSqrt",
                      "aiSubtract", "aiTrigo"], UTILITY),
    (3830, "conversion", ["aiColorToFloat", "aiFloatToInt", "aiFloatToMatrix", "aiFloatToRgba", "aiRgbToVector",
                          "aiRgbaToFloat", "aiShaderToRgba", "aiVectorToRgb"], UTILITY),
    (3831, "aov_utilities", ["aiReadFloat", "aiReadInt", "aiReadRGB", "aiReadRGBA", "aiWriteColor", "aiWriteFloat",
                             "aiWriteInt", "aiWriteRgba", "aiWriteVector", "cryptomatte"], UTILITY),
    (3832, "volume_utilities", ["aiCache", "aiVolumeSampleFloat", "aiVolumeSampleRgb"], UTILITY),
    (3833, "imagers", ["aiImagerColorCorrect", "aiImagerColorCurves", "aiImagerDenoiserNoice",
                       "aiImagerDenoiserOidn", "aiImagerDenoiserOptix", "aiImagerExposure", "aiImagerInference",
                       "aiImagerLensEffects", "aiImagerLightMixer", "aiImagerOverlay", "aiImagerShader",
                       "aiImagerTonemap", "aiImagerWhiteBalance"], "create"),
    (3834, "operators", ["aiCollection", "aiDisable", "aiIncludeGraph", "aiMaterialx", "aiMerge", "aiSetParameter",
                         "aiSetTransform", "aiStringReplace", "aiSwitchOperator"], "create"),
    (3835, "render_nodes", ["aiAOV", "aiAOVDriver", "aiAOVFilter", "aiLookSwitch", "aiOptions"], "create"),
    (3836, "physical_sky", ["aiPhysicalSky"], TEXTURE),
    (3837, "light_filters", ["aiBarndoor", "aiGobo", "aiLightDecay", "aiLightBlocker"], "create"),
]
for num, slug, types, how in NODE_ROWS:
    made = "createNode" if how == "create" else f"shadingNode -{how}"
    row(num, slug, f"Arnold {', '.join(types)}: {made}; listAttr / keyable / getAttr type and value of every "
                   f"attribute, nodeType -inherited, getClassification, connections, selection.",
        node_rows(types, how))

# --- attribute ranges / short names / enums --------------------------------------------------------------------------
row(3838, "ranges_surface",
    "aiStandardSurface / aiStandardHair / aiToon / aiLayerShader: attributeQuery short name, type, hard and soft "
    "ranges, enum names of every attribute.",
    '''for t in ("aiStandardSurface", "aiStandardHair", "aiToon", "aiLayerShader"):
    cmds.file(new=True, force=True)
    n = cmds.shadingNode(t, asShader=True)
    globals()["out_" + t] = ranges(n, [a for a in cmds.listAttr(n) if "." not in a])
''', helpers=(RANGES,))
row(3839, "ranges_textures",
    "aiImage / aiNoise / aiRampRgb / aiColorCorrect / aiRange / aiNormalMap / aiBump2d / aiTriplanar / "
    "aiCellNoise / aiCurvature / aiAmbientOcclusion / aiFacingRatio / aiUserDataColor: attributeQuery ranges, short "
    "names, enums.",
    '''for t, how in (("aiImage", "asTexture"), ("aiNoise", "asTexture"), ("aiRampRgb", "asUtility"),
               ("aiColorCorrect", "asUtility"), ("aiRange", "asUtility"), ("aiNormalMap", "asUtility"),
               ("aiBump2d", "asUtility"), ("aiTriplanar", "asTexture"), ("aiCellNoise", "asTexture"),
               ("aiCurvature", "asTexture"), ("aiAmbientOcclusion", "asShader"), ("aiFacingRatio", "asUtility"),
               ("aiUserDataColor", "asUtility")):
    cmds.file(new=True, force=True)
    n = cmds.shadingNode(t, **{how: True})
    globals()["out_" + t] = ranges(n, [a for a in cmds.listAttr(n) if "." not in a])
''', helpers=(RANGES,))

# --- values, assignment, networks --------------------------------------------------------------------------------------
row(3840, "standard_surface_set",
    "aiStandardSurface: setAttr of every parameter group (base, specular, transmission, subsurface, coat, sheen, "
    "emission, thin film, geometry / opacity, AOV ids), read back with getAttr.",
    '''n = cmds.shadingNode("aiStandardSurface", asShader=True)
vals = {"base": 0.6, "baseColor": (0.2, 0.4, 0.6), "diffuseRoughness": 0.3, "metalness": 0.9, "specular": 0.7,
        "specularColor": (1.0, 0.9, 0.8), "specularRoughness": 0.45, "specularIOR": 1.33, "specularAnisotropy": 0.5,
        "specularRotation": 0.25, "transmission": 0.4, "transmissionColor": (0.9, 1.0, 0.9),
        "transmissionDepth": 2.0, "transmissionScatter": (0.1, 0.2, 0.3), "transmissionScatterAnisotropy": -0.2,
        "transmissionDispersion": 20.0, "transmissionExtraRoughness": 0.1, "subsurface": 0.5,
        "subsurfaceColor": (1.0, 0.5, 0.4), "subsurfaceRadius": (1.0, 0.35, 0.2), "subsurfaceScale": 0.25,
        "subsurfaceAnisotropy": 0.3, "subsurfaceType": 2, "sheen": 0.3, "sheenColor": (0.8, 0.8, 1.0),
        "sheenRoughness": 0.6, "thinWalled": True, "coat": 1.0, "coatColor": (0.9, 0.9, 0.7), "coatRoughness": 0.05,
        "coatIOR": 1.6, "coatAnisotropy": 0.2, "coatRotation": 0.1, "coatAffectColor": 0.5,
        "coatAffectRoughness": 0.4, "thinFilmThickness": 350.0, "thinFilmIOR": 1.4, "emission": 0.8,
        "emissionColor": (1.0, 0.6, 0.2), "opacity": (0.5, 0.5, 0.5), "caustics": True,
        "internalReflections": False, "exitToBackground": True, "indirectDiffuse": 0.5, "indirectSpecular": 0.25,
        "dielectricPriority": 2, "transmitAovs": True, "aovId1": "id_one", "id1": (1.0, 0.0, 0.0),
        "aiEnableMatte": True, "aiMatteColor": (0.1, 0.2, 0.3, 0.4)}
for a, v in vals.items():
    if isinstance(v, str):
        cmds.setAttr(n + "." + a, v, type="string")
    elif isinstance(v, tuple):
        cmds.setAttr(n + "." + a, *v)
    else:
        cmds.setAttr(n + "." + a, v)
out_values = {a: cmds.getAttr(n + "." + a) for a in vals}
out_children = [cmds.getAttr(n + ".baseColorG"), cmds.getAttr(n + ".subsurfaceRadiusB"),
                cmds.getAttr(n + ".aiMatteColorA")]
cmds.setAttr(n + ".specularColorR", 0.25)
out_child_set = cmds.getAttr(n + ".specularColor")
''', helpers=())
row(3841, "range_errors",
    "aiStandardSurface / aiImage: setAttr past a hard maximum / below a hard minimum (an error, value kept), past "
    "a soft maximum (allowed), an enum past its last value, short names (base_color, specular_roughness).",
    '''n = cmds.shadingNode("aiStandardSurface", asShader=True)
out_errors = []
for a, v in (("base", 2.0), ("base", -1.0), ("specularRoughness", 1.5), ("subsurfaceType", 5),
             ("emission", 4.0), ("specularIOR", 10.0), ("coatIOR", 0.5), ("thinFilmThickness", 5000.0)):
    try:
        cmds.setAttr(n + "." + a, v)
        out_errors.append([a, v, "ok", cmds.getAttr(n + "." + a)])
    except RuntimeError:
        out_errors.append([a, v, "error", cmds.getAttr(n + "." + a)])
cmds.setAttr(n + ".base_color", 0.1, 0.2, 0.3)
cmds.setAttr(n + ".specular_roughness", 0.7)
out_short = [cmds.getAttr(n + ".baseColor"), cmds.getAttr(n + ".specularRoughness"),
             cmds.getAttr(n + ".base_color"), cmds.getAttr(n + ".specular_roughness")]
img = cmds.shadingNode("aiImage", asTexture=True)
cmds.setAttr(img + ".filename", "textures/brick.png", type="string")
cmds.setAttr(img + ".multiply", 0.5, 0.5, 0.5)
out_image = [cmds.getAttr(img + ".filename"), cmds.getAttr(img + ".multiply"), cmds.getAttr(img + ".colorSpace"),
             cmds.getAttr(img + ".uvset"), cmds.getAttr(img + ".filter"), cmds.getAttr(img + ".swrap")]
''', helpers=())
row(3842, "assign_object",
    "aiStandardSurface with its shading group (sets -renderable -noSurfaceShader -empty, outColor -> surfaceShader), "
    "assigned to a cube (sets -forceElement); shading-group / material queries.",
    '''cube = cmds.polyCube(n="box")[0]
sh = cmds.shadingNode("aiStandardSurface", asShader=True, n="red_mtl")
cmds.setAttr(sh + ".baseColor", 0.8, 0.1, 0.1)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=sh + "SG")
cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader", force=True)
cmds.sets(cube, edit=True, forceElement=sg)
out_sg = sg
out_sg_conns = cmds.listConnections(sg + ".surfaceShader", c=True, p=True)
out_sh_conns = cmds.listConnections(sh, c=True, p=True)
out_shape_sgs = cmds.listConnections(cmds.listRelatives(cube, s=True)[0], type="shadingEngine")
out_members = cmds.sets(sg, q=True)
out_mats = cmds.ls(materials=True)
out_sgs = cmds.ls(type="shadingEngine")
out_ai = cmds.ls(type="aiStandardSurface")
''', parity={"dump": ["materials"]}, helpers=())
row(3843, "assign_faces",
    "Two Arnold shaders (aiStandardSurface, aiLambert) assigned to faces of one cube, an aiFlat to a sphere; "
    "per-face materials.",
    '''cube = cmds.polyCube(n="box")[0]
ball = cmds.polySphere(n="ball", sx=8, sy=6)[0]
mats = []
for t, name, col in (("aiStandardSurface", "metal", (0.9, 0.9, 0.9)), ("aiLambert", "clay", (0.6, 0.3, 0.2)),
                     ("aiFlat", "flat", (0.1, 0.8, 0.1))):
    sh = cmds.shadingNode(t, asShader=True, n=name)
    cmds.setAttr(sh + (".baseColor" if t == "aiStandardSurface" else ".Kd_color" if t == "aiLambert" else ".color"),
                 *col)
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=name + "SG")
    cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader")
    mats.append(sg)
cmds.sets(cube + ".f[0:2]", e=True, forceElement=mats[0])
cmds.sets(cube + ".f[3:5]", e=True, forceElement=mats[1])
cmds.sets(ball, e=True, forceElement=mats[2])
out_members = [sorted(cmds.sets(sg, q=True) or []) for sg in mats]
out_values = [cmds.getAttr("clay.Kd_color"), cmds.getAttr("flat.color")]
''', parity={"dump": ["materials"]}, helpers=())
row(3844, "network_image_normal",
    "aiImage -> aiStandardSurface.baseColor, aiImage -> aiNormalMap -> normalCamera, aiImage.outColorR -> "
    "specularRoughness; listConnections and listHistory of the shading group.",
    '''sh = cmds.shadingNode("aiStandardSurface", asShader=True)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=sh + "SG")
cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader")
col = cmds.shadingNode("aiImage", asTexture=True, n="diffuse_tex")
cmds.setAttr(col + ".filename", "textures/wood_diffuse.png", type="string")
nrm = cmds.shadingNode("aiImage", asTexture=True, n="normal_tex")
cmds.setAttr(nrm + ".filename", "textures/wood_normal.png", type="string")
cmds.setAttr(nrm + ".colorSpace", "Raw", type="string")
rough = cmds.shadingNode("aiImage", asTexture=True, n="rough_tex")
nm = cmds.shadingNode("aiNormalMap", asUtility=True)
cmds.connectAttr(col + ".outColor", sh + ".baseColor")
cmds.connectAttr(nrm + ".outColor", nm + ".input")
cmds.connectAttr(nm + ".outValue", sh + ".normalCamera")
cmds.connectAttr(rough + ".outColorR", sh + ".specularRoughness")
cmds.setAttr(nm + ".strength", 0.5)
out_conns = sorted(cmds.listConnections(sh, c=True, p=True, s=True, d=False))
out_dst = cmds.listConnections(col, s=False, d=True, p=True)
out_nm = cmds.listConnections(nm, c=True, p=True)
out_hist = sorted(cmds.listHistory(sg) or [])
out_src = cmds.listConnections(sh + ".baseColor", s=True, d=False)
out_conn = [cmds.isConnected(col + ".outColor", sh + ".baseColor"), cmds.isConnected(nm + ".outValue",
                                                                                     sh + ".baseColor")]
cmds.disconnectAttr(rough + ".outColorR", sh + ".specularRoughness")
out_after = [cmds.listConnections(sh + ".specularRoughness"), cmds.getAttr(sh + ".specularRoughness")]
''', helpers=())
row(3845, "network_noise_cc",
    "aiNoise -> aiColorCorrect -> aiStandardSurface.baseColor, aiRange -> coatRoughness, aiBump2d (bumpMap from "
    "aiCellNoise) -> normalCamera, aiCurvature -> aiRampRgb.input.",
    '''sh = cmds.shadingNode("aiStandardSurface", asShader=True)
noise = cmds.shadingNode("aiNoise", asTexture=True)
cc = cmds.shadingNode("aiColorCorrect", asUtility=True)
rng = cmds.shadingNode("aiRange", asUtility=True)
cell = cmds.shadingNode("aiCellNoise", asTexture=True)
bump = cmds.shadingNode("aiBump2d", asUtility=True)
curv = cmds.shadingNode("aiCurvature", asTexture=True)
ramp = cmds.shadingNode("aiRampRgb", asUtility=True)
cmds.setAttr(noise + ".octaves", 4)
cmds.setAttr(noise + ".color1", 0.1, 0.1, 0.1)
cmds.setAttr(cc + ".saturation", 0.5)
cmds.setAttr(cc + ".gamma", 1.2)
cmds.setAttr(rng + ".outputMax", 0.4)
cmds.setAttr(bump + ".bumpHeight", 0.2)
cmds.connectAttr(noise + ".outColor", cc + ".input")
cmds.connectAttr(cc + ".outColor", sh + ".baseColor")
cmds.connectAttr(noise + ".outColor", rng + ".input")
cmds.connectAttr(rng + ".outColorR", sh + ".coatRoughness")
cmds.connectAttr(cell + ".outColorR", bump + ".bumpMap")
cmds.connectAttr(bump + ".outValue", sh + ".normalCamera")
cmds.connectAttr(curv + ".outColorR", ramp + ".input")
cmds.connectAttr(ramp + ".outColor", sh + ".sheenColor")
out_conns = sorted(cmds.listConnections(sh, c=True, p=True, s=True, d=False))
out_all = {x: cmds.listConnections(x, c=True, p=True) for x in (noise, cc, rng, cell, bump, curv, ramp)}
out_textures = cmds.ls(textures=True)
out_utils = sorted(cmds.ls(type=["aiColorCorrect", "aiRange", "aiBump2d", "aiRampRgb"]))
''', helpers=())
row(3846, "mix_shader",
    "aiMixShader of two aiStandardSurface (shader1 / shader2, mix 0.3, mode), assigned to a sphere.",
    '''ball = cmds.polySphere(n="ball", sx=8, sy=6)[0]
a = cmds.shadingNode("aiStandardSurface", asShader=True, n="gold")
cmds.setAttr(a + ".metalness", 1.0)
cmds.setAttr(a + ".baseColor", 1.0, 0.77, 0.34)
b = cmds.shadingNode("aiStandardSurface", asShader=True, n="paint")
cmds.setAttr(b + ".baseColor", 0.1, 0.2, 0.7)
mix = cmds.shadingNode("aiMixShader", asShader=True)
cmds.connectAttr(a + ".outColor", mix + ".shader1")
cmds.connectAttr(b + ".outColor", mix + ".shader2")
cmds.setAttr(mix + ".mix", 0.3)
cmds.setAttr(mix + ".mode", 1)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=mix + "SG")
cmds.connectAttr(mix + ".outColor", sg + ".surfaceShader")
cmds.sets(ball, e=True, forceElement=sg)
out_mix = [cmds.getAttr(mix + ".mix"), cmds.getAttr(mix + ".mode"), cmds.getAttr(mix + ".shader1"),
           cmds.getAttr(mix + ".shader2")]
out_conns = sorted(cmds.listConnections(mix, c=True, p=True))
out_members = cmds.sets(sg, q=True)
''', parity={"dump": ["materials"]}, helpers=())
row(3847, "layer_shader",
    "aiLayerShader: two layers (input1 / input2 from aiStandardSurface, mix1 / mix2, enable flags), layer names.",
    '''a = cmds.shadingNode("aiStandardSurface", asShader=True, n="base_mtl")
b = cmds.shadingNode("aiStandardSurface", asShader=True, n="dirt_mtl")
lay = cmds.shadingNode("aiLayerShader", asShader=True)
cmds.connectAttr(a + ".outColor", lay + ".input1")
cmds.connectAttr(b + ".outColor", lay + ".input2")
cmds.setAttr(lay + ".mix2", 0.4)
cmds.setAttr(lay + ".enable3", False)
cmds.setAttr(lay + ".name1", "base", type="string")
cmds.setAttr(lay + ".name2", "dirt", type="string")
out_values = {x: cmds.getAttr(lay + "." + x) for x in ("mix1", "mix2", "enable1", "enable2", "enable3", "name1",
                                                         "name2", "input1", "input2", "input3")}
out_conns = sorted(cmds.listConnections(lay, c=True, p=True))
''', helpers=())
row(3848, "ramp_rgb",
    "aiRampRgb ramp multi: default points (getAttr -multiIndices), set positions / colours / interpolation, add a "
    "third point, removeMultiInstance; aiRampFloat the same.",
    '''r = cmds.shadingNode("aiRampRgb", asUtility=True)
out_default = [cmds.getAttr(r + ".ramp", mi=True), cmds.getAttr(r + ".type"), cmds.getAttr(r + ".input")]
out_points = [[cmds.getAttr("%s.ramp[%d].ramp_Position" % (r, i)), cmds.getAttr("%s.ramp[%d].ramp_Color" % (r, i)),
               cmds.getAttr("%s.ramp[%d].ramp_Interp" % (r, i))] for i in (cmds.getAttr(r + ".ramp", mi=True) or [])]
cmds.setAttr(r + ".ramp[0].ramp_Color", 1, 0, 0, type="double3")
cmds.setAttr(r + ".ramp[1].ramp_Position", 0.8)
cmds.setAttr(r + ".ramp[2].ramp_Position", 0.5)
cmds.setAttr(r + ".ramp[2].ramp_Color", 0, 1, 0, type="double3")
cmds.setAttr(r + ".ramp[2].ramp_Interp", 0)
cmds.setAttr(r + ".type", 3)
out_set = [cmds.getAttr(r + ".ramp", mi=True), cmds.getAttr(r + ".ramp[2].ramp_Color"),
           cmds.getAttr(r + ".ramp[1].ramp_Position"), cmds.getAttr(r + ".ramp[2].ramp_Interp"),
           cmds.getAttr(r + ".type")]
cmds.removeMultiInstance(r + ".ramp[1]", b=True)
out_removed = cmds.getAttr(r + ".ramp", mi=True)
f = cmds.shadingNode("aiRampFloat", asUtility=True)
out_float = [cmds.getAttr(f + ".ramp", mi=True)] + [
    [cmds.getAttr("%s.ramp[%d].ramp_Position" % (f, i)), cmds.getAttr("%s.ramp[%d].ramp_FloatValue" % (f, i))]
    for i in (cmds.getAttr(f + ".ramp", mi=True) or [])]
''', helpers=())
row(3849, "maya_shader_ai_attrs",
    "Arnold attributes MtoA adds to Maya's own shaders and shading group (standardSurface, openPBRSurface, lambert, "
    "blinn, shadingEngine aiCustomAOVs, file, displacementShader); set aiSubsurfaceType / aiEnableMatte.",
    '''out_tables = {}
for t, how in (("standardSurface", "asShader"), ("openPBRSurface", "asShader"), ("lambert", "asShader"),
               ("blinn", "asShader"), ("file", "asTexture"), ("displacementShader", "asShader")):
    n = cmds.shadingNode(t, **{how: True})
    out_tables[t] = ai_attrs(n)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name="customSG")
out_tables["shadingEngine"] = ai_attrs(sg)
ss = cmds.ls(type="standardSurface")[-1]
cmds.setAttr(ss + ".aiSubsurfaceType", 0)
cmds.setAttr(ss + ".aiEnableMatte", True)
out_set = [cmds.getAttr(ss + ".aiSubsurfaceType"), cmds.getAttr(ss + ".aiEnableMatte")]
''', helpers=(AI_ATTRS,))
row(3850, "mesh_ai_attrs",
    "Arnold attributes on mesh, NURBS curve and surface shapes (aiSubdivType / Iterations, aiOpaque, visibility, "
    "aiDispHeight, curve aiRenderCurve ...), defaults and setAttr.",
    '''cube = cmds.polyCube(n="box")[0]
shape = cmds.listRelatives(cube, s=True)[0]
out_mesh = ai_attrs(shape)
for a, v in (("aiSubdivType", 1), ("aiSubdivIterations", 2), ("aiOpaque", False), ("aiDispHeight", 0.5),
             ("aiVisibleInDiffuseReflection", False), ("aiSelfShadows", False), ("aiMatte", True),
             ("aiDispZeroValue", 0.1), ("aiSubdivAdaptiveMetric", 2)):
    cmds.setAttr(shape + "." + a, v)
out_mesh_set = {a: cmds.getAttr(shape + "." + a) for a in ("aiSubdivType", "aiSubdivIterations", "aiOpaque",
                                                            "aiDispHeight", "aiVisibleInDiffuseReflection",
                                                            "aiSelfShadows", "aiMatte", "aiDispZeroValue",
                                                            "aiSubdivAdaptiveMetric")}
crv = cmds.circle(n="ring")[0]
cshape = cmds.listRelatives(crv, s=True)[0]
out_curve = ai_attrs(cshape)
cmds.setAttr(cshape + ".aiRenderCurve", True)
cmds.setAttr(cshape + ".aiCurveWidth", 0.25)
out_curve_set = [cmds.getAttr(cshape + ".aiRenderCurve"), cmds.getAttr(cshape + ".aiCurveWidth")]
srf = cmds.sphere(n="dome")[0]
out_surface = ai_attrs(cmds.listRelatives(srf, s=True)[0])
''', helpers=(AI_ATTRS,))
row(3851, "camera_ai_attrs",
    "Arnold attributes on camera shapes (persp and a new camera): aiTranslator, aperture / shutter / filtermap "
    "attributes, defaults and setAttr.",
    '''out_persp = ai_attrs("perspShape")
cam = cmds.camera()
out_cam = ai_attrs(cam[1])
cmds.setAttr(cam[1] + ".aiTranslator", "orthographic", type="string")
cmds.setAttr(cam[1] + ".aiShutterStart", 0.25)
cmds.setAttr(cam[1] + ".aiApertureSize", 0.5)
cmds.setAttr(cam[1] + ".aiEnableDOF", True)
out_cam_set = [cmds.getAttr(cam[1] + ".aiTranslator"), cmds.getAttr(cam[1] + ".aiShutterStart"),
               cmds.getAttr(cam[1] + ".aiApertureSize"), cmds.getAttr(cam[1] + ".aiEnableDOF")]
''', helpers=(AI_ATTRS,))
row(3852, "displacement",
    "aiNoise -> displacementShader -> shading group displacementShader of an aiStandardSurface; mesh aiDispHeight / "
    "aiSubdiv settings.",
    '''plane = cmds.polyPlane(n="ground", sx=4, sy=4)[0]
sh = cmds.shadingNode("aiStandardSurface", asShader=True)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=sh + "SG")
cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader")
noise = cmds.shadingNode("aiNoise", asTexture=True)
disp = cmds.shadingNode("displacementShader", asShader=True)
cmds.connectAttr(noise + ".outColorR", disp + ".displacement")
cmds.connectAttr(disp + ".displacement", sg + ".displacementShader")
cmds.sets(plane, e=True, forceElement=sg)
shape = cmds.listRelatives(plane, s=True)[0]
cmds.setAttr(shape + ".aiSubdivType", 1)
cmds.setAttr(shape + ".aiSubdivIterations", 3)
cmds.setAttr(shape + ".aiDispHeight", 0.2)
out_conns = sorted(cmds.listConnections(sg, c=True, p=True, s=True, d=False))
out_disp = cmds.listConnections(disp, c=True, p=True)
out_shape = [cmds.getAttr(shape + "." + a) for a in ("aiSubdivType", "aiSubdivIterations", "aiDispHeight")]
''', parity={"dump": ["materials"]}, helpers=())

row(3853, "maya_file_texture",
    "A Maya file texture (with its place2dTexture, the Hypershade way) on aiStandardSurface.baseColor and its "
    "outAlpha on opacity: connections both ways, getAttr of the connected plugs.",
    '''sh = cmds.shadingNode("aiStandardSurface", asShader=True)
f = cmds.shadingNode("file", asTexture=True, isColorManaged=True)
p = cmds.shadingNode("place2dTexture", asUtility=True)
cmds.connectAttr(p + ".outUV", f + ".uvCoord")
cmds.connectAttr(p + ".outUvFilterSize", f + ".uvFilterSize")
cmds.setAttr(f + ".fileTextureName", "textures/brick.png", type="string")
cmds.connectAttr(f + ".outColor", sh + ".baseColor")
cmds.connectAttr(f + ".outAlpha", sh + ".specularRoughness")
out_sh = sorted(cmds.listConnections(sh, c=True, p=True, s=True, d=False))
out_file = sorted(cmds.listConnections(f, c=True, p=True, s=False, d=True))
out_src = [cmds.listConnections(sh + ".baseColor", p=True), cmds.listConnections(sh + ".specularRoughness")]
out_types = cmds.listConnections(sh, s=True, d=False, t="file")
''', helpers=())
row(3854, "rename_delete",
    "Rename an aiStandardSurface and its aiImage (connections follow), delete the texture (its connection goes, the "
    "shader keeps the last value), delete the shader; ls -type / -materials after each.",
    '''sh = cmds.shadingNode("aiStandardSurface", asShader=True)
img = cmds.shadingNode("aiImage", asTexture=True)
cmds.connectAttr(img + ".outColor", sh + ".baseColor")
sh2 = cmds.rename(sh, "skin_mtl")
img2 = cmds.rename(img, "skin_tex")
out_names = [sh2, img2]
out_conns = cmds.listConnections(sh2, c=True, p=True, s=True, d=False)
out_ls = [cmds.ls(type="aiStandardSurface"), cmds.ls(type="aiImage"), cmds.ls(materials=True)]
cmds.delete(img2)
out_after_tex = [cmds.listConnections(sh2, s=True, d=False), cmds.getAttr(sh2 + ".baseColor"),
                 cmds.objExists("skin_tex"), cmds.ls(textures=True)]
cmds.delete(sh2)
out_after_sh = [cmds.objExists("skin_mtl"), cmds.ls(type="aiStandardSurface"), cmds.ls(materials=True)]
''', helpers=())
row(3855, "duplicate_network",
    "Edit > Duplicate of an aiStandardSurface (duplicate) and of its network (duplicate -upstreamNodes): names, "
    "values and connections of the copies.",
    '''sh = cmds.shadingNode("aiStandardSurface", asShader=True)
cmds.setAttr(sh + ".metalness", 0.7)
img = cmds.shadingNode("aiImage", asTexture=True)
cmds.connectAttr(img + ".outColor", sh + ".baseColor")
d1 = cmds.duplicate(sh)
out_d1 = [d1, cmds.getAttr(d1[0] + ".metalness"), cmds.listConnections(d1[0], s=True, d=False)]
d2 = cmds.duplicate(sh, upstreamNodes=True)
out_d2 = [d2, cmds.listConnections(d2[0], c=True, p=True, s=True, d=False)]
out_ls = [cmds.ls(type="aiStandardSurface"), cmds.ls(type="aiImage")]
''', helpers=())
# --- lights --------------------------------------------------------------------------------------------------------------
LIGHT_TABLE = '''

def light_table(shape):
    tr = cmds.listRelatives(shape, parent=True)[0]
    t = node_table(shape)
    t["transform"] = tr
    t["light_sets"] = sorted(cmds.listSets(object=tr) or [])
    t["lights"] = cmds.ls(lights=True)
    return t
'''
for num, slug, t in ((3860, "area_light", "aiAreaLight"), (3861, "sky_dome_light", "aiSkyDomeLight"),
                     (3862, "photometric_light", "aiPhotometricLight"), (3863, "light_portal", "aiLightPortal")):
    row(num, slug, f"Arnold > Lights > {t} (mtoa.utils.createLocator, the menu's call): names, shape table, "
                   f"defaultLightSet / light list, selection.",
        f'''import mtoa.utils

out_made = mtoa.utils.createLocator("{t}", asLight=True)
out_sel = cmds.ls(sl=True)
out_table = light_table(cmds.ls(type="{t}")[0])
out_lightset = cmds.sets("defaultLightSet", q=True)
''', helpers=(TABLE, LIGHT_TABLE))
row(3864, "mesh_light",
    "Arnold > Lights > Mesh Light on a selected cube (mtoa.utils.createMeshLight): light_pCube1 / its shape, inMesh "
    "connection, original mesh visibility, attributes.",
    '''import mtoa.utils

cube = cmds.polyCube()[0]
cmds.select(cube)
out_made = mtoa.utils.createMeshLight()
out_sel = cmds.ls(sl=True)
out_table = light_table(cmds.ls(type="aiMeshLight")[0])
out_mesh_vis = cmds.getAttr("pCubeShape1.visibility")
out_children = cmds.listRelatives(cube, c=True)
''', helpers=(TABLE, LIGHT_TABLE))
row(3865, "lights_shading_node",
    "aiAreaLight / aiSkyDomeLight / aiPhotometricLight made with shadingNode -asLight (a script's way): names "
    "(transform1 ...), selection, defaultLightSet.",
    '''out_made = []
for t in ("aiAreaLight", "aiSkyDomeLight", "aiPhotometricLight"):
    out_made.append([cmds.shadingNode(t, asLight=True), cmds.ls(sl=True)])
out_lightset = sorted(cmds.sets("defaultLightSet", q=True))
out_types = sorted(cmds.ls(type=["aiAreaLight", "aiSkyDomeLight", "aiPhotometricLight"]))
out_parents = [cmds.listRelatives(s, parent=True) for s in out_types]
''', helpers=())
row(3866, "light_values",
    "aiAreaLight values: intensity / exposure / color / normalize / samples / spread / resolution / cast shadows, "
    "translate and rotate of its transform; aiSkyDomeLight with an aiPhysicalSky on color and format / resolution.",
    '''import mtoa.utils

shape, tr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
cmds.setAttr(tr + ".translate", 0, 5, 2)
cmds.setAttr(tr + ".rotateX", -60)
cmds.setAttr(tr + ".scale", 2, 2, 2)
for a, v in (("intensity", 4.0), ("aiExposure", 3.0), ("aiNormalize", False), ("aiSamples", 3), ("aiSpread", 0.5),
             ("aiResolution", 256), ("aiCastShadows", False), ("aiCastVolumetricShadows", False),
             ("aiShadowDensity", 0.5), ("aiDiffuse", 0.8), ("aiSpecular", 0.6), ("aiSss", 0.4),
             ("aiIndirect", 0.9), ("aiVolume", 0.3), ("aiMaxBounces", 4), ("aiRoundness", 0.25), ("aiSoftEdge", 0.1)):
    cmds.setAttr(shape + "." + a, v)
cmds.setAttr(shape + ".color", 1.0, 0.8, 0.6)
cmds.setAttr(shape + ".aiShadowColor", 0.1, 0.0, 0.2)
out_area = {a: cmds.getAttr(shape + "." + a) for a in ("intensity", "aiExposure", "aiNormalize", "aiSamples",
                                                         "aiSpread", "aiResolution", "aiCastShadows", "color",
                                                         "aiShadowColor", "aiRoundness", "aiSoftEdge", "aiMaxBounces")}
out_xform = [cmds.getAttr(tr + ".translate"), cmds.getAttr(tr + ".rotate"), cmds.getAttr(tr + ".scale")]
dome, dtr = mtoa.utils.createLocator("aiSkyDomeLight", asLight=True)
sky = cmds.shadingNode("aiPhysicalSky", asTexture=True)
cmds.setAttr(sky + ".elevation", 30.0)
cmds.setAttr(sky + ".azimuth", 120.0)
cmds.setAttr(sky + ".turbidity", 4.0)
cmds.connectAttr(sky + ".outColor", dome + ".color")
cmds.setAttr(dome + ".format", 2)
cmds.setAttr(dome + ".resolution", 2048)
cmds.setAttr(dome + ".aiExposure", 1.0)
out_dome = [cmds.getAttr(dome + ".format"), cmds.getAttr(dome + ".resolution"), cmds.getAttr(dome + ".aiExposure"),
            cmds.listConnections(dome + ".color", p=True), cmds.getAttr(sky + ".elevation")]
''', helpers=())
row(3867, "maya_lights_ai_attrs",
    "Arnold attributes on Maya's lights (point, spot, directional, area, volume, ambient): ai* names, defaults "
    "(aiExposure, aiSamples, aiNormalize, aiRadius, aiAngle ...) and setAttr.",
    '''out_tables = {}
for t, fn in (("pointLight", lambda: cmds.pointLight()), ("spotLight", lambda: cmds.spotLight()),
              ("directionalLight", lambda: cmds.directionalLight()),
              ("areaLight", lambda: cmds.shadingNode("areaLight", asLight=True)),
              ("volumeLight", lambda: cmds.shadingNode("volumeLight", asLight=True)),
              ("ambientLight", lambda: cmds.ambientLight())):
    n = fn()
    if cmds.nodeType(n) == "transform":
        n = cmds.listRelatives(n, s=True)[0]
    out_tables[t] = ai_attrs(n)
pl = cmds.ls(type="pointLight")[0]
sl = cmds.ls(type="spotLight")[0]
dl = cmds.ls(type="directionalLight")[0]
al = cmds.ls(type="areaLight")[0]
for n, a, v in ((pl, "aiExposure", 2.0), (pl, "aiRadius", 0.5), (pl, "aiSamples", 4), (pl, "aiNormalize", False),
                (sl, "aiExposure", 1.5), (sl, "aiRoundness", 0.3), (sl, "aiLensRadius", 0.2), (dl, "aiAngle", 1.5),
                (dl, "aiExposure", 0.5), (al, "aiExposure", 4.0), (al, "aiSpread", 0.25), (al, "aiNormalize", False)):
    cmds.setAttr(n + "." + a, v)
out_set = [cmds.getAttr(n + "." + a) for n, a in ((pl, "aiExposure"), (pl, "aiRadius"), (pl, "aiSamples"),
                                                   (pl, "aiNormalize"), (sl, "aiRoundness"), (sl, "aiLensRadius"),
                                                   (dl, "aiAngle"), (al, "aiSpread"), (al, "aiNormalize"))]
''', helpers=(AI_ATTRS,))
row(3868, "light_filters",
    "Light filters on lights: aiLightBlocker / aiBarndoor / aiGobo / aiLightDecay connected to aiFilters[] of a "
    "spotLight and an aiAreaLight (the Attribute Editor's Light Filters add), connections.",
    '''import mtoa.utils

cmds.spotLight()
spot = cmds.ls(type="spotLight")[0]
area, tr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
blk = cmds.createNode("aiLightBlocker")
barn = cmds.createNode("aiBarndoor")
gobo = cmds.createNode("aiGobo")
decay = cmds.createNode("aiLightDecay")
cmds.connectAttr(barn + ".message", spot + ".aiFilters[0]")
cmds.connectAttr(gobo + ".message", spot + ".aiFilters[1]")
cmds.connectAttr(blk + ".message", area + ".aiFilters[0]")
cmds.connectAttr(decay + ".message", area + ".aiFilters[1]")
cmds.setAttr(barn + ".barndoorTopLeft", 0.2)
cmds.setAttr(decay + ".useFarAtten", True)
out_spot = cmds.listConnections(spot + ".aiFilters", c=True, p=True)
out_area = cmds.listConnections(area + ".aiFilters", c=True, p=True)
out_mi = [cmds.getAttr(spot + ".aiFilters", mi=True), cmds.getAttr(area + ".aiFilters", mi=True)]
out_blk_parent = cmds.listRelatives(blk, parent=True)
out_values = [cmds.getAttr(barn + ".barndoorTopLeft"), cmds.getAttr(decay + ".useFarAtten")]
''', helpers=())

# --- render settings / AOVs -------------------------------------------------------------------------------------------
row(3870, "render_options",
    "Arnold render settings nodes (mtoa.core.createOptions, what opening Render Settings with Arnold does): "
    "defaultArnoldRenderOptions / Driver / DisplayDriver / Filter / Denoiser tables and connections.",
    '''import mtoa.core

before = set(cmds.ls())
mtoa.core.createOptions()
out_new = sorted(set(cmds.ls()) - before)
out_tables = {n: node_table(n) for n in ("defaultArnoldRenderOptions", "defaultArnoldDriver",
                                          "defaultArnoldDisplayDriver", "defaultArnoldFilter",
                                          "defaultArnoldDenoiser")}
out_renderer = cmds.getAttr("defaultRenderGlobals.currentRenderer")
''', parity={"accepted": "currentRenderer: headless mayapy keeps mayaSoftware, the kit's default is the viewport "
                         "renderer (accepted difference, CLAUDE.md)", "accepted_skip": {"outputs": ["out_renderer"]}})
row(3871, "render_options_set",
    "Render Settings > Arnold Renderer values: AA / diffuse / specular / transmission / SSS / volume samples, ray "
    "depths, adaptive sampling, motion blur, texture options, lock sampling pattern; currentRenderer arnold.",
    '''import mtoa.core

mtoa.core.createOptions()
cmds.setAttr("defaultRenderGlobals.currentRenderer", "arnold", type="string")
o = "defaultArnoldRenderOptions"
vals = {"AASamples": 5, "GIDiffuseSamples": 3, "GISpecularSamples": 3, "GITransmissionSamples": 4,
        "GISssSamples": 3, "GIVolumeSamples": 1, "GITotalDepth": 12, "GIDiffuseDepth": 2, "GISpecularDepth": 2,
        "GITransmissionDepth": 10, "GIVolumeDepth": 1, "autoTransparencyDepth": 15, "enableAdaptiveSampling": True,
        "AASamplesMax": 12, "AAAdaptiveThreshold": 0.02, "lock_sampling_noise": True, "indirectSpecularBlur": 0.5,
        "motion_blur_enable": True, "motion_frames": 0.75, "range_type": 1, "textureMaxMemoryMB": 4096.0,
        "autotx": False, "use_existing_tiled_textures": False, "renderDevice": 0, "threads_autodetect": False,
        "threads": 8, "bucketScanning": 2, "bucketSize": 32, "ignoreTextures": True, "ignoreDisplacement": True,
        "ignoreMotionBlur": True, "abortOnError": False, "log_verbosity": 2, "AASampleClamp": 10.0,
        "use_sample_clamp": True, "use_sample_clamp_AOVs": True}
for a, v in vals.items():
    cmds.setAttr(o + "." + a, v)
out_values = {a: cmds.getAttr(o + "." + a) for a in vals}
out_renderer = cmds.getAttr("defaultRenderGlobals.currentRenderer")
''', helpers=())
row(3872, "aovs",
    "Arnold > AOVs: mtoa.aovs AOVInterface addAOV diffuse / specular / N (vector) / Z, getAOVs, aiAOV_* nodes "
    "with driver / filter connections into defaultArnoldRenderOptions.aovList, removeAOV.",
    '''import mtoa.core
import mtoa.aovs

mtoa.core.createOptions()
iface = mtoa.aovs.AOVInterface()
made = [iface.addAOV("diffuse"), iface.addAOV("specular"), iface.addAOV("N", aovType="vector"), iface.addAOV("Z")]
out_made = [[a.name, a.node, a.index] for a in made]
out_aovs = [[a.name, a.node] for a in iface.getAOVs()]
out_nodes = sorted(cmds.ls(type="aiAOV"))
out_tables = {n: node_table(n) for n in out_nodes}
out_list = cmds.listConnections("defaultArnoldRenderOptions.aovList", c=True, p=True)
iface.removeAOV("specular")
out_after = [sorted(cmds.ls(type="aiAOV")), cmds.getAttr("defaultArnoldRenderOptions.aovList", mi=True),
             [a.name for a in iface.getAOVs()]]
''')
row(3873, "aov_manual",
    "An AOV made by script: createNode aiAOV -n aiAOV_emission, name / type / enabled, outputs[0].driver / filter "
    "and aovList connections by hand, light-group and denoise flags, custom shader AOV via aiWriteColor.",
    '''import mtoa.core

mtoa.core.createOptions()
aov = cmds.createNode("aiAOV", n="aiAOV_emission")
cmds.setAttr(aov + ".name", "emission", type="string")
cmds.setAttr(aov + ".type", 5)
cmds.connectAttr("defaultArnoldDriver.message", aov + ".outputs[0].driver")
cmds.connectAttr("defaultArnoldFilter.message", aov + ".outputs[0].filter")
cmds.connectAttr(aov + ".message", "defaultArnoldRenderOptions.aovList[0]", nextAvailable=True)
cmds.setAttr(aov + ".lightGroups", True)
cmds.setAttr(aov + ".denoise", True)
out_values = {a: cmds.getAttr(aov + "." + a) for a in ("name", "type", "enabled", "lightGroups", "denoise",
                                                         "globalAov", "lightPathExpression")}
out_conns = cmds.listConnections(aov, c=True, p=True)
w = cmds.shadingNode("aiWriteColor", asUtility=True)
cmds.setAttr(w + ".aovName", "my_color", type="string")
out_write = [cmds.getAttr(w + ".aovName"), cmds.getAttr(w + ".blend")]
''', helpers=())
row(3874, "drivers",
    "Render Settings > Common / AOVs driver options: defaultArnoldDriver aiTranslator exr / tif / png, "
    "exrCompression, halfPrecision, mergeAOVs, tiled, multipart; defaultArnoldFilter aiTranslator / width; "
    "defaultArnoldDisplayDriver.",
    '''import mtoa.core

mtoa.core.createOptions()
d = "defaultArnoldDriver"
cmds.setAttr(d + ".aiTranslator", "exr", type="string")
cmds.setAttr(d + ".exrCompression", 3)
cmds.setAttr(d + ".halfPrecision", True)
cmds.setAttr(d + ".mergeAOVs", True)
cmds.setAttr(d + ".exrTiled", False)
cmds.setAttr(d + ".multipart", True)
cmds.setAttr("defaultArnoldFilter.aiTranslator", "blackman_harris", type="string")
cmds.setAttr("defaultArnoldFilter.width", 2.5)
out_driver = {a: cmds.getAttr(d + "." + a) for a in ("aiTranslator", "exrCompression", "halfPrecision",
                                                       "mergeAOVs", "exrTiled", "multipart", "outputMode",
                                                       "colorManagement", "prefix")}
out_filter = [cmds.getAttr("defaultArnoldFilter.aiTranslator"), cmds.getAttr("defaultArnoldFilter.width")]
cmds.setAttr(d + ".aiTranslator", "png", type="string")
out_png = [cmds.getAttr(d + ".aiTranslator"), cmds.getAttr(d + ".pngFormat")]
out_display = [cmds.getAttr("defaultArnoldDisplayDriver.aiTranslator"),
               cmds.getAttr("defaultArnoldDisplayDriver.outputMode")]
''', helpers=())
row(3875, "flush_cache",
    "Arnold > Utilities > Flush Caches (arnoldFlushCache -textures / -skydome / -quads / -selected_textures / "
    "-flushall): no scene change, returns nothing.",
    '''out_ret = [cmds.arnoldFlushCache(textures=True), cmds.arnoldFlushCache(skydome=True),
           cmds.arnoldFlushCache(quads=True), cmds.arnoldFlushCache(flushall=True)]
out_nodes = sorted(n for n in cmds.ls() if n.startswith("defaultArnold"))
''', helpers=())
row(3876, "atmosphere_imagers",
    "Render Settings > Environment > Atmosphere aiFog / aiAtmosphereVolume (-> defaultArnoldRenderOptions."
    "atmosphere), aiImagerExposure / aiImagerTonemap on imagers[1] / [2].",
    '''import mtoa.core

mtoa.core.createOptions()
fog = cmds.createNode("aiAtmosphereVolume")
cmds.setAttr(fog + ".density", 0.05)
cmds.connectAttr(fog + ".message", "defaultArnoldRenderOptions.atmosphere", force=True)
exp = cmds.createNode("aiImagerExposure")
tone = cmds.createNode("aiImagerTonemap")
cmds.setAttr(exp + ".exposure", 1.5)
cmds.connectAttr(exp + ".message", "defaultArnoldRenderOptions.imagers[1]")
cmds.connectAttr(tone + ".message", "defaultArnoldRenderOptions.imagers[2]")
out_opts = sorted(cmds.listConnections("defaultArnoldRenderOptions", c=True, p=True, s=True, d=False))
out_imagers = cmds.getAttr("defaultArnoldRenderOptions.imagers", mi=True)
out_values = [cmds.getAttr(fog + ".density"), cmds.getAttr(exp + ".exposure"), cmds.getAttr(tone + ".mode")]
''', helpers=())

row(3877, "aov_light_groups",
    "AOV light groups and Cryptomatte: lights' aiAov (light group names), addAOV with lightGroups / lightGroupsList, "
    "crypto_object / crypto_material AOVs (the cryptomatte shader MtoA connects), AOV defaultValue shader.",
    '''import mtoa.core
import mtoa.aovs

mtoa.core.createOptions()
import mtoa.utils
key, ktr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
fill, ftr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
cmds.setAttr(key + ".aiAov", "key", type="string")
cmds.setAttr(fill + ".aiAov", "fill", type="string")
iface = mtoa.aovs.AOVInterface()
d = iface.addAOV("diffuse")
cmds.setAttr(d.node + ".lightGroups", True)
s = iface.addAOV("specular")
cmds.setAttr(s.node + ".lightGroupsList", "key fill", type="string")
c1 = iface.addAOV("crypto_object")
c2 = iface.addAOV("crypto_material")
out_aovs = [[a.name, a.node, a.index] for a in iface.getAOVs()]
out_crypto = {n: [cmds.getAttr(n + ".type"), cmds.listConnections(n, c=True, p=True)] for n in (c1.node, c2.node)}
out_values = [cmds.getAttr(d.node + ".lightGroups"), cmds.getAttr(s.node + ".lightGroupsList"),
              cmds.getAttr(key + ".aiAov"), cmds.getAttr(fill + ".aiAov")]
out_nodes = sorted(cmds.ls(type=["aiAOV", "cryptomatte", "aiAOVFilter", "aiAOVDriver"]))
''')
row(3878, "operators",
    "Arnold operators: aiSetParameter (selection, assignment) and aiMerge chained into "
    "defaultArnoldRenderOptions.operator, aiCollection / aiSwitchOperator inputs.",
    '''import mtoa.core

mtoa.core.createOptions()
sp = cmds.createNode("aiSetParameter")
cmds.setAttr(sp + ".selection", "*pCube*", type="string")
cmds.setAttr(sp + ".assignment[0]", "visibility=0", type="string")
mg = cmds.createNode("aiMerge")
cmds.connectAttr(sp + ".out", mg + ".inputs[0]")
cmds.connectAttr(mg + ".out", "defaultArnoldRenderOptions.operator")
col = cmds.createNode("aiCollection")
cmds.setAttr(col + ".collection", "heroes", type="string")
cmds.setAttr(col + ".selection", "*hero*", type="string")
out_values = [cmds.getAttr(sp + ".selection"), cmds.getAttr(sp + ".assignment[0]"),
              cmds.getAttr(sp + ".assignment", mi=True), cmds.getAttr(col + ".collection")]
out_conns = {n: cmds.listConnections(n, c=True, p=True) for n in (sp, mg, col)}
out_opts = cmds.listConnections("defaultArnoldRenderOptions.operator", p=True)
''', helpers=())
row(3879, "keyed_attrs",
    "Keys on Arnold attributes: setKeyframe of aiAreaLightShape1.intensity / exposure and "
    "aiStandardSurface1.baseColor / specularRoughness (animCurve nodes), values at frames, keyframe -q.",
    '''import mtoa.utils

shape, tr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
sh = cmds.shadingNode("aiStandardSurface", asShader=True)
for t, v in ((1, 1.0), (10, 5.0)):
    cmds.setKeyframe(shape, attribute="intensity", t=t, v=v)
    cmds.setKeyframe(shape, attribute="exposure", t=t, v=v / 5.0)
    cmds.setKeyframe(sh, attribute="specularRoughness", t=t, v=v / 10.0)
cmds.setAttr(sh + ".baseColor", 1, 0, 0)
cmds.setKeyframe(sh, attribute="baseColor", t=1)
cmds.setAttr(sh + ".baseColor", 0, 0, 1)
cmds.setKeyframe(sh, attribute="baseColor", t=10)
out_curves = sorted(cmds.ls(type="animCurve"))
out_keys = [cmds.keyframe(shape + ".intensity", q=True, tc=True), cmds.keyframe(shape + ".intensity", q=True, vc=True),
            cmds.keyframe(sh + ".specularRoughness", q=True, vc=True)]
out_at5 = [round(cmds.getAttr(shape + ".intensity", t=5), 4), round(cmds.getAttr(sh + ".specularRoughness", t=5), 4),
           [round(x, 4) for x in cmds.getAttr(sh + ".baseColor", t=5)[0]]]
out_conns = cmds.listConnections(sh, c=True, p=True, s=True, d=False)
''', parity={"todo": "keys on Arnold node attributes (setKeyframe / keyframe / getAttr -t on an Arnold light's "
                     "intensity / exposure and a shader's colour: animCurve nodes driving the kit's Arnold values)"},
    helpers=())

# --- Maya ASCII --------------------------------------------------------------------------------------------------------
row(3890, "ma_shading",
    "Maya ASCII: an aiStandardSurface / aiImage / aiNormalMap network with its shading group on a cube, saved and "
    "read back (File > Import of Maya's .ma, the kit's .ma opened in Maya).",
    '''cube = cmds.polyCube(n="box")[0]
sh = cmds.shadingNode("aiStandardSurface", asShader=True, n="wood_mtl")
cmds.setAttr(sh + ".specularRoughness", 0.35)
cmds.setAttr(sh + ".coat", 0.5)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name="wood_mtlSG")
cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader")
img = cmds.shadingNode("aiImage", asTexture=True, n="wood_tex")
cmds.setAttr(img + ".filename", "textures/wood_diffuse.png", type="string")
cmds.connectAttr(img + ".outColor", sh + ".baseColor")
nm = cmds.shadingNode("aiNormalMap", asUtility=True)
cmds.connectAttr(nm + ".outValue", sh + ".normalCamera")
cmds.sets(cube, e=True, forceElement=sg)
out_conns = sorted(cmds.listConnections(sh, c=True, p=True, s=True, d=False))
''', parity={"import": ["ma"], "reexport": ["ma"], "dump": ["materials"]}, helpers=())
row(3891, "ma_lights",
    "Maya ASCII: aiAreaLight and aiSkyDomeLight (with values) and a spotLight with Arnold attributes, saved and read "
    "back.",
    '''import mtoa.utils

shape, tr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
cmds.setAttr(tr + ".translate", 1, 4, 2)
cmds.setAttr(shape + ".intensity", 3.0)
cmds.setAttr(shape + ".aiExposure", 2.0)
dome, dtr = mtoa.utils.createLocator("aiSkyDomeLight", asLight=True)
cmds.setAttr(dome + ".intensity", 0.5)
spot = cmds.spotLight()
cmds.setAttr(spot + ".aiExposure", 1.0)
out_lights = sorted(cmds.ls(type=["aiAreaLight", "aiSkyDomeLight", "spotLight"]))
''', parity={"import": ["ma"], "reexport": ["ma"]}, helpers=())
row(3892, "ma_render_options",
    "Maya ASCII: Arnold render options with changed samples, an AOV and the exr driver, saved and read back.",
    '''import mtoa.core
import mtoa.aovs

mtoa.core.createOptions()
cmds.setAttr("defaultArnoldRenderOptions.AASamples", 6)
cmds.setAttr("defaultArnoldRenderOptions.GIDiffuseDepth", 3)
cmds.setAttr("defaultArnoldDriver.halfPrecision", True)
mtoa.aovs.AOVInterface().addAOV("diffuse")
cmds.polyCube(n="box")
out_aovs = cmds.ls(type="aiAOV")
''', parity={"import": ["ma"], "reexport": ["ma"]}, helpers=())

# keep hand-added headers (todo / limit / unverified) of existing files
_KEEP = ("todo", "limit", "unverified", "accepted", "accepted_skip", "tol", "skip")


def _existing(path):
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "PARITY" for t in node.targets):
            return {k: v for k, v in ast.literal_eval(node.value).items() if k in _KEEP}
    return {}


def main():
    for old in os.listdir(OUT):
        if re.match(r"^38\d\d_ai_", old) and old[:-3] not in ROWS:
            os.remove(os.path.join(OUT, old))
    for name, (desc, parity, body) in ROWS.items():
        path = os.path.join(OUT, name + ".py")
        par = dict(parity)
        par.update(_existing(path))
        head = f'"""{desc}"""\n'
        if par:
            head += f"PARITY = {par!r}\n"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(head + "\n" + body)
    print(len(ROWS), "scenarios")


if __name__ == "__main__":
    main()
