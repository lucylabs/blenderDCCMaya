# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Hypershade texture and utility nodes (Issue #122, #25).

``shadingNode -asTexture / -asUtility`` makes ``file``, ``checker``, ``ramp``, ``noise``, ``place2dTexture``,
``bump2d``, ``multiplyDivide``, ``plusMinusAverage``, ``reverse``, ``condition``, ``blendColors``, ``clamp``,
``remapValue`` and ``setRange`` nodes with Maya's names, attributes and defaults (``TYPES``, from Maya's node
reference and the parity goldens). ``create_render_node`` is the Hypershade's Create: a 2D texture with its
place2dTexture wired like Maya's (shadingNode alone makes only the node).

Where things live:
- a node = a Shader node group tagged with its Maya type (``cmds_nodes.TEXTURE_PROP``, like the kit's file texture);
  set values in ``ATTRS_PROP`` (unset = Maya's default), incoming connections in ``IN_PROP``
  ({destination plug: "source.plug"}); materials and objects keep their incoming shading connections in ``IN_PROP``
  too.
- the group holds the Blender shader nodes of the Maya node (Image / Checker / Noise texture, Color Ramp, Mapping,
  Bump, Math nodes for the utilities) with one input per connected plug and one output per used output; a material
  fed by a node gets the group (and every node upstream) as group nodes linked like the Maya network (``refresh``).
- an object attribute fed by a node network is a driver whose simple expression is the network (constants folded,
  the object attributes it reads as variables), so a script's ``src.tx -> multiplyDivide -> dst.ty`` moves ``dst``
  live like Maya's DG.
- ``getAttr`` on an output evaluates the network in Python (texture colours at uv (0, 0): no image lookup).

The math is written once per node type (``_compute``) over three back ends: Python numbers (getAttr), driver
expression strings and shader Math nodes. Enum / multi index attributes are not connectable here."""

import math
import re

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten
from . import cmds_nodes as _nodes

ATTRS_PROP = "allset_sn_attrs"     # node group: {storage key: value} of the attributes set
IN_PROP = "allset_sn_in"           # node group / material / object: {destination plug: "source.plug"}
LIST_PROP = "allset_sn_list"       # node group: "category:index" (defaultTextureList1.textures[i] / utilities[i])
TAG = "allset_sn"                  # node in a material tree: the Maya node (group) it stands for
AUX = "allset_sn_aux"              # helper node in a material tree (attribute conversion)

F, B, I, S, V2, V3 = "float", "bool", "long", "string", "float2", "float3"
TEXTURE, UTILITY, SHADER = "texture", "utility", "shader"
LISTS = {TEXTURE: ("defaultTextureList1", "textures"), UTILITY: ("defaultRenderUtilityList1", "utilities"),
         SHADER: ("defaultShaderList1", "shaders")}
LIST_BASE = {SHADER: 6}            # defaultShaderList1.shaders[0-5]: the default materials of a new scene (p67)


def _c(base, suffixes):
    return tuple(base + s for s in suffixes)


def _row(name, kind, default=None, children=None):
    return (name, kind, default, children)


_G0, _G1, _G5 = (0.0, 0.0, 0.0), (1.0, 1.0, 1.0), (0.5, 0.5, 0.5)
_PLACE = [
    _row("coverage", V2, (1.0, 1.0), _c("coverage", "UV")),
    _row("translateFrame", V2, (0.0, 0.0), _c("translateFrame", "UV")),
    _row("rotateFrame", F, 0.0), _row("mirrorU", B, False), _row("mirrorV", B, False), _row("stagger", B, False),
    _row("wrapU", B, True), _row("wrapV", B, True),
    _row("repeatUV", V2, (1.0, 1.0), ("repeatU", "repeatV")),
    _row("offset", V2, (0.0, 0.0), ("offsetU", "offsetV")),
    _row("rotateUV", F, 0.0), _row("noiseUV", V2, (0.0, 0.0), ("noiseU", "noiseV")),
    _row("vertexUvOne", V2, (0.0, 0.0), _c("vertexUvOne", "UV")),
    _row("vertexUvTwo", V2, (0.0, 0.0), _c("vertexUvTwo", "UV")),
    _row("vertexUvThree", V2, (0.0, 0.0), _c("vertexUvThree", "UV")),
    _row("vertexCameraOne", V3, _G0, _c("vertexCameraOne", "XYZ")),
]
_UV_IN = [_row("uvCoord", V2, (0.0, 0.0), ("uCoord", "vCoord")),
          _row("uvFilterSize", V2, (0.0, 0.0), ("uvFilterSizeX", "uvFilterSizeY"))]
_TEX = [
    _row("filter", F, 1.0), _row("filterOffset", F, 0.0), _row("invert", B, False), _row("alphaIsLuminance", B, False),
    _row("colorGain", V3, _G1, _c("colorGain", "RGB")), _row("colorOffset", V3, _G0, _c("colorOffset", "RGB")),
    _row("alphaGain", F, 1.0), _row("alphaOffset", F, 0.0), _row("defaultColor", V3, _G5, _c("defaultColor", "RGB")),
    *_UV_IN]
_TEX_OUT = [_row("outColor", V3, None, _c("outColor", "RGB")), _row("outAlpha", F),
            _row("outTransparency", V3, None, _c("outTransparency", "RGB"))]
_TEX_SHORT = {"uv": "uvCoord", "fs": "uvFilterSize", "oc": "outColor", "oa": "outAlpha", "ot": "outTransparency",
              "dc": "defaultColor", "cg": "colorGain", "co": "colorOffset", "ag": "alphaGain", "ao": "alphaOffset"}


def _xyz(name, default=_G0):
    return _row(name, V3, default, _c(name, "XYZ"))


def _rgb(name, default=_G0):
    return _row(name, V3, default, _c(name, "RGB"))


# Maya type -> category, inputs, outputs, multi attributes, short names
TYPES = {
    "file": {"cat": TEXTURE, "in": [
        _row("fileTextureName", S, ""), _row("colorSpace", S, "sRGB Encoded Rec.709 (sRGB)"),
        _row("filterType", I, 3), _row("uvTilingMode", I, 0), _row("ignoreColorSpaceFileRules", B, False),
        _row("exposure", F, 0.0), *_TEX, *_PLACE], "out": _TEX_OUT,
        "short": {**_TEX_SHORT, "ftn": "fileTextureName", "cs": "colorSpace", "ft": "filterType"}},
    "checker": {"cat": TEXTURE, "in": [_rgb("color1", _G1), _rgb("color2"), _row("contrast", F, 1.0), *_TEX],
                "out": _TEX_OUT, "short": {**_TEX_SHORT, "c1": "color1", "c2": "color2", "ct": "contrast"}},
    "ramp": {"cat": TEXTURE, "in": [
        _row("type", I, 0), _row("interpolation", I, 1), _row("uWave", F, 0.0), _row("vWave", F, 0.0),
        _row("noise", F, 0.0), _row("noiseFreq", F, 0.5), _row("hueNoise", F, 0.0), _row("satNoise", F, 0.0),
        _row("valNoise", F, 0.0), _row("hueNoiseFreq", F, 0.5), _row("satNoiseFreq", F, 0.5),
        _row("valNoiseFreq", F, 0.5), *_TEX], "out": _TEX_OUT,
        "multi": {"colorEntryList": {"fields": [_row("position", F, 0.0), _rgb("color")]}},
        "short": {**_TEX_SHORT, "t": "type", "in": "interpolation", "cel": "colorEntryList", "ep": "position",
                  "ec": "color"}},
    "noise": {"cat": TEXTURE, "in": [
        _row("threshold", F, 0.0), _row("amplitude", F, 1.0), _row("ratio", F, 0.707), _row("frequencyRatio", F, 2.0),
        _row("depthMax", I, 3), _row("inflection", B, False), _row("time", F, 0.0), _row("frequency", F, 8.0),
        _row("implode", F, 0.0), _row("implodeCenter", V2, (0.5, 0.5), _c("implodeCenter", "UV")),
        _row("noiseType", I, 1), _row("density", F, 1.0), _row("spottyness", F, 0.1), _row("sizeRand", F, 0.0),
        _row("randomness", F, 1.0), _row("falloff", I, 2), _row("numWaves", I, 5), *_TEX], "out": _TEX_OUT,
        "short": dict(_TEX_SHORT)},
    "place2dTexture": {"cat": UTILITY, "in": list(_PLACE), "out": [
        _row("outUV", V2, None, ("outU", "outV")),
        _row("outUvFilterSize", V2, None, ("outUvFilterSizeX", "outUvFilterSizeY"))],
        "short": {"c": "coverage", "tf": "translateFrame", "rf": "rotateFrame", "re": "repeatUV", "of": "offset",
                  "ro": "rotateUV", "n": "noiseUV", "ouv": "outUV", "fs": "outUvFilterSize"}},
    "bump2d": {"cat": UTILITY, "in": [
        _row("bumpValue", F, 0.0), _row("bumpDepth", F, 1.0), _row("bumpInterp", I, 0), _row("bumpFilter", F, 1.0),
        _row("bumpFilterOffset", F, 0.0), _xyz("normalCamera"), *_UV_IN], "out": [_xyz("outNormal")],
        "short": {"bv": "bumpValue", "bd": "bumpDepth", "i": "bumpInterp", "n": "normalCamera", "o": "outNormal",
                  "uv": "uvCoord"}},
    "multiplyDivide": {"cat": UTILITY, "in": [_row("operation", I, 1), _xyz("input1"), _xyz("input2", _G1)],
                       "out": [_xyz("output")], "short": {"op": "operation", "i1": "input1", "i2": "input2",
                                                          "o": "output"}},
    "plusMinusAverage": {"cat": UTILITY, "in": [_row("operation", I, 1)],
                         "multi": {"input1D": {"kind": F}, "input2D": {"kind": V2, "children": ("input2Dx", "input2Dy")},
                                   "input3D": {"kind": V3, "children": _c("input3D", "xyz")}},
                         "out": [_row("output1D", F), _row("output2D", V2, None, ("output2Dx", "output2Dy")),
                                 _row("output3D", V3, None, _c("output3D", "xyz"))],
                         "short": {"op": "operation", "i1": "input1D", "i2": "input2D", "i3": "input3D",
                                   "o1": "output1D", "o2": "output2D", "o3": "output3D"}},
    "reverse": {"cat": UTILITY, "in": [_xyz("input")], "out": [_xyz("output")], "short": {"i": "input", "o": "output"}},
    "condition": {"cat": UTILITY, "in": [_row("operation", I, 0), _row("firstTerm", F, 0.0), _row("secondTerm", F, 0.0),
                                         _rgb("colorIfTrue"), _rgb("colorIfFalse", _G1)],
                  "out": [_rgb("outColor")], "short": {"op": "operation", "ft": "firstTerm", "st": "secondTerm",
                                                       "ct": "colorIfTrue", "cf": "colorIfFalse", "oc": "outColor"}},
    "blendColors": {"cat": UTILITY, "in": [_row("blender", F, 0.5), _rgb("color1", (1.0, 0.0, 0.0)),
                                           _rgb("color2", (0.0, 0.0, 1.0))],
                    "out": [_rgb("output")], "short": {"b": "blender", "c1": "color1", "c2": "color2", "op": "output"}},
    "clamp": {"cat": UTILITY, "in": [_rgb("min"), _rgb("max"), _rgb("input")], "out": [_rgb("output")],
              "short": {"mn": "min", "mx": "max", "ip": "input", "op": "output"}},
    "remapValue": {"cat": UTILITY, "in": [
        _row("inputValue", F, 0.0), _row("inputMin", F, 0.0), _row("inputMax", F, 1.0), _row("outputMin", F, 0.0),
        _row("outputMax", F, 1.0)],
        "multi": {"value": {"fields": [_row("value_Position", F, 0.0), _row("value_FloatValue", F, 0.0),
                                       _row("value_Interp", I, 0)],
                            "defaults": {0: {"value_Position": 0.0, "value_FloatValue": 0.0, "value_Interp": 1},
                                         1: {"value_Position": 1.0, "value_FloatValue": 1.0, "value_Interp": 1}}},
                  "color": {"fields": [_row("color_Position", F, 0.0), _rgb("color_Color"), _row("color_Interp", I, 0)],
                            "defaults": {0: {"color_Position": 0.0, "color_Color": _G0, "color_Interp": 1},
                                         1: {"color_Position": 1.0, "color_Color": _G1, "color_Interp": 1}}}},
        "out": [_row("outValue", F), _rgb("outColor")],
        "short": {"i": "inputValue", "imn": "inputMin", "imx": "inputMax", "omn": "outputMin", "omx": "outputMax",
                  "ov": "outValue", "oc": "outColor"}},
    "setRange": {"cat": UTILITY, "in": [_xyz("value"), _xyz("min"), _xyz("max"), _xyz("oldMin"), _xyz("oldMax")],
                 "out": [_xyz("outValue")], "short": {"v": "value", "n": "min", "m": "max", "on": "oldMin",
                                                       "om": "oldMax", "o": "outValue"}},
}

# --- the other Hypershade Create nodes (Maya 2027 node reference; defaults from the parity goldens 1259-1304) ------
M = "matrix"                       # placementMatrix: connected from a place3dTexture, getAttr = identity
_TEX3 = [
    _row("filter", F, 1.0), _row("filterOffset", F, 0.0), _row("invert", B, False), _row("alphaIsLuminance", B, False),
    _row("colorGain", V3, _G1, _c("colorGain", "RGB")), _row("colorOffset", V3, _G0, _c("colorOffset", "RGB")),
    _row("alphaGain", F, 1.0), _row("alphaOffset", F, 0.0), _row("defaultColor", V3, _G5, _c("defaultColor", "RGB")),
    _row("blend", F, 0.0), _row("local", B, False), _row("wrap", B, True), _row("placementMatrix", M, None)]
_TEX3_SHORT = {k: v for k, v in _TEX_SHORT.items() if k not in ("uv", "fs")}
_FILE_LIKE = [_row("fileTextureName", S, ""), _row("colorSpace", S, "sRGB Encoded Rec.709 (sRGB)"),
              _row("filterType", I, 3), _row("useFrameExtension", B, False), _row("frameExtension", I, 1),
              _row("frameOffset", I, 0), *_TEX, *_PLACE]


def _tex(dim, rows, short=None, out=None):
    """A texture node spec: ``dim`` 2 (uv), 3 (placementMatrix) or "env"."""
    base = _TEX if dim == 2 else _TEX3
    return {"cat": TEXTURE, "dim": dim, "in": [*rows, *base], "out": out or _TEX_OUT,
            "short": {**(_TEX_SHORT if dim == 2 else _TEX3_SHORT), **(short or {})}}


def _ramp_multi(name):
    """A remapValue-style float ramp multi (``red[i].red_Position`` ...) with Maya's two default points."""
    pos, val, interp = f"{name}_Position", f"{name}_FloatValue", f"{name}_Interp"
    return {"fields": [_row(pos, F, 0.0), _row(val, F, 0.0), _row(interp, I, 0)],
            "defaults": {0: {pos: 0.0, val: 0.0, interp: 1}, 1: {pos: 1.0, val: 1.0, interp: 1}}}


_REMAP_IN = [_rgb("color"), _row("inputMin", F, 0.0), _row("inputMax", F, 1.0), _row("outputMin", F, 0.0),
             _row("outputMax", F, 1.0)]
_REMAP_SHORT = {"c": "color", "imn": "inputMin", "imx": "inputMax", "omn": "outputMin", "omx": "outputMax",
                "oc": "outColor"}
_NOISE3 = [_row("threshold", F, 0.0), _row("amplitude", F, 1.0), _row("ratio", F, 0.707),
           _row("frequencyRatio", F, 2.0)]
_FLOAT_OUT = [_row("output", F)]

TYPES.update({
    # 2D textures
    "fractal": _tex(2, [*_NOISE3[:3], _row("frequencyRatio", F, 2.0), _row("levelMin", F, 0.0),
                        _row("levelMax", F, 9.0), _row("bias", F, 0.0), _row("inflection", B, False),
                        _row("animated", B, False), _row("time", F, 0.0), _row("timeRatio", F, 2.0)]),
    "grid": _tex(2, [_rgb("lineColor", _G1), _rgb("fillerColor"), _row("uWidth", F, 0.1), _row("vWidth", F, 0.1),
                     _row("contrast", F, 1.0)]),
    "mountain": _tex(2, [_rgb("snowColor", _G1), _rgb("rockColor", (0.262, 0.102, 0.0)), _row("amplitude", F, 1.0),
                         _row("snowRoughness", F, 0.4), _row("rockRoughness", F, 0.707), _row("boundary", F, 1.0),
                         _row("snowAltitude", F, 0.5), _row("snowDropoff", F, 2.0), _row("snowSlope", F, 0.8),
                         _row("depthMax", F, 20.0)]),
    "water": _tex(2, [_row("numberOfWaves", I, 8), _row("waveTime", F, 0.0), _row("waveVelocity", F, 1.0),
                      _row("waveAmplitude", F, 0.05), _row("waveFrequency", F, 4.0),
                      _row("subWaveFrequency", F, 0.125), _row("smoothness", F, 2.0),
                      _row("windUV", V2, (1.0, 0.0), ("windU", "windV")), _row("rippleTime", F, 0.0),
                      _row("rippleFrequency", F, 25.0), _row("rippleAmplitude", F, 0.05), _row("dropSize", F, 0.3),
                      _row("rippleOrigin", V2, (0.5, 0.5), ("rippleOriginU", "rippleOriginV")),
                      _row("groupVelocity", F, 1.0), _row("phaseVelocity", F, 2.5), _row("spreadStart", F, 0.005),
                      _row("spreadRate", F, 0.3), _row("fast", B, False)]),
    "movie": {**_tex(2, []), "in": list(_FILE_LIKE), "short": {**_TEX_SHORT, "ftn": "fileTextureName",
                                                                "ft": "filterType", "ufe": "useFrameExtension",
                                                                "fe": "frameExtension"}},
    "psdFileTex": {**_tex(2, []), "in": [*_FILE_LIKE, _row("layerSetName", S, "Composite")],
                   "short": {**_TEX_SHORT, "ftn": "fileTextureName", "ft": "filterType"}},
    # 3D textures (placed by a place3dTexture: Hypershade Create makes and connects one)
    "brownian": _tex(3, [_row("lacunarity", F, 4.0), _row("increment", F, 0.1), _row("octaves", F, 3.0),
                         _xyz("weight3d", _G1)]),
    "cloud": _tex(3, [_rgb("color1"), _rgb("color2", _G1), _row("contrast", F, 0.5), _row("amplitude", F, 1.0),
                      _row("depth", V2, (0.0, 8.0), ("depthMin", "depthMax")), _xyz("ripples", _G1),
                      _row("softEdges", B, True), _row("edgeThresh", F, 0.9), _row("centerThresh", F, 0.0),
                      _row("transpRange", F, 0.5), _row("ratio", F, 0.707)]),
    "granite": _tex(3, [_rgb("color1"), _rgb("color2", (0.549, 0.784, 0.627)), _rgb("color3", (0.627, 0.824, 0.784)),
                        _rgb("fillerColor", (0.588, 0.471, 0.392)), _row("cellSize", F, 0.15),
                        _row("density", F, 1.0), _row("mixRatio", F, 0.95), _row("spottyness", F, 0.3),
                        _row("randomness", F, 1.0), _row("threshold", F, 0.5), _row("creases", B, True)]),
    "leather": _tex(3, [_rgb("cellColor", (0.373, 0.157, 0.059)), _rgb("creaseColor", (0.235, 0.118, 0.0)),
                        _row("cellSize", F, 0.5), _row("density", F, 1.0), _row("spottyness", F, 0.1),
                        _row("randomness", F, 0.5), _row("threshold", F, 0.83), _row("creases", B, True)]),
    "marble": _tex(3, [_rgb("fillerColor", _G1), _rgb("veinColor", (0.298, 0.0, 0.0)), _row("veinWidth", F, 0.1),
                       _row("diffusion", F, 0.5), _row("contrast", F, 0.5), _row("amplitude", F, 1.5),
                       _row("ratio", F, 0.707), _xyz("ripples", _G1),
                       _row("depth", V2, (0.0, 20.0), ("depthMin", "depthMax"))]),
    "rock": _tex(3, [_rgb("color1", (0.235, 0.0, 0.0)), _rgb("color2", _G1), _row("grainSize", F, 0.01),
                     _row("diffusion", F, 1.0), _row("mixRatio", F, 0.5)]),
    "solidFractal": _tex(3, [*_NOISE3, _xyz("ripples", _G1), _row("depth", V2, (0.0, 8.0), ("depthMin", "depthMax")),
                             _row("bias", F, 0.0), _row("inflection", B, False), _row("animated", B, False),
                             _row("time", F, 0.0), _row("timeRatio", F, 2.0)]),
    "stucco": _tex(3, [_row("shaker", F, 20.0), _rgb("channel1", (1.0, 0.0, 0.0)), _rgb("channel2", (0.0, 0.0, 1.0)),
                       _row("normalDepth", F, 1.0), _row("normalMelt", F, 0.0)],
                   out=[*_TEX_OUT, _xyz("outNormal")]),
    "volumeNoise": _tex(3, [*_NOISE3, _row("depthMax", I, 3), _row("inflection", B, False), _row("time", F, 0.0),
                            _row("frequency", F, 1.0), _xyz("scale", _G1), _xyz("origin"), _row("implode", F, 0.0),
                            _row("noiseType", I, 1), _row("density", F, 1.0), _row("spottyness", F, 0.1),
                            _row("sizeRand", F, 0.0), _row("randomness", F, 1.0), _row("falloff", I, 2),
                            _row("numWaves", I, 5)]),
    "wood": _tex(3, [_rgb("fillerColor", (0.824, 0.627, 0.471)), _rgb("veinColor", (0.157, 0.078, 0.039)),
                     _row("veinSpread", F, 0.25), _row("layerSize", F, 0.05), _row("randomness", F, 0.5),
                     _row("age", F, 20.0), _rgb("grainColor", (0.196, 0.098, 0.035)), _row("grainContrast", F, 1.0),
                     _row("grainSpacing", F, 0.01), _row("centerU", F, 0.5), _row("centerV", F, -0.5),
                     _row("amplitudeX", F, 0.1), _row("amplitudeY", F, 0.1), _row("ratio", F, 0.35),
                     _xyz("ripples", _G1), _row("depth", V2, (0.0, 8.0), ("depthMin", "depthMax"))]),
    # environment textures
    "envSky": _tex("env", [_row("totalBrightness", F, 1.0), _rgb("sunBrightness", _G5), _rgb("haloBrightness", _G5),
                           _row("elevation", F, 45.0), _row("azimuth", F, 0.0), _row("size", F, 0.531),
                           _row("blur", F, 1.0), _rgb("skyBrightness", _G1), _row("airDensity", F, 1.0),
                           _row("dustDensity", F, 0.0), _row("skyThickness", F, 1000.0), _row("hasFloor", B, True),
                           _rgb("floorColor", _G1), _row("floorAltitude", F, -100.0)]),
    "envBall": _tex("env", [_rgb("image"), _row("inclination", F, 0.0), _row("elevation", F, 0.0),
                            _row("eyeSpace", B, False), _row("reflect", B, True), _row("skyRadius", F, 0.0),
                            _row("bottom", F, 0.0), _row("top", F, 0.0), _row("left", F, 0.0),
                            _row("right", F, 0.0), _row("front", F, 0.0), _row("back", F, 0.0)]),
    # inputs[0] is the top layer; blendMode 1 = Over
    "layeredTexture": {"cat": TEXTURE, "dim": "layered", "in": [_row("alphaIsLuminance", B, False)],
                       "multi": {"inputs": {"fields": [_rgb("color"), _row("alpha", F, 1.0), _row("blendMode", I, 1),
                                                       _row("isVisible", B, True)]}},
                       "out": [_rgb("outColor"), _row("outAlpha", F), _rgb("outTransparency")],
                       "short": {"cs": "inputs", "c": "color", "a": "alpha", "bm": "blendMode", "iv": "isVisible",
                                 "oc": "outColor", "oa": "outAlpha", "ot": "outTransparency"}},
    # general utilities
    "bump3d": {"cat": UTILITY, "in": [
        _row("bumpValue", F, 0.0), _row("bumpDepth", F, 1.0), _row("bumpFilter", F, 1.0),
        _row("bumpFilterOffset", F, 0.0), _xyz("normalCamera")], "out": [_xyz("outNormal")],
        "short": {"bv": "bumpValue", "bd": "bumpDepth", "n": "normalCamera", "o": "outNormal"}},
    "samplerInfo": {"cat": UTILITY, "in": [], "out": [
        _xyz("pointCamera"), _xyz("pointObj"), _xyz("pointWorld"), _xyz("normalCamera"),
        _row("uvCoord", V2, None, ("uCoord", "vCoord")), _xyz("rayDirection"), _xyz("tangentUCamera"),
        _xyz("tangentVCamera"), _row("pixelCenter", V2, None, ("pixelCenterX", "pixelCenterY")),
        _row("flippedNormal", F), _row("facingRatio", F)],
        "short": {"fr": "facingRatio", "fn": "flippedNormal", "uv": "uvCoord", "pw": "pointWorld",
                  "po": "pointObj", "pc": "pointCamera", "n": "normalCamera"}},
    # colour utilities
    "contrast": {"cat": UTILITY, "in": [_xyz("value"), _xyz("contrast", (2.0, 2.0, 2.0)), _xyz("bias", _G5)],
                 "out": [_xyz("outValue")], "short": {"v": "value", "c": "contrast", "b": "bias", "ov": "outValue"}},
    "gammaCorrect": {"cat": UTILITY, "in": [_xyz("value"), _xyz("gamma", _G1)], "out": [_xyz("outValue")],
                     "short": {"v": "value", "g": "gamma", "o": "outValue"}},
    "hsvToRgb": {"cat": UTILITY, "in": [_rgb("inHsv")], "out": [_rgb("outRgb")],
                 "short": {"i": "inHsv", "o": "outRgb"}},
    "rgbToHsv": {"cat": UTILITY, "in": [_rgb("inRgb")], "out": [_row("outHsv", V3, None, _c("outHsv", "HSV"))],
                 "short": {"i": "inRgb", "o": "outHsv"}},
    "luminance": {"cat": UTILITY, "in": [_rgb("value")], "out": [_row("outValue", F)],
                  "short": {"v": "value", "ov": "outValue"}},
    "remapColor": {"cat": UTILITY, "in": list(_REMAP_IN), "out": [_rgb("outColor")], "short": dict(_REMAP_SHORT),
                   "multi": {c: _ramp_multi(c) for c in ("red", "green", "blue")}},
    "remapHsv": {"cat": UTILITY, "in": list(_REMAP_IN), "out": [_rgb("outColor")], "short": dict(_REMAP_SHORT),
                 "multi": {c: _ramp_multi(c) for c in ("hue", "saturation", "value")}},
    # scalar / math utilities (Maya 2026+ math nodes: one "output")
    "blendTwoAttr": {"cat": UTILITY, "in": [_row("attributesBlender", F, 0.0), _row("current", I, 0)],
                     "multi": {"input": {"kind": F}}, "out": _FLOAT_OUT,
                     "short": {"ab": "attributesBlender", "i": "input", "o": "output", "c": "current"}},
    "absolute": {"cat": UTILITY, "in": [_row("input", F, 0.0)], "out": _FLOAT_OUT, "short": {"i": "input"}},
    "sum": {"cat": UTILITY, "in": [], "multi": {"input": {"kind": F}}, "out": _FLOAT_OUT, "short": {"i": "input"}},
    "multiply": {"cat": UTILITY, "in": [], "multi": {"input": {"kind": F}}, "out": _FLOAT_OUT,
                 "short": {"i": "input"}},
    "divide": {"cat": UTILITY, "in": [_row("input1", F, 0.0), _row("input2", F, 1.0)], "out": _FLOAT_OUT,
               "short": {"i1": "input1", "i2": "input2"}},
    "lerp": {"cat": UTILITY, "in": [_row("input1", F, 0.0), _row("input2", F, 0.0), _row("weight", F, 0.0)],
             "out": _FLOAT_OUT, "short": {"i1": "input1", "i2": "input2", "w": "weight"}},
})

# --- batch 10: Maya 2026 Math / Math Linear utilities, lookdevKit Float / Color utilities, envCube / envSphere,
# simplexNoise, uvChooser, particleSamplerInfo (names and types from the parity goldens 1475-1491; attributes from the
# node reference) ------------------------------------------------------------------------------------------------------
def _util(rows, out=None, multi=None, short=None):
    spec = {"cat": UTILITY, "in": rows, "out": out or _FLOAT_OUT, "short": {"i": "input", "o": "output",
                                                                              **(short or {})}}
    if multi:
        spec["multi"] = multi
    return spec


_IN = [_row("input", F, 0.0)]
_IN2 = [_row("input1", F, 0.0), _row("input2", F, 0.0)]
_V_OUT = [_xyz("output")]
MATH_UNARY = {"ceil": "ceil", "floor": "floor", "round": "round", "truncate": "trunc", "acos": "acos",
              "asin": "asin", "atan": "atan", "cos": "cos", "sin": "sin", "tan": "tan"}
MATH_BINARY = ("equal", "greaterThan", "lessThan", "max", "min", "subtract", "power", "modulo", "atan2", "add",
               "mult")
_MATH = {
    **{t: _util(list(_IN)) for t in MATH_UNARY},
    **{t: _util([_row("input1", F, 0.0), _row("input2", F, 2.0 if t == "power" else 1.0 if t == "modulo"
                                                  else 0.0)]) for t in MATH_BINARY},
    "log": _util([_row("input", F, 1.0), _row("base", F, 2.0)]),
    "average": _util([], multi={"input": {"kind": F}}),
    "inverseLerp": _util([*_IN2[:1], _row("input2", F, 1.0), _row("interpolation", F, 0.0)]),
    "clampRange": _util([*_IN, _row("minimum", F, 0.0), _row("maximum", F, 1.0)]),
    "smoothStep": _util([*_IN, _row("leftEdge", F, 0.0), _row("rightEdge", F, 1.0)]),
    "pi": _util([_row("multiplier", F, 1.0)]),
    "crossProduct": _util([_xyz("input1"), _xyz("input2")], _V_OUT),
    "dotProduct": _util([_xyz("input1"), _xyz("input2")]),
    "length": _util([_xyz("input")]),
    "normalize": _util([_xyz("input")], _V_OUT),
    "rotateVector": _util([_xyz("input"), _xyz("rotation")], _V_OUT),
    "distanceBetween": _util([_xyz("point1"), _xyz("point2")], [_row("distance", F)],
                             short={"p1": "point1", "p2": "point2", "d": "distance"}),
    "vectorProduct": _util([_row("operation", I, 1), _xyz("input1"), _xyz("input2"),
                            _row("normalizeOutput", B, False)], _V_OUT, short={"op": "operation", "i1": "input1",
                                                                                  "i2": "input2", "no": "normalizeOutput"}),
}
# Math Linear Utilities: the same nodes on linear (distance) values, named <node>DL
MATH_DL = {t + "DL": base for base in (
    "equal", "greaterThan", "lessThan", "max", "min", "absolute", "add", "average", "divide", "inverseLerp", "lerp",
    "log", "modulo", "mult", "multiply", "power", "subtract", "sum", "ceil", "clampRange", "floor", "round",
    "smoothStep", "truncate", "crossProduct", "dotProduct", "length", "normalize", "rotateVector", "acos", "asin",
    "atan2", "atan", "cos", "sin", "tan") for t in (base,)}
TYPES.update(_MATH)
TYPES.update({dl: dict(TYPES[base]) for dl, base in MATH_DL.items()})
for _t in ("add", "mult"):           # Math Linear only (addDL / multDL)
    del TYPES[_t]
_COLOR_AB = [_rgb("colorA"), _row("alphaA", F, 1.0), _rgb("colorB", _G1), _row("alphaB", F, 1.0)]
_COLOR_OUT = [_rgb("outColor"), _row("outAlpha", F)]
TYPES.update({
    # lookdevKit scalar / colour utilities
    "floatConstant": _util([_row("inFloat", F, 0.0)], [_row("outFloat", F)]),
    "floatMath": _util([_row("floatA", F, 0.0), _row("floatB", F, 1.0), _row("operation", I, 2)],
                       [_row("outFloat", F)]),
    "floatComposite": _util([_row("floatA", F, 0.0), _row("floatB", F, 1.0), _row("factor", F, 1.0),
                             _row("operation", I, 0)], [_row("outFloat", F)]),
    "floatCorrect": _util([_row("inFloat", F, 0.0), _row("gain", F, 1.0), _row("offset", F, 0.0),
                           _row("gammaScale", F, 1.0), _row("clampOutput", B, False), _row("clampMin", F, 0.0),
                           _row("clampMax", F, 1.0)], [_row("outFloat", F)]),
    "unitConversion": _util([_row("input", F, 0.0), _row("conversionFactor", F, 1.0)],
                            short={"cf": "conversionFactor"}),
    "colorConstant": _util([_rgb("inColor", _G5), _row("inAlpha", F, 1.0)], _COLOR_OUT),
    "colorMath": _util([*_COLOR_AB, _row("operation", I, 0)], _COLOR_OUT),
    "colorComposite": _util([*_COLOR_AB, _row("factor", F, 1.0), _row("operation", I, 0)], _COLOR_OUT),
    "colorCorrect": _util([_rgb("inColor"), _row("inAlpha", F, 1.0), _row("hueShift", F, 0.0),
                           _row("satGain", F, 1.0), _row("valGain", F, 1.0), _rgb("colGain", _G1), _rgb("colOffset"),
                           _row("alphaGain", F, 1.0), _row("alphaOffset", F, 0.0)], _COLOR_OUT),
    "channels": _util([_rgb("inColor"), _row("inAlpha", F, 1.0), _row("channelR", I, 0), _row("channelG", I, 1),
                       _row("channelB", I, 2), _row("channelA", I, 3)], _COLOR_OUT),
    "uvChooser": _util([], [_row("outUv", V2, None, ("outU", "outV")),
                            _row("outVertexUvOne", V2, None, ("outVertexUvOneU", "outVertexUvOneV"))]),
    "particleSamplerInfo": _util([], [_rgb("outColor"), _rgb("outTransparency"), _rgb("outIncandescence"),
                                      _row("age", F), _row("lifespan", F), _row("normalizedAge", F),
                                      _row("particleId", F)]),
    # textures
    "envCube": _tex("env", [_rgb(f) for f in ("right", "left", "top", "bottom", "front", "back")] +
                    [_row("infiniteSize", B, True), _row("lookupType", I, 0)]),
    "envSphere": _tex("env", [_rgb("image"), _row("shearUV", V2, (0.0, 0.0), ("shearU", "shearV")),
                              _row("flip", B, False)]),
    "simplexNoise": _tex(2, [_row("amplitude", F, 1.0), _row("frequency", F, 1.0), _row("octaves", I, 3),
                             _row("gain", F, 0.5), _row("frequencyRatio", F, 2.0), _row("noiseType", I, 0),
                             _row("threshold", F, 0.0)]),
})
# --- round 10b: displacementShader (shadingNode -asShader; attributes, short names and defaults from p67_disp_shader):
# its ``displacement`` is both the input a texture feeds and the plug a shading group's displacementShader reads ---
TYPES["displacementShader"] = {"cat": SHADER, "in": [
    _row("displacementMode", I, 0), _row("displacement", F, 0.0), _xyz("vectorDisplacement"), _row("scale", F, 1.0),
    _row("vectorEncoding", I, 0), _row("vectorSpace", I, 1), _row("yIsUp", B, True), _xyz("tangent")], "out": [],
    "short": {"dm": "displacementMode", "d": "displacement", "vd": "vectorDisplacement", "scl": "scale",
              "ve": "vectorEncoding", "vs": "vectorSpace", "yup": "yIsUp", "tan": "tangent"}}
TEXTURE_TYPES = tuple(t for t, s in TYPES.items() if s["cat"] == TEXTURE)
TEXTURE_3D = tuple(t for t, s in TYPES.items() if s.get("dim") == 3)
_FILE_TYPES = ("file", "movie", "psdFileTex")
PLACE3D = "place3dTexture"         # a transform (an Empty tagged with this node type), not a node group


def _chain_of(t, spec):
    """nodeType -inherited (Maya's node hierarchy)."""
    if spec["cat"] != TEXTURE:
        return [t]
    dim = spec.get("dim", 2)
    if dim == "layered":
        return ["shadingDependNode", t]
    base = {2: "texture2d", 3: "texture3d", "env": "textureEnv"}[dim]
    return ["shadingDependNode", base, *(["file"] if t in ("movie", "psdFileTex") else []), t]


_CHAINS = {t: _chain_of(t, s) for t, s in TYPES.items()}


# --- plugs ----------------------------------------------------------------------------------------------------------

class Plug:
    """A resolved attribute of a shading node: ``key`` = where its value is stored, ``comp`` = the component of a
    compound (None for the whole attribute), ``name`` = Maya's canonical plug name."""

    def __init__(self, name, key, kind, default, comp=None, children=None, output=False):
        self.name, self.key, self.kind, self.default = name, key, kind, default
        self.comp, self.children, self.output = comp, children, output

    @property
    def compound(self):
        return self.comp is None and self.kind in (V2, V3)


_MULTI = re.compile(r"^(\w+)\[(\d+)\](?:\.(\w+))?$")


def _rows(spec):
    return [(r, False) for r in spec["in"]] + [(r, True) for r in spec["out"]]


def resolve(maya_type, attr):
    """The Plug of ``attr`` on a node of ``maya_type`` (long or short names, compound children, multi elements), or
    None."""
    spec = TYPES[maya_type]
    short = spec.get("short", {})
    attr = short.get(attr, attr)
    m = _MULTI.match(attr)
    if m is not None:
        base, index, child = short.get(m.group(1), m.group(1)), int(m.group(2)), m.group(3)
        mspec = spec.get("multi", {}).get(base)
        if mspec is None:
            return None
        elem = f"{base}[{index}]"
        if "fields" in mspec:
            if child is None:
                return None
            child = short.get(child, child)
            for name, kind, default, children in mspec["fields"]:
                if child == name:
                    return Plug(f"{elem}.{name}", f"{elem}.{name}", kind, default, None, children)
                if children and child in children:
                    return Plug(f"{elem}.{child}", f"{elem}.{name}", kind, default, children.index(child), children)
            return None
        kind, children = mspec["kind"], mspec.get("children")
        default = 0.0 if kind == F else tuple(0.0 for _c2 in children)
        if child is None:
            return Plug(elem, elem, kind, default, None, children)
        if children and child in children:
            return Plug(f"{elem}.{child}", elem, kind, default, children.index(child), children)
        return None
    for (name, kind, default, children), output in _rows(spec):
        if attr == name:
            return Plug(name, name, kind, default, None, children, output)
        if children and attr in children:
            return Plug(attr, name, kind, default, children.index(attr), children, output)
    return None


def _leaf_names(plug):
    """Canonical leaf plug names of ``plug`` (a compound's children, else itself)."""
    if not plug.compound:
        return [plug.name]
    if "[" in plug.name:                   # input3D[0] -> input3D[0].input3Dx, colorEntryList[0].color -> ...colorR
        elem = plug.name.split(".")[0]
        return [f"{elem}.{c}" for c in plug.children]
    return list(plug.children)


# --- nodes ----------------------------------------------------------------------------------------------------------

def group_of(name):
    """The node group of shading node ``name`` (one of TYPES), or None."""
    g = bpy.data.node_groups.get(str(name))
    if g is not None and g.get(_nodes.TEXTURE_PROP) in TYPES:
        return g
    return None


def type_of(group):
    return group[_nodes.TEXTURE_PROP]


def all_nodes():
    return [g for g in bpy.data.node_groups if g.get(_nodes.TEXTURE_PROP) in TYPES]


def _dict(idb, prop):
    raw = idb.get(prop)
    return raw.to_dict() if raw is not None and hasattr(raw, "to_dict") else dict(raw or {})


def _put(idb, prop, data):
    idb[prop] = data


def list_entry(group):
    """(category, index) of the node in Maya's default lists, or None."""
    raw = group.get(LIST_PROP)
    if not isinstance(raw, str) or ":" not in raw:
        return None
    cat, index = raw.split(":", 1)
    return cat, int(index)


def new_node(maya_type, name=None, category=None):
    """A shading node of ``maya_type`` named like Maya (``checker1``, or ``name`` made unique)."""
    from ..operators import naming
    taken = _nodes._all_names()
    node_name = _nodes.unique_node_name(str(name)) if name else f"{maya_type}{naming.next_number(maya_type, taken)}"
    if maya_type == "file":
        from .cmds_sets_shading import new_file_texture
        group = new_file_texture(node_name)
        group.name = node_name
    else:
        group = bpy.data.node_groups.new(node_name, 'ShaderNodeTree')
        group[_nodes.TEXTURE_PROP] = maya_type
        group.use_fake_user = True
    cat = category or TYPES[maya_type]["cat"]
    used = [list_entry(g) for g in all_nodes() if g is not group and g.get(LIST_PROP) is not None]
    index = 1 + max((u[1] for u in used if u[0] == cat), default=-1)
    from . import cmds_arnold_ops     # Arnold nodes share Maya's default lists (tag arnold)
    index = max(index, cmds_arnold_ops.list_floor(cat))
    group[LIST_PROP] = f"{cat}:{index}"
    _put(group, ATTRS_PROP, {})
    _put(group, IN_PROP, {})
    _build_group(group)
    return group


# --- stored values --------------------------------------------------------------------------------------------------

def _multi_spec(maya_type, key):
    m = _MULTI.match(key.split(".")[0])
    return (m.group(1), int(m.group(2)), TYPES[maya_type].get("multi", {}).get(m.group(1))) if m else (None, None, None)


def raw_value(group, plug):
    """The set or default value at ``plug.key`` (a float, bool, int, str or tuple)."""
    store = _dict(group, ATTRS_PROP)
    if plug.key in store:
        v = store[plug.key]
        return tuple(float(x) for x in v) if isinstance(v, (list, tuple)) else v
    base, index, mspec = _multi_spec(type_of(group), plug.key)
    if mspec is not None and index in mspec.get("defaults", {}):
        field = plug.key.split(".", 1)[1] if "." in plug.key else None
        return mspec["defaults"][index].get(field, plug.default)
    return plug.default


def multi_indices(group, base):
    """Indices of multi attribute ``base`` that exist (set, connected or Maya's default elements)."""
    out = set()
    mspec = TYPES[type_of(group)].get("multi", {}).get(base, {})
    out |= set(mspec.get("defaults", {}))
    for key in list(_dict(group, ATTRS_PROP)) + list(_dict(group, IN_PROP)):
        m = _MULTI.match(key.split(".")[0])
        if m and m.group(1) == base:
            out.add(int(m.group(2)))
    return sorted(out)


def _cast(kind, v):
    if kind == B:
        return bool(v)
    if kind == I:
        return int(v)
    if kind == S:
        return str(v)
    return float(v)


def set_value(group, plug, values):
    """setAttr on an input plug (a whole compound takes all its components)."""
    vals = list(_flatten(values))
    store = _dict(group, ATTRS_PROP)
    if plug.kind in (V2, V3):
        cur = list(raw_value(group, plug))
        if plug.comp is not None:
            if len(vals) != 1:
                raise RuntimeError(f"setAttr: {group.name}.{plug.name} takes one value")
            cur[plug.comp] = float(vals[0])
        else:
            if len(vals) != len(cur):
                raise RuntimeError(f"setAttr: {group.name}.{plug.name} takes {len(cur)} values")
            cur = [float(v) for v in vals]
        store[plug.key] = cur
    else:
        if len(vals) != 1:
            raise RuntimeError(f"setAttr: {group.name}.{plug.name} takes one value")
        store[plug.key] = _cast(plug.kind, vals[0])
    _put(group, ATTRS_PROP, store)
    if type_of(group) == "file" and plug.key == "fileTextureName":
        from .cmds_nodes import FILE_NAME_PROP
        group[FILE_NAME_PROP] = str(vals[0])


# --- the three back ends --------------------------------------------------------------------------------------------

def _smooth(s):
    return s * s * (3.0 - 2.0 * s)


def _ramp_py(t, points):
    if not points:
        return 0.0
    if t <= points[0][0]:
        return points[0][1]
    for (p0, v0, interp), (p1, v1, _i) in zip(points, points[1:]):
        if t <= p1:
            if interp == 0 or p1 - p0 < 1e-12:
                return v0
            s = (t - p0) / (p1 - p0)
            return v0 + (v1 - v0) * (_smooth(s) if interp in (2, 3) else s)
    return points[-1][1]


class _Py:
    """Python numbers."""
    const = staticmethod(float)
    add = staticmethod(lambda a, b: a + b)
    sub = staticmethod(lambda a, b: a - b)
    mul = staticmethod(lambda a, b: a * b)
    div = staticmethod(lambda a, b: a / b if b != 0 else 0.0)
    pow = staticmethod(lambda a, b: math.pow(a, b) if a > 0 or float(b).is_integer() else 0.0)
    min = staticmethod(min)
    max = staticmethod(max)
    gt = staticmethod(lambda a, b: 1.0 if a > b else 0.0)
    lt = staticmethod(lambda a, b: 1.0 if a < b else 0.0)
    eq = staticmethod(lambda a, b: 1.0 if a == b else 0.0)
    select = staticmethod(lambda c, a, b: a if c > 0.5 else b)
    ramp = staticmethod(_ramp_py)

    @staticmethod
    def fn(name, *args):
        return _fn_py(name, *[float(a) for a in args])

    @staticmethod
    def is_const(v):
        return True


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


_FN_PY = {"floor": math.floor, "ceil": math.ceil, "round": round, "trunc": math.trunc, "sin": math.sin,
          "cos": math.cos, "tan": math.tan, "asin": math.asin, "acos": math.acos, "atan": math.atan,
          "atan2": math.atan2, "fmod": math.fmod, "log": math.log, "sqrt": math.sqrt}


def _fn_py(name, *args):
    """A math function in Python; 0 outside its domain (Maya's nodes give 0 rather than an error)."""
    try:
        return float(_FN_PY[name](*args))
    except (ValueError, ZeroDivisionError, OverflowError):
        return 0.0


class _Expr:
    """Driver expression strings (Blender's simple expressions: no Python needed); numbers stay numbers."""

    @classmethod
    def fn(cls, name, *args):
        if all(_num(a) for a in args):
            return _fn_py(name, *args)
        return f"{name}({', '.join(str(cls._s(a)) for a in args)})"

    @staticmethod
    def const(v):
        return float(v)

    @staticmethod
    def is_const(v):
        return _num(v)

    @staticmethod
    def _s(v):
        return repr(float(v)) if _num(v) else v

    @classmethod
    def _op(cls, py, fmt, a, b):
        if _num(a) and _num(b):
            return py(a, b)
        return fmt.format(cls._s(a), cls._s(b))

    @classmethod
    def add(cls, a, b):
        return cls._op(_Py.add, "({} + {})", a, b)

    @classmethod
    def sub(cls, a, b):
        return cls._op(_Py.sub, "({} - {})", a, b)

    @classmethod
    def mul(cls, a, b):
        return cls._op(_Py.mul, "({} * {})", a, b)

    @classmethod
    def div(cls, a, b):
        if _num(b) and b != 0:
            return cls._op(_Py.div, "({} / {})", a, b)
        return cls._op(_Py.div, "(({0}) / ({1}) if ({1}) != 0 else 0.0)", a, b)

    @classmethod
    def pow(cls, a, b):
        return cls._op(_Py.pow, "pow({}, {})", a, b)

    @classmethod
    def min(cls, a, b):
        return cls._op(min, "min({}, {})", a, b)

    @classmethod
    def max(cls, a, b):
        return cls._op(max, "max({}, {})", a, b)

    @classmethod
    def gt(cls, a, b):
        return cls._op(_Py.gt, "({} > {})", a, b)

    @classmethod
    def lt(cls, a, b):
        return cls._op(_Py.lt, "({} < {})", a, b)

    @classmethod
    def eq(cls, a, b):
        return cls._op(_Py.eq, "({} == {})", a, b)

    @classmethod
    def select(cls, c, a, b):
        if _num(c):
            return a if c > 0.5 else b
        return f"({cls._s(a)} if {c} else {cls._s(b)})"

    @classmethod
    def ramp(cls, t, points):
        if _num(t):
            return _ramp_py(t, points)
        if not points:
            return 0.0
        ts = cls._s(t)
        out = repr(float(points[-1][1]))
        for (p0, v0, interp), (p1, v1, _i) in reversed(list(zip(points, points[1:]))):
            if interp == 0 or p1 - p0 < 1e-12:
                seg = repr(float(v0))
            else:
                s = f"(({ts} - {p0!r}) / {float(p1 - p0)!r})"
                if interp in (2, 3):
                    s = f"({s} * {s} * (3.0 - 2.0 * {s}))"
                seg = f"({float(v0)!r} + {float(v1 - v0)!r} * {s})"
            out = f"({seg} if {ts} <= {float(p1)!r} else {out})"
        return f"({float(points[0][1])!r} if {ts} <= {float(points[0][0])!r} else {out})"


class _Nodes:
    """Shader Math nodes in a node tree (numbers fold into numbers)."""

    def __init__(self, tree):
        self.tree = tree
        self.y = 0

    const = staticmethod(float)

    @staticmethod
    def is_const(v):
        return _num(v)

    def _new(self, kind):
        n = self.tree.nodes.new(kind)
        n.location = (0, self.y)
        self.y -= 160
        return n

    def feed(self, sock, v):
        if _num(v):
            sock.default_value = float(v) if not hasattr(sock.default_value, "__len__") else \
                [float(v)] * len(sock.default_value)
        else:
            self.tree.links.new(v, sock)

    def _math(self, op, py, a, b):
        if _num(a) and _num(b):
            return py(a, b)
        n = self._new("ShaderNodeMath")
        n.operation = op
        self.feed(n.inputs[0], a)
        self.feed(n.inputs[1], b)
        return n.outputs[0]

    _FN_OPS = {"floor": 'FLOOR', "ceil": 'CEIL', "round": 'ROUND', "trunc": 'TRUNC', "sin": 'SINE',
               "cos": 'COSINE', "tan": 'TANGENT', "asin": 'ARCSINE', "acos": 'ARCCOSINE', "atan": 'ARCTANGENT',
               "atan2": 'ARCTAN2', "fmod": 'MODULO', "log": 'LOGARITHM', "sqrt": 'SQRT'}

    def fn(self, name, *args):
        if all(_num(a) for a in args):
            return _fn_py(name, *args)
        n = self._new("ShaderNodeMath")
        n.operation = self._FN_OPS[name]
        for sock, a in zip(n.inputs, args):
            self.feed(sock, a)
        return n.outputs[0]

    def add(self, a, b):
        return self._math('ADD', _Py.add, a, b)

    def sub(self, a, b):
        return self._math('SUBTRACT', _Py.sub, a, b)

    def mul(self, a, b):
        return self._math('MULTIPLY', _Py.mul, a, b)

    def div(self, a, b):
        return self._math('DIVIDE', _Py.div, a, b)

    def pow(self, a, b):
        return self._math('POWER', _Py.pow, a, b)

    def min(self, a, b):
        return self._math('MINIMUM', min, a, b)

    def max(self, a, b):
        return self._math('MAXIMUM', max, a, b)

    def gt(self, a, b):
        return self._math('GREATER_THAN', _Py.gt, a, b)

    def lt(self, a, b):
        return self._math('LESS_THAN', _Py.lt, a, b)

    def eq(self, a, b):
        if _num(a) and _num(b):
            return _Py.eq(a, b)
        n = self._new("ShaderNodeMath")
        n.operation = 'COMPARE'
        self.feed(n.inputs[0], a)
        self.feed(n.inputs[1], b)
        n.inputs[2].default_value = 0.0
        return n.outputs[0]

    def select(self, c, a, b):
        if _num(c):
            return a if c > 0.5 else b
        return self.add(b, self.mul(c, self.sub(a, b)))

    def ramp(self, t, points):
        if _num(t):
            return _ramp_py(t, points)
        n = self._new("ShaderNodeValToRGB")
        self.feed(n.inputs[0], t)
        cr = n.color_ramp
        cr.interpolation = {0: 'CONSTANT', 2: 'EASE', 3: 'B_SPLINE'}.get(points[0][2] if points else 1, 'LINEAR')
        els = cr.elements
        while len(els) > max(1, len(points)):
            els.remove(els[-1])
        for i, (p, v, _interp) in enumerate(points):
            el = els[i] if i < len(els) else els.new(p)
            el.position = p
            el.color = (v, v, v, 1.0)
        return n.outputs[0]


# --- per-type math ---------------------------------------------------------------------------------------------------

def _points(k, base, pos, val, interp, comp=None):
    """[(position, value, interp)] of a ramp multi, sorted by position."""
    out = []
    for i in k(base + "[]"):
        v = k(f"{base}[{i}].{val}")
        out.append((float(k(f"{base}[{i}].{pos}")), float(v[comp] if comp is not None else v),
                    int(k(f"{base}[{i}].{interp}"))))
    return sorted(out, key=lambda p: p[0])


def _cmp(A, op, a, b):
    if op == 0:
        return A.eq(a, b)
    if op == 1:
        return A.sub(1.0, A.eq(a, b))
    if op == 2:
        return A.gt(a, b)
    if op == 3:
        return A.sub(1.0, A.lt(a, b))
    if op == 4:
        return A.lt(a, b)
    return A.sub(1.0, A.gt(a, b))


def _compute(maya_type, A, g, k, leaf):
    """Output leaf ``leaf`` of a node: ``g(input leaf)`` = a back-end value, ``k(name)`` = a Python constant
    (enum attributes, ``base[]`` = a multi's indices, multi fields)."""
    last = leaf[-1]
    if maya_type == "multiplyDivide":
        a, b = g("input1" + last), g("input2" + last)
        op = k("operation")
        return A.mul(a, b) if op == 1 else A.div(a, b) if op == 2 else A.pow(a, b) if op == 3 else a
    if maya_type == "reverse":
        return A.sub(1.0, g("input" + last))
    if maya_type == "blendColors":
        b = g("blender")
        return A.add(A.mul(g("color1" + last), b), A.mul(g("color2" + last), A.sub(1.0, b)))
    if maya_type == "clamp":
        return A.min(A.max(g("input" + last), g("min" + last)), g("max" + last))
    if maya_type == "condition":
        c = _cmp(A, k("operation"), g("firstTerm"), g("secondTerm"))
        return A.select(c, g("colorIfTrue" + last), g("colorIfFalse" + last))
    if maya_type == "setRange":
        lo, hi, olo, ohi = g("min" + last), g("max" + last), g("oldMin" + last), g("oldMax" + last)
        t = A.div(A.sub(g("value" + last), olo), A.sub(ohi, olo))
        out = A.add(lo, A.mul(t, A.sub(hi, lo)))
        return A.max(A.min(out, A.max(lo, hi)), A.min(lo, hi))
    if maya_type == "plusMinusAverage":
        op = k("operation")
        if leaf == "output1D":
            vals = [g(f"input1D[{i}]") for i in k("input1D[]")]
        else:
            base = "input2D" if leaf.startswith("output2D") else "input3D"
            vals = [g(f"{base}[{i}].{base}{last}") for i in k(base + "[]")]
        if not vals:
            return 0.0
        out = vals[0]
        if op == 0:
            return out
        for v in vals[1:]:
            out = A.sub(out, v) if op == 2 else A.add(out, v)
        return A.div(out, float(len(vals))) if op == 3 else out
    if maya_type == "remapValue":
        t = A.div(A.sub(g("inputValue"), g("inputMin")), A.sub(g("inputMax"), g("inputMin")))
        if leaf == "outValue":
            y = A.ramp(t, _points(k, "value", "value_Position", "value_FloatValue", "value_Interp"))
            return A.add(g("outputMin"), A.mul(y, A.sub(g("outputMax"), g("outputMin"))))
        return A.ramp(t, _points(k, "color", "color_Position", "color_Color", "color_Interp", "RGB".index(last)))
    more = _compute_more(maya_type, A, g, k, leaf)
    if more is not None:
        return more
    return _texture_value(maya_type, g, k, leaf)


def _abs(A, a):
    return A.max(a, A.sub(0.0, a))


def _contrast(A, v, c, b):
    """Maya's contrast: a power curve on each side of the bias (the mid point stays)."""
    lo = A.mul(b, A.pow(A.div(v, b), c))
    hi = A.sub(1.0, A.mul(A.sub(1.0, b), A.pow(A.div(A.sub(1.0, v), A.sub(1.0, b)), c)))
    return A.select(A.lt(v, b), lo, hi)


def _hsv_to_rgb(h, s, v):
    import colorsys
    return colorsys.hsv_to_rgb((h / 360.0) % 1.0, s, v)


def _rgb_to_hsv(r, g, b):
    import colorsys
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return h * 360.0, s, v


def _py_only(A, values, fn):
    """Python-only maths (HSV): numbers in = a number out; a live network (driver / shader nodes, which have their
    own builders) gets the value at the current inputs' defaults (0.0)."""
    if all(_num(v) for v in values):
        return fn(*[float(v) for v in values])
    return 0.0


def _compute_more(maya_type, A, g, k, leaf):
    """Outputs of the utility nodes added after the first set (None: not one of them)."""
    maya_type = MATH_DL.get(maya_type, maya_type)
    last = leaf[-1]
    math_out = _compute_math(maya_type, A, g, k, leaf)
    if math_out is not None:
        return math_out
    if maya_type == "contrast":
        return _contrast(A, g("value" + last), g("contrast" + last), g("bias" + last))
    if maya_type == "gammaCorrect":
        return A.pow(g("value" + last), A.div(1.0, g("gamma" + last)))
    if maya_type == "luminance":
        return A.add(A.add(A.mul(g("valueR"), 0.3), A.mul(g("valueG"), 0.59)), A.mul(g("valueB"), 0.11))
    if maya_type == "hsvToRgb":
        vals = [g("inHsv" + c) for c in "RGB"]
        return _py_only(A, vals, lambda h, s, v: _hsv_to_rgb(h, s, v)["RGB".index(last)])
    if maya_type == "rgbToHsv":
        vals = [g("inRgb" + c) for c in "RGB"]
        return _py_only(A, vals, lambda r, g2, b: _rgb_to_hsv(r, g2, b)["HSV".index(last)])
    if maya_type == "remapColor":
        base = {"R": "red", "G": "green", "B": "blue"}[last]
        t = A.div(A.sub(g("color" + last), g("inputMin")), A.sub(g("inputMax"), g("inputMin")))
        y = A.ramp(t, _points(k, base, f"{base}_Position", f"{base}_FloatValue", f"{base}_Interp"))
        return A.add(g("outputMin"), A.mul(y, A.sub(g("outputMax"), g("outputMin"))))
    if maya_type == "remapHsv":
        vals = [g("color" + c) for c in "RGB"] + [g(n) for n in ("inputMin", "inputMax", "outputMin", "outputMax")]
        ramps = [_points(k, b, f"{b}_Position", f"{b}_FloatValue", f"{b}_Interp")
                 for b in ("hue", "saturation", "value")]

        def remap(r, g2, b, imn, imx, omn, omx):
            h, s, v = _rgb_to_hsv(r, g2, b)
            out = []
            for x, pts, scale in ((h / 360.0, ramps[0], 360.0), (s, ramps[1], 1.0), (v, ramps[2], 1.0)):
                t = (x - imn) / (imx - imn) if imx != imn else 0.0
                out.append((omn + _ramp_py(t, pts) * (omx - omn)) * scale)
            return _hsv_to_rgb(*out)["RGB".index(last)]
        return _py_only(A, vals, remap)
    if maya_type == "blendTwoAttr":
        ins = [g(f"input[{i}]") for i in k("input[]")]
        if not ins:
            return 0.0
        b = g("attributesBlender")
        return A.add(A.mul(ins[0], A.sub(1.0, b)), A.mul(ins[1], b)) if len(ins) > 1 else ins[0]
    if maya_type in ("sum", "multiply"):
        ins = [g(f"input[{i}]") for i in k("input[]")]
        if not ins:
            return 0.0
        out = ins[0]
        for v in ins[1:]:
            out = A.add(out, v) if maya_type == "sum" else A.mul(out, v)
        return out
    if maya_type == "absolute":
        return _abs(A, g("input"))
    if maya_type == "divide":
        return A.div(g("input1"), g("input2"))
    if maya_type == "lerp":
        a = g("input1")
        return A.add(a, A.mul(A.sub(g("input2"), a), g("weight")))
    if maya_type == "samplerInfo":
        return 0.0                          # no surface point outside a render
    if maya_type == "layeredTexture":
        return _layered_value(A, g, k, leaf)
    if TYPES.get(maya_type, {}).get("cat") == UTILITY:
        return 0.0                          # outputs only a render gives (uvChooser, particleSamplerInfo)
    return None


def _vec(g, base):
    return [g(base + c) for c in "XYZ"]


def _dot(A, a, b):
    return A.add(A.add(A.mul(a[0], b[0]), A.mul(a[1], b[1])), A.mul(a[2], b[2]))


def _cross(A, a, b):
    return [A.sub(A.mul(a[1], b[2]), A.mul(a[2], b[1])), A.sub(A.mul(a[2], b[0]), A.mul(a[0], b[2])),
            A.sub(A.mul(a[0], b[1]), A.mul(a[1], b[0]))]


def _rotate_py(v, r):
    from mathutils import Euler, Vector
    return tuple(Vector(v) @ Euler([math.radians(x) for x in r], 'XYZ').to_matrix().transposed())


def _compute_math(t, A, g, k, leaf):
    """Maya 2026 Math (and Math Linear) utilities, lookdevKit Float / Color utilities; None: not one of them."""
    last = leaf[-1]
    if t in MATH_UNARY:
        return A.fn(MATH_UNARY[t], g("input"))
    if t in MATH_BINARY:
        a, b = g("input1"), g("input2")
        return {"equal": lambda: A.eq(a, b), "greaterThan": lambda: A.gt(a, b), "lessThan": lambda: A.lt(a, b),
                "max": lambda: A.max(a, b), "min": lambda: A.min(a, b), "subtract": lambda: A.sub(a, b),
                "power": lambda: A.pow(a, b), "modulo": lambda: A.fn("fmod", a, b),
                "atan2": lambda: A.fn("atan2", a, b), "add": lambda: A.add(a, b),
                "mult": lambda: A.mul(a, b)}[t]()
    if t == "log":
        return A.fn("log", g("input"), g("base"))
    if t == "average":
        ins = [g(f"input[{i}]") for i in k("input[]")]
        if not ins:
            return 0.0
        out = ins[0]
        for v in ins[1:]:
            out = A.add(out, v)
        return A.div(out, float(len(ins)))
    if t == "inverseLerp":
        a = g("input1")
        return A.div(A.sub(g("interpolation"), a), A.sub(g("input2"), a))
    if t == "clampRange":
        return A.min(A.max(g("input"), g("minimum")), g("maximum"))
    if t == "smoothStep":
        lo = g("leftEdge")
        x = A.min(A.max(A.div(A.sub(g("input"), lo), A.sub(g("rightEdge"), lo)), 0.0), 1.0)
        return A.mul(A.mul(x, x), A.sub(3.0, A.mul(2.0, x)))
    if t == "pi":
        return A.mul(g("multiplier"), math.pi)
    if t == "crossProduct":
        return _cross(A, _vec(g, "input1"), _vec(g, "input2"))["XYZ".index(last)]
    if t == "dotProduct":
        return _dot(A, _vec(g, "input1"), _vec(g, "input2"))
    if t == "length":
        v = _vec(g, "input")
        return A.pow(_dot(A, v, v), 0.5)
    if t == "normalize":
        v = _vec(g, "input")
        return A.div(v["XYZ".index(last)], A.pow(_dot(A, v, v), 0.5))
    if t == "distanceBetween":
        d = [A.sub(a, b) for a, b in zip(_vec(g, "point1"), _vec(g, "point2"))]
        return A.pow(_dot(A, d, d), 0.5)
    if t == "rotateVector":
        vals = _vec(g, "input") + _vec(g, "rotation")
        return _py_only(A, vals, lambda *x: _rotate_py(x[:3], x[3:])["XYZ".index(last)])
    if t == "vectorProduct":
        a, b, op = _vec(g, "input1"), _vec(g, "input2"), k("operation")
        out = _dot(A, a, b) if op == 1 else _cross(A, a, b)["XYZ".index(last)] if op == 2 else a["XYZ".index(last)]
        if k("normalizeOutput") and op == 2:
            c = _cross(A, a, b)
            out = A.div(out, A.pow(_dot(A, c, c), 0.5))
        return out
    if t == "floatConstant":
        return g("inFloat")
    if t in ("floatMath", "floatComposite"):
        a, b = g("floatA"), g("floatB")
        out = _float_op(A, k("operation"), a, b)
        return A.add(a, A.mul(A.sub(out, a), g("factor"))) if t == "floatComposite" else out
    if t == "floatCorrect":
        v = A.pow(A.add(A.mul(g("inFloat"), g("gain")), g("offset")), A.div(1.0, g("gammaScale")))
        return A.min(A.max(v, g("clampMin")), g("clampMax")) if k("clampOutput") else v
    if t == "unitConversion":
        return A.mul(g("input"), g("conversionFactor"))
    if t == "colorConstant":
        return g("inAlpha") if leaf == "outAlpha" else g("inColor" + last)
    if t in ("colorMath", "colorComposite"):
        ch = "alpha" if leaf == "outAlpha" else "color"
        a = g("alphaA") if ch == "alpha" else g("colorA" + last)
        b = g("alphaB") if ch == "alpha" else g("colorB" + last)
        out = _float_op(A, k("operation"), a, b)
        return A.add(a, A.mul(A.sub(out, a), g("factor"))) if t == "colorComposite" else out
    if t == "colorCorrect":
        if leaf == "outAlpha":
            return A.add(A.mul(g("inAlpha"), g("alphaGain")), g("alphaOffset"))
        return A.add(A.mul(g("inColor" + last), g("colGain" + last)), g("colOffset" + last))
    if t == "channels":
        src = [g("inColorR"), g("inColorG"), g("inColorB"), g("inAlpha")]
        pick = k("channelA" if leaf == "outAlpha" else "channel" + last)
        return src[pick] if 0 <= int(pick) < 4 else 0.0
    return None


def _float_op(A, op, a, b):
    """floatMath / colorMath operation: 0 add, 1 subtract, 2 multiply, 3 divide, 4 min, 5 max, 6 power."""
    return {0: A.add, 1: A.sub, 2: A.mul, 3: A.div, 4: A.min, 5: A.max, 6: A.pow}.get(int(op), A.add)(a, b)


def _layered_value(A, g, k, leaf):
    """layeredTexture output: the visible layers composited bottom (last index) to top (Over)."""
    rgb, alpha = [0.0, 0.0, 0.0], 0.0
    for i in reversed(k("inputs[]")):
        if not k(f"inputs[{i}].isVisible"):
            continue
        a = g(f"inputs[{i}].alpha")
        col = [g(f"inputs[{i}].color{c}") for c in "RGB"]
        rgb = [A.add(A.mul(c, a), A.mul(r, A.sub(1.0, a))) for c, r in zip(col, rgb)]
        alpha = A.add(a, A.mul(alpha, A.sub(1.0, a)))
    if leaf == "outAlpha":
        return alpha
    if leaf.startswith("outTransparency"):
        return A.sub(1.0, alpha)
    return rgb["RGB".index(leaf[-1])]


def _texture_value(maya_type, g, k, leaf):
    """Python value of a texture / place2d / bump output at uv (0, 0) (no image or noise lookup)."""
    if maya_type == "place2dTexture":
        if leaf.startswith("outUvFilterSize"):
            return 0.0
        return g("offsetU") if leaf == "outU" else g("offsetV")
    if maya_type in ("bump2d", "bump3d"):
        return g("normalCamera" + leaf[-1])
    if leaf.startswith("outNormal"):
        return 0.0
    rgb = [g("defaultColor" + c) for c in "RGB"]
    if maya_type == "checker":
        rgb = [g("color1" + c) for c in "RGB"]
    elif maya_type == "grid":                     # uv (0, 0) is on a grid line
        rgb = [g("lineColor" + c) for c in "RGB"]
    elif maya_type == "ramp":
        pts = [_points(k, "colorEntryList", "position", "color", "position", i) for i in range(3)]
        rgb = [_ramp_py(0.0, [(p, v, 1) for p, v, _x in pts[i]]) if pts[i] else 0.0 for i in range(3)]
    rgb = [c * g("colorGain" + x) + g("colorOffset" + x) for c, x in zip(rgb, "RGB")]
    if leaf == "outAlpha":
        alpha = 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2] if k("alphaIsLuminance") else 1.0
        return alpha * g("alphaGain") + g("alphaOffset")
    if leaf.startswith("outTransparency"):
        return 0.0
    return rgb["RGB".index(leaf[-1])]


# --- evaluation (getAttr) ---------------------------------------------------------------------------------------------

def _source(group_or_id, leaf_or_plug):
    """The source plug text feeding destination plug ``leaf_or_plug`` (a leaf, or its compound), with the
    component to take from a compound source (or None)."""
    conns = _dict(group_or_id, IN_PROP)
    name = leaf_or_plug.name if isinstance(leaf_or_plug, Plug) else leaf_or_plug
    if name in conns:
        return conns[name], None
    if isinstance(leaf_or_plug, Plug) and leaf_or_plug.comp is not None and leaf_or_plug.key in conns:
        return conns[leaf_or_plug.key], leaf_or_plug.comp
    return None, None


def _konst(group):
    """``k`` for _compute: constants of ``group``."""
    maya_type = type_of(group)

    def k(name):
        if name.endswith("[]"):
            return multi_indices(group, name[:-2])
        plug = resolve(maya_type, name)
        return raw_value(group, plug) if plug is not None else 0
    return k


def _eval_source(text, comp, depth):
    node, attr = _nodes.split_plug(text)
    src = group_of(node)
    if src is not None:
        v = evaluate(src, attr, depth + 1)
    else:
        v = _shim.getAttr(text)
    if isinstance(v, list) and len(v) == 1 and isinstance(v[0], tuple):
        v = v[0]
    if comp is not None and isinstance(v, (tuple, list)):
        return float(v[comp])
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else v


def evaluate(group, attr, depth=0):
    """Python value of ``group.attr`` (inputs: connected source or set value; outputs: computed)."""
    if depth > 64:
        raise RuntimeError(f"getAttr: {group.name}.{attr}: cycle in the shading network")
    maya_type = type_of(group)
    plug = attr if isinstance(attr, Plug) else resolve(maya_type, attr)
    if plug is None:
        raise ValueError(f"No attribute '{attr}' on {group.name}")
    if plug.compound:
        return tuple(evaluate(group, leaf, depth) for leaf in _leaf_names(plug))
    if plug.kind == M:
        return None
    if plug.output:
        def g(leaf):
            return float(evaluate(group, leaf, depth))
        return float(_compute(maya_type, _Py, g, _konst(group), plug.name))
    text, comp = _source(group, plug)
    if text is not None:
        return _eval_source(text, comp, depth)
    v = raw_value(group, plug)
    return float(v[plug.comp]) if plug.comp is not None else v


def maya_value(group, attr):
    """getAttr's result: compounds as [(x, y, z)], numbers as Maya's types."""
    plug = resolve(type_of(group), attr)
    if plug is None:
        raise ValueError(f"No attribute '{attr}' on {group.name}")
    v = evaluate(group, plug)
    if plug.compound:
        return [tuple(float(x) for x in v)]
    if plug.kind == M:
        return [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0]
    if plug.kind == B:
        return bool(v)
    if plug.kind == I:
        return int(v)
    if plug.kind == S:
        return v if v else (None if plug.name in _EMPTY_NONE else "")
    return float(v)


_EMPTY_NONE = set()


# --- connections ------------------------------------------------------------------------------------------------------

def _dag_plug(text):
    """(object, Maya long attribute) of a DAG plug, or None."""
    from .cmds_connections import _plug
    try:
        return _plug(text)
    except (ValueError, RuntimeError):
        return None


def _material(name):
    found = _nodes._node(name)
    return found.data if found is not None and found.kind == 'MATERIAL' else None


_MAT_EXTRA = {"normalCamera": "normalCamera", "n": "normalCamera", "c": "color", "it": "transparency"}


def _material_attr(mat, attr):
    from . import cmds_material_ops
    attr = _MAT_EXTRA.get(attr, attr)
    if attr == "normalCamera":
        return attr
    if cmds_material_ops.value(mat, attr) is cmds_material_ops.MISSING:
        from .cmds_attributes import _COLOR_ATTRS
        if attr not in _COLOR_ATTRS:
            return None
    return attr


def _canonical(text):
    """(kind 'SN' / 'MAT' / 'DAG', owner, canonical plug name or leaves) of a plug text."""
    node, attr = _nodes.split_plug(text)
    group = group_of(node)
    if group is not None:
        plug = resolve(type_of(group), attr)
        if plug is None:
            raise RuntimeError(f"connectAttr: No attribute '{attr}' on {node}")
        return 'SN', group, plug
    mat = _material(node)
    if mat is not None:
        name = _material_attr(mat, attr)
        if name is None:
            raise RuntimeError(f"connectAttr: No attribute '{attr}' on {node}")
        return 'MAT', mat, name
    found = _dag_plug(text)
    if found is None:
        raise RuntimeError(f"connectAttr: No object matches name: {text}")
    return 'DAG', found[0], found[1]


def _src_leaves(kind, owner, attr):
    if kind == 'SN':
        return [f"{owner.name}.{n}" for n in _leaf_names(attr)], attr.compound
    from .cmds_connections import _ce
    leaves = _ce().leaves(attr)
    return [f"{owner.name}.{n}" for n in leaves], len(leaves) > 1


def involved(plugs):
    """True when a connection command is about a shading node of this module."""
    for p in plugs:
        if group_of(_nodes.split_plug(p)[0]) is not None:
            return True
    return False


SG_DISP_PROP = "allset_sn_sg_disp"   # scene: {shading group: "displacementShader node.displacement" feeding it}


def _sg_names():
    from ..operators import material
    from .cmds_uv_ops import _groups
    return set(_groups()) | {material.shading_group_name(m) for m in bpy.data.materials if not m.is_grease_pencil}


def _connect_sg_displacement(src_text, dst_text, force):
    """``connectAttr disp.displacement blinn1SG.displacementShader``: stored per shading group (read by
    ``displacement_source``); Maya's message, or None when ``dst_text`` isn't a shading group's displacementShader."""
    node, attr = _nodes.split_plug(dst_text)
    if attr not in ("displacementShader", "ds") or node not in _sg_names():
        return None
    snode, sattr = _nodes.split_plug(src_text)
    group = group_of(snode)
    plug = resolve(type_of(group), sattr) if group is not None and sattr else None
    if plug is None or plug.compound:
        raise RuntimeError(f"connectAttr: The attribute '{src_text}' cannot be connected to '{node}.{attr}'.")
    store = _dict(bpy.context.scene, SG_DISP_PROP)
    if node in store and not force:
        raise RuntimeError(f"connectAttr: The destination attribute '{node}.displacementShader' is already "
                           f"connected.")
    store[node] = f"{group.name}.{plug.name}"
    _put(bpy.context.scene, SG_DISP_PROP, store)
    return f"Connected {store[node]} to {node}.displacementShader."


def displacement_source(mat):
    """(displacement node group, its plug) feeding the displacementShader of ``mat``'s shading group, or None."""
    from ..operators import material
    from .cmds_uv_ops import _groups
    store = _dict(bpy.context.scene, SG_DISP_PROP)
    names = [sg for sg, m in _groups().items() if m == mat.name] + [material.shading_group_name(mat)]
    for sg in names:
        if sg in store:
            node, attr = _nodes.split_plug(store[sg])
            group = group_of(node)
            if group is not None:
                return group, attr
    return None


def connect(src_text, dst_text, force=False):
    """connectAttr between shading nodes, a shading node and a material, or a shading node and an object."""
    done = _connect_sg_displacement(src_text, dst_text, force)
    if done is not None:
        return done
    placed = _placement(src_text, dst_text)
    if placed is not None:
        group, conns = placed
        if "placementMatrix" in conns and not force:
            raise RuntimeError(f"connectAttr: The destination attribute '{group.name}.placementMatrix' is already "
                               f"connected.")
        conns["placementMatrix"] = str(src_text)
        _put(group, IN_PROP, conns)
        refresh()
        return f"Connected {src_text} to {group.name}.placementMatrix."
    skind, sown, sattr = _canonical(src_text)
    dkind, down, dattr = _canonical(dst_text)
    if dkind == 'SN' and dattr.output:
        raise RuntimeError(f"connectAttr: The destination attribute '{down.name}.{dattr.name}' is an output.")
    if skind == 'SN':
        s_name = f"{sown.name}.{sattr.name}"
        s_leaves, s_compound = [f"{sown.name}.{n}" for n in _leaf_names(sattr)], sattr.compound
    else:
        s_leaves, s_compound = _src_leaves(skind, sown, sattr)
        s_name = f"{sown.name}.{sattr}"
    if dkind == 'MAT':
        conns = _dict(down, IN_PROP)
        if dattr in conns and not force:
            raise RuntimeError(f"connectAttr: The destination attribute '{down.name}.{dattr}' is already connected.")
        conns[dattr] = s_name
        _put(down, IN_PROP, conns)
    elif dkind == 'SN':
        d_leaves = _leaf_names(dattr)
        conns = _dict(down, IN_PROP)
        if skind == 'SN' and len(d_leaves) == len(s_leaves) and (dattr.compound == s_compound):
            pairs = [(dattr.name, s_name)]
        elif len(d_leaves) == len(s_leaves):
            pairs = list(zip(d_leaves, s_leaves))
        else:
            raise RuntimeError(f"connectAttr: The attribute '{s_name}' cannot be connected to "
                               f"'{down.name}.{dattr.name}'.")
        for d, _s in pairs:
            busy = d in conns or any(k.startswith(d + ".") or k in d_leaves for k in conns) or \
                (dattr.comp is not None and dattr.key in conns)
            if busy and not force:
                raise RuntimeError(f"connectAttr: The destination attribute '{down.name}.{d}' is already connected.")
        for d, _s in pairs:                      # a new connection replaces the old ones on the same plug
            for key in [key for key in conns if key == d or key in d_leaves or key == dattr.key
                        and dattr.comp is not None]:
                del conns[key]
        conns.update(dict(pairs))
        _put(down, IN_PROP, conns)
    else:                                        # an object attribute driven by the network
        from .cmds_connections import _ce
        d_leaves = _ce().leaves(dattr)
        if len(d_leaves) != len(s_leaves):
            raise RuntimeError(f"connectAttr: The attribute '{s_name}' cannot be connected to "
                               f"'{down.name}.{dattr}'.")
        conns = _dict(down, IN_PROP)
        for d in d_leaves:
            res = _ce().resolve(down, d)
            if res is None:
                raise RuntimeError(f"connectAttr: No attribute '{d}' on {down.name}")
            fc = _ce()._fcurve(down, res[0], res[1])
            if fc is not None and d not in conns and not force:
                raise RuntimeError(f"connectAttr: The destination attribute '{down.name}.{d}' is already connected.")
        conns.update(dict(zip(d_leaves, s_leaves)))
        _put(down, IN_PROP, conns)
    refresh()
    return f"Connected {s_name} to {_display(dkind, down, dattr)}."


def _display(kind, owner, attr):
    return f"{owner.name}.{attr.name if isinstance(attr, Plug) else attr}"


def _matches(stored, text):
    """Stored source ``stored`` is ``text`` or one of its leaves / its compound."""
    return stored == text or stored.startswith(text + ".") or stored.rsplit(".", 1)[0] == text


def _placement(src_text, dst_text):
    """(texture group, its connections) when ``dst_text`` is a 3D texture's placementMatrix fed by an object's
    matrix (a place3dTexture's worldInverseMatrix), else None."""
    node, attr = _nodes.split_plug(dst_text)
    group = group_of(node)
    plug = resolve(type_of(group), attr) if group is not None else None
    if plug is None or plug.kind != M:
        return None
    if bpy.data.objects.get(_nodes.split_plug(src_text)[0]) is None:
        raise RuntimeError(f"connectAttr: No object matches name: {src_text}")
    return group, _dict(group, IN_PROP)


def disconnect(src_text, dst_text):
    placed = _placement(src_text, dst_text)
    if placed is not None:
        group, conns = placed
        if conns.get("placementMatrix") != str(src_text):
            raise RuntimeError(f"disconnectAttr: There is no connection from '{src_text}' to "
                               f"'{group.name}.placementMatrix' to disconnect.")
        del conns["placementMatrix"]
        _put(group, IN_PROP, conns)
        refresh()
        return f"Disconnect {src_text} from {group.name}.placementMatrix."
    skind, sown, sattr = _canonical(src_text)
    dkind, down, dattr = _canonical(dst_text)
    s_name = f"{sown.name}.{sattr.name if isinstance(sattr, Plug) else sattr}"
    s_set = {s_name}
    if skind == 'SN':
        s_set |= {f"{sown.name}.{n}" for n in _leaf_names(sattr)}
    else:
        s_set |= set(_src_leaves(skind, sown, sattr)[0])
    conns = _dict(down, IN_PROP)
    if dkind == 'SN':
        d_set = {dattr.name, *_leaf_names(dattr)}
    elif dkind == 'MAT':
        d_set = {dattr}
    else:
        from .cmds_connections import _ce
        d_set = set(_ce().leaves(dattr))
    gone = [d for d, s in conns.items() if d in d_set and s in s_set]
    if not gone:
        raise RuntimeError(f"disconnectAttr: There is no connection from '{s_name}' to "
                           f"'{_display(dkind, down, dattr)}' to disconnect.")
    for d in gone:
        del conns[d]
    _put(down, IN_PROP, conns)
    if dkind == 'DAG':
        _drop_drivers(down, gone)
    refresh()
    return f"Disconnect {s_name} from {_display(dkind, down, dattr)}."


def is_connected(src_text, dst_text):
    try:
        skind, sown, sattr = _canonical(src_text)
        dkind, down, dattr = _canonical(dst_text)
    except RuntimeError:
        return False
    conns = _dict(down, IN_PROP)
    s_name = f"{sown.name}.{sattr.name if isinstance(sattr, Plug) else sattr}"
    if dkind == 'SN':
        if conns.get(dattr.name) == s_name:
            return True
        s_leaves = [f"{sown.name}.{n}" for n in _leaf_names(sattr)] if skind == 'SN' else \
            _src_leaves(skind, sown, sattr)[0]
        d_leaves = _leaf_names(dattr)
        return len(s_leaves) == len(d_leaves) and all(conns.get(d) == s for d, s in zip(d_leaves, s_leaves))
    if dkind == 'MAT':
        return conns.get(dattr) == s_name
    from .cmds_connections import _ce
    s_leaves = [f"{sown.name}.{n}" for n in _leaf_names(sattr)] if skind == 'SN' else [s_name]
    d_leaves = _ce().leaves(dattr)
    return len(s_leaves) == len(d_leaves) and all(conns.get(d) == s for d, s in zip(d_leaves, s_leaves))


def _consumers():
    """Every stored connection: [(destination owner, destination plug, source plug text)]."""
    out = []
    for g in all_nodes():
        out += [(g, d, s) for d, s in _dict(g, IN_PROP).items()]
    for m in bpy.data.materials:
        if m.get(IN_PROP):
            out += [(m, d, s) for d, s in _dict(m, IN_PROP).items()]
    for o in bpy.data.objects:
        if o.get(IN_PROP):
            out += [(o, d, s) for d, s in _dict(o, IN_PROP).items()]
    return out


def _attr_order(group):
    names = [r[0] for r, _o in _rows(TYPES[type_of(group)])]

    def order(plug):
        base = plug.split("[")[0].split(".")[0]
        for i, n in enumerate(names):
            if base == n or plug.startswith(n):
                return (i, plug)
        return (len(names), plug)
    return order


def node_connections(name, source=True, destination=True):
    """[(own plug, other plug)] of shading node ``name`` or one of its plugs (Maya's listConnections -c order:
    message first, then the attributes in node order)."""
    node, attr = _nodes.split_plug(name)
    group = group_of(node)
    plug = resolve(type_of(group), attr) if attr else None
    names = None if plug is None else {plug.name, *_leaf_names(plug), plug.key}
    pairs = []
    if destination and plug is None and list_entry(group) is not None:
        cat, index = list_entry(group)
        lst, field = LISTS[cat]
        pairs.append(("message", f"{lst}.{field}[{int(index) + LIST_BASE.get(cat, 0)}]"))
    rows = []
    if source:
        for d, s in _dict(group, IN_PROP).items():
            if names is None or d in names or d.split(".")[0] in names:
                rows.append((d, s))
    if destination:
        for owner, d, s in _consumers():
            n, a = _nodes.split_plug(s)
            if n != group.name or (names is not None and a not in names and a.split(".")[0] not in names):
                continue
            rows.append((a, f"{owner.name}.{d}"))
    rows.sort(key=lambda r: _attr_order(group)(r[0]))
    pairs += rows
    return [(f"{group.name}.{a}", o) for a, o in pairs]


def plug_sources(owner, attr):
    """Sources stored for ``attr`` of a material / object (its leaves too), or []."""
    conns = _dict(owner, IN_PROP)
    return [s for d, s in conns.items() if d == attr or d.startswith(attr)]


# --- building: node groups, materials, drivers ------------------------------------------------------------------------

def _used_outputs(group):
    """Output plugs of ``group`` something is connected from (canonical names, node order)."""
    out = []
    for _owner, _d, s in _consumers():
        n, a = _nodes.split_plug(s)
        if n == group.name:
            plug = resolve(type_of(group), a)
            if plug is not None and plug.output and plug.name not in out:
                out.append(plug.name)
    return sorted(out, key=_attr_order(group))


def _socket_type(plug):
    if not plug.compound:
        return 'NodeSocketFloat'
    if plug.kind == V3 and plug.children[0].endswith("R"):
        return 'NodeSocketColor'
    return 'NodeSocketVector'


def _group_inputs(group):
    """Destination plugs of ``group`` fed by another shading node (they become the group's inputs)."""
    return [d for d, s in _dict(group, IN_PROP).items() if group_of(_nodes.split_plug(s)[0]) is not None]


def _build_group(group):
    """Rebuild the Blender nodes inside ``group`` from its Maya values and connections."""
    tree = group
    for n in list(tree.nodes):
        tree.nodes.remove(n)
    tree.interface.clear()
    maya_type = type_of(group)
    outs = [resolve(maya_type, o) for o in _used_outputs(group)]
    ins = [resolve(maya_type, i) for i in _group_inputs(group)]
    for p in ins:
        if p is not None:
            tree.interface.new_socket(p.name, in_out='INPUT', socket_type=_socket_type(p))
    for p in outs:
        tree.interface.new_socket(p.name, in_out='OUTPUT', socket_type=_socket_type(p))
    if not outs:
        return
    gin = tree.nodes.new("NodeGroupInput")
    gin.location = (-900, 0)
    gout = tree.nodes.new("NodeGroupOutput")
    gout.location = (600, 0)
    A = _Nodes(tree)
    A.group = group
    seps = {}

    def g(leaf):
        plug = resolve(maya_type, leaf)
        if plug.name in [p.name for p in ins if p is not None]:
            return gin.outputs[plug.name]
        if plug.comp is not None and plug.key in [p.name for p in ins if p is not None]:
            if plug.key not in seps:
                sep = A._new("ShaderNodeSeparateXYZ")
                tree.links.new(gin.outputs[plug.key], sep.inputs[0])
                seps[plug.key] = sep
            return seps[plug.key].outputs[plug.comp]
        v = evaluate(group, plug)
        return float(v)

    def gc(name):
        """A whole compound input: a socket or a tuple."""
        plug = resolve(maya_type, name)
        if plug.name in [p.name for p in ins if p is not None]:
            return gin.outputs[plug.name]
        vals = [g(leaf) for leaf in _leaf_names(plug)]
        if all(_num(v) for v in vals):
            return tuple(vals)
        comb = A._new("ShaderNodeCombineXYZ")
        for sock, v in zip(comb.inputs, vals):
            A.feed(sock, v)
        return comb.outputs[0]

    special = _BUILDERS.get(maya_type)
    made = special(tree, A, g, gc, _konst(group), gin) if special else {}
    def leaf(name):
        plug = resolve(maya_type, name)
        if plug.comp is not None and plug.key in made:
            whole = made[plug.key]
            if isinstance(whole, tuple):
                return whole[plug.comp]
            sep = A._new("ShaderNodeSeparateXYZ")
            tree.links.new(whole, sep.inputs[0])
            return sep.outputs[plug.comp]
        return _compute(maya_type, A, g, _konst(group), name)

    for p in outs:
        target = gout.inputs[p.name]
        if p.name in made:
            _feed_any(A, target, made[p.name])
            continue
        if p.compound:
            leaves = _leaf_names(p)
            vals = [leaf(x) for x in leaves]
            if all(_num(v) for v in vals):
                target.default_value = (*vals, 1.0)[:len(target.default_value)]
                continue
            comb = A._new("ShaderNodeCombineXYZ")
            for sock, v in zip(comb.inputs, vals):
                A.feed(sock, v)
            tree.links.new(comb.outputs[0], target)
        else:
            _feed_any(A, target, leaf(p.name))


def _feed_any(A, sock, v):
    if isinstance(v, tuple):
        n = len(sock.default_value) if hasattr(sock.default_value, "__len__") else 1
        sock.default_value = (*v, 1.0)[:n] if n > 1 else sum(v) / len(v)
    else:
        A.feed(sock, v)


def _uv_vector(tree, A, gc):
    """The texture lookup vector: the uvCoord input when connected, else the mesh UVs."""
    uv = gc("uvCoord")
    if not isinstance(uv, tuple):
        return uv
    tc = A._new("ShaderNodeTexCoord")
    return tc.outputs["UV"]


def _gain(A, tree, colour, gc):
    gain, offset = gc("colorGain"), gc("colorOffset")
    if gain == (1.0, 1.0, 1.0) and offset == (0.0, 0.0, 0.0):
        return colour
    vm = A._new("ShaderNodeVectorMath")
    vm.operation = 'MULTIPLY_ADD'
    tree.links.new(colour, vm.inputs[0])
    for i, v in ((1, gain), (2, offset)):
        if isinstance(v, tuple):
            vm.inputs[i].default_value = v
        else:
            tree.links.new(v, vm.inputs[i])
    return vm.outputs[0]


def _build_file(tree, A, g, gc, k, gin):
    import os
    tex = A._new("ShaderNodeTexImage")
    tex.name = "file"
    path = k("fileTextureName")
    if path and os.path.isfile(path):
        tex.image = bpy.data.images.load(path, check_existing=True)
    tree.links.new(_uv_vector(tree, A, gc), tex.inputs["Vector"])
    colour = _gain(A, tree, tex.outputs["Color"], gc)
    alpha = A.add(A.mul(tex.outputs["Alpha"], g("alphaGain")), g("alphaOffset"))
    return {"outColor": colour, "outAlpha": alpha, "outTransparency": (0.0, 0.0, 0.0)}


def _build_checker(tree, A, g, gc, k, gin):
    tex = A._new("ShaderNodeTexChecker")
    tex.inputs["Scale"].default_value = 4.0           # Maya's checker: 4 x 4 squares per UV tile
    tree.links.new(_uv_vector(tree, A, gc), tex.inputs["Vector"])
    for name, sock in (("color1", "Color1"), ("color2", "Color2")):
        v = gc(name)
        if isinstance(v, tuple):
            tex.inputs[sock].default_value = (*v, 1.0)
        else:
            tree.links.new(v, tex.inputs[sock])
    return {"outColor": _gain(A, tree, tex.outputs["Color"], gc), "outAlpha": tex.outputs["Fac"],
            "outTransparency": (0.0, 0.0, 0.0)}


def _build_ramp(tree, A, g, gc, k, gin):
    sep = A._new("ShaderNodeSeparateXYZ")
    tree.links.new(_uv_vector(tree, A, gc), sep.inputs[0])
    t = sep.outputs[0] if k("type") == 1 else sep.outputs[1]     # 0 = V Ramp, 1 = U Ramp
    ramp = A._new("ShaderNodeValToRGB")
    tree.links.new(t, ramp.inputs[0])
    cr = ramp.color_ramp
    cr.interpolation = {0: 'CONSTANT', 1: 'LINEAR', 2: 'EASE', 3: 'EASE', 4: 'B_SPLINE', 5: 'B_SPLINE',
                        6: 'B_SPLINE'}.get(k("interpolation"), 'LINEAR')
    entries = sorted((float(k(f"colorEntryList[{i}].position")), k(f"colorEntryList[{i}].color"))
                     for i in k("colorEntryList[]"))
    els = cr.elements
    while len(els) > max(1, len(entries)):
        els.remove(els[-1])
    for i, (pos, col) in enumerate(entries):
        el = els[i] if i < len(els) else els.new(pos)
        el.position = pos
        el.color = (*col, 1.0)
    return {"outColor": _gain(A, tree, ramp.outputs["Color"], gc), "outAlpha": ramp.outputs["Alpha"],
            "outTransparency": (0.0, 0.0, 0.0)}


def _build_noise(tree, A, g, gc, k, gin):
    tex = A._new("ShaderNodeTexNoise")
    tex.noise_dimensions = '2D'
    tree.links.new(_uv_vector(tree, A, gc), tex.inputs["Vector"])
    A.feed(tex.inputs["Scale"], g("frequency"))
    tex.inputs["Detail"].default_value = float(k("depthMax"))
    A.feed(tex.inputs["Roughness"], g("ratio"))
    A.feed(tex.inputs["Lacunarity"], g("frequencyRatio"))
    fac = A.add(A.mul(A.sub(tex.outputs["Fac"], 0.5), g("amplitude")), 0.5)
    fac = A.max(A.sub(fac, g("threshold")), 0.0)
    comb = A._new("ShaderNodeCombineXYZ")
    for sock in comb.inputs:
        A.feed(sock, fac)
    return {"outColor": _gain(A, tree, comb.outputs[0], gc), "outAlpha": fac, "outTransparency": (0.0, 0.0, 0.0)}


def _build_place2d(tree, A, g, gc, k, gin):
    tc = A._new("ShaderNodeTexCoord")
    mp = A._new("ShaderNodeMapping")
    mp.vector_type = 'POINT'
    tree.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    for sock, names in (("Location", ("offsetU", "offsetV")), ("Scale", ("repeatU", "repeatV"))):
        vals = [g(n) for n in names]
        if all(_num(v) for v in vals):
            mp.inputs[sock].default_value = (*vals, 0.0 if sock == "Location" else 1.0)
        else:
            comb = A._new("ShaderNodeCombineXYZ")
            for s2, v in zip(comb.inputs, vals):
                A.feed(s2, v)
            tree.links.new(comb.outputs[0], mp.inputs[sock])
    rot = g("rotateUV")
    if _num(rot):
        mp.inputs["Rotation"].default_value = (0.0, 0.0, math.radians(rot))
    return {"outUV": mp.outputs[0], "outUvFilterSize": (0.0, 0.0, 0.0)}


def _build_bump(tree, A, g, gc, k, gin):
    bump = A._new("ShaderNodeBump")
    A.feed(bump.inputs["Height"], g("bumpValue"))
    A.feed(bump.inputs["Distance"], A.mul(g("bumpDepth"), 0.1))
    normal = gc("normalCamera")
    if not isinstance(normal, tuple):
        tree.links.new(normal, bump.inputs["Normal"])
    return {"outNormal": bump.outputs["Normal"]}


def _sock(sockets, ident):
    return next(s for s in sockets if s.identifier == ident)


def _feed_colour(A, tree, sock, v):
    if isinstance(v, tuple):
        sock.default_value = (*v, 1.0)[:len(sock.default_value)]
    else:
        tree.links.new(v, sock)


def _mix(A, tree, fac, c1, c2):
    """Colour ``c1`` at ``fac`` 0, ``c2`` at 1 (a Mix node)."""
    m = A._new("ShaderNodeMix")
    m.data_type = 'RGBA'
    A.feed(m.inputs[0], fac)
    _feed_colour(A, tree, _sock(m.inputs, "A_Color"), c1)
    _feed_colour(A, tree, _sock(m.inputs, "B_Color"), c2)
    return _sock(m.outputs, "Result_Color")


def _grey(A, tree, fac):
    comb = A._new("ShaderNodeCombineXYZ")
    for sock in comb.inputs:
        A.feed(sock, fac)
    return comb.outputs[0]


def _coord3(tree, A):
    """A 3D texture's lookup point: its place3dTexture's space (Texture Coordinate > Object of that Empty) when one
    is connected to placementMatrix, else the shaded object's own space."""
    tc = A._new("ShaderNodeTexCoord")
    src = _dict(A.group, IN_PROP).get("placementMatrix")
    ob = bpy.data.objects.get(_nodes.split_plug(src)[0]) if src else None
    if ob is not None:
        tc.object = ob
    return tc.outputs["Object"]


def _texture(tree, A, gc, k, kind, vector):
    tex = A._new(kind)
    if "Vector" in tex.inputs:
        tree.links.new(vector, tex.inputs["Vector"])
    return tex


def _out(A, tree, colour, fac, gc):
    return {"outColor": _gain(A, tree, colour, gc), "outAlpha": fac, "outTransparency": (0.0, 0.0, 0.0)}


def _build_fractal_like(tree, A, g, gc, k, gin, three=False):
    tex = _texture(tree, A, gc, k, "ShaderNodeTexNoise", _coord3(tree, A) if three else _uv_vector(tree, A, gc))
    tex.noise_dimensions = '3D' if three else '2D'
    tex.inputs["Scale"].default_value = 1.0 if three else 4.0
    maya_type = A.group[_nodes.TEXTURE_PROP]
    depth = k("depthMax") if maya_type == "volumeNoise" else 8.0 if three else k("levelMax")
    tex.inputs["Detail"].default_value = max(0.0, min(15.0, float(depth or 0.0)))
    A.feed(tex.inputs["Roughness"], g("ratio"))
    A.feed(tex.inputs["Lacunarity"], g("frequencyRatio"))
    fac = A.add(A.mul(A.sub(tex.outputs["Fac"], 0.5), g("amplitude")), 0.5)
    fac = A.max(A.add(fac, g("threshold")), 0.0)
    return _out(A, tree, _grey(A, tree, fac), fac, gc)


def _build_fractal(tree, A, g, gc, k, gin):
    return _build_fractal_like(tree, A, g, gc, k, gin)


def _build_solid(tree, A, g, gc, k, gin):
    return _build_fractal_like(tree, A, g, gc, k, gin, three=True)


def _build_grid(tree, A, g, gc, k, gin):
    sep = A._new("ShaderNodeSeparateXYZ")
    tree.links.new(_uv_vector(tree, A, gc), sep.inputs[0])
    on = []
    for i, width in ((0, "uWidth"), (1, "vWidth")):
        fr = A._new("ShaderNodeMath")
        fr.operation = 'FRACT'
        tree.links.new(sep.outputs[i], fr.inputs[0])
        on.append(A.lt(fr.outputs[0], g(width)))
    fac = A.max(on[0], on[1])
    return _out(A, tree, _mix(A, tree, fac, gc("fillerColor"), gc("lineColor")), 1.0, gc)


def _build_mountain(tree, A, g, gc, k, gin):
    tex = _texture(tree, A, gc, k, "ShaderNodeTexNoise", _uv_vector(tree, A, gc))
    tex.noise_dimensions = '2D'
    tex.inputs["Scale"].default_value = 4.0
    tex.inputs["Detail"].default_value = 15.0
    A.feed(tex.inputs["Roughness"], g("rockRoughness"))
    snow = A.gt(A.mul(tex.outputs["Fac"], g("amplitude")), g("snowAltitude"))
    return _out(A, tree, _mix(A, tree, snow, gc("rockColor"), gc("snowColor")), 1.0, gc)


def _build_water(tree, A, g, gc, k, gin):
    tex = _texture(tree, A, gc, k, "ShaderNodeTexWave", _uv_vector(tree, A, gc))
    tex.wave_type = 'BANDS'
    A.feed(tex.inputs["Scale"], g("waveFrequency"))
    tex.inputs["Distortion"].default_value = float(k("numberOfWaves"))
    A.feed(tex.inputs["Phase Offset"], A.mul(g("waveTime"), g("waveVelocity")))
    return _out(A, tree, _grey(A, tree, tex.outputs["Fac"]), tex.outputs["Fac"], gc)


def _build_cloud(tree, A, g, gc, k, gin):
    tex = _texture(tree, A, gc, k, "ShaderNodeTexNoise", _coord3(tree, A))
    tex.inputs["Scale"].default_value = 1.0
    tex.inputs["Detail"].default_value = 8.0
    A.feed(tex.inputs["Roughness"], g("ratio"))
    fac = A.add(A.mul(A.sub(tex.outputs["Fac"], 0.5), A.mul(g("amplitude"), A.add(g("contrast"), 0.5))), 0.5)
    fac = A.min(A.max(fac, 0.0), 1.0)
    return _out(A, tree, _mix(A, tree, fac, gc("color1"), gc("color2")), fac, gc)


def _build_cells(tree, A, g, gc, k, gin, c1, c2):
    tex = _texture(tree, A, gc, k, "ShaderNodeTexVoronoi", _coord3(tree, A))
    A.feed(tex.inputs["Scale"], A.div(1.0, g("cellSize")))
    A.feed(tex.inputs["Randomness"], g("randomness"))
    fac = A.gt(tex.outputs["Distance"], A.mul(g("threshold"), 0.5))
    return _out(A, tree, _mix(A, tree, fac, gc(c1), gc(c2)), 1.0, gc)


def _build_granite(tree, A, g, gc, k, gin):
    return _build_cells(tree, A, g, gc, k, gin, "color1", "fillerColor")


def _build_leather(tree, A, g, gc, k, gin):
    return _build_cells(tree, A, g, gc, k, gin, "cellColor", "creaseColor")


def _build_bands(tree, A, g, gc, k, gin, rings, filler, vein, scale):
    tex = _texture(tree, A, gc, k, "ShaderNodeTexWave", _coord3(tree, A))
    tex.wave_type = 'RINGS' if rings else 'BANDS'
    A.feed(tex.inputs["Scale"], scale)
    tex.inputs["Distortion"].default_value = 4.0
    tex.inputs["Detail"].default_value = 4.0
    fac = A.lt(tex.outputs["Fac"], A.mul(g("veinWidth" if not rings else "veinSpread"), 2.0))
    return _out(A, tree, _mix(A, tree, fac, gc(filler), gc(vein)), 1.0, gc)


def _build_marble(tree, A, g, gc, k, gin):
    return _build_bands(tree, A, g, gc, k, gin, False, "fillerColor", "veinColor", g("amplitude"))


def _build_wood(tree, A, g, gc, k, gin):
    return _build_bands(tree, A, g, gc, k, gin, True, "fillerColor", "veinColor", A.div(0.1, g("layerSize")))


def _build_speckle(tree, A, g, gc, k, gin, scale, mix, c1, c2):
    tex = _texture(tree, A, gc, k, "ShaderNodeTexNoise", _coord3(tree, A))
    A.feed(tex.inputs["Scale"], scale)
    tex.inputs["Detail"].default_value = 2.0
    fac = A.gt(tex.outputs["Fac"], mix)
    return _out(A, tree, _mix(A, tree, fac, gc(c1), gc(c2)), 1.0, gc)


def _build_rock(tree, A, g, gc, k, gin):
    return _build_speckle(tree, A, g, gc, k, gin, A.div(1.0, g("grainSize")), g("mixRatio"), "color1", "color2")


def _build_stucco(tree, A, g, gc, k, gin):
    return _build_speckle(tree, A, g, gc, k, gin, A.div(g("shaker"), 4.0), 0.5, "channel1", "channel2")


def _build_brownian(tree, A, g, gc, k, gin):
    tex = _texture(tree, A, gc, k, "ShaderNodeTexNoise", _coord3(tree, A))
    tex.inputs["Detail"].default_value = max(0.0, min(15.0, float(k("octaves"))))
    A.feed(tex.inputs["Lacunarity"], g("lacunarity"))
    A.feed(tex.inputs["Roughness"], A.mul(g("increment"), 5.0))
    return _out(A, tree, _grey(A, tree, tex.outputs["Fac"]), tex.outputs["Fac"], gc)


def _build_env_sky(tree, A, g, gc, k, gin):
    sky = A._new("ShaderNodeTexSky")
    return _out(A, tree, sky.outputs["Color"], 1.0, gc)


def _build_hsv(tree, A, g, gc, k, gin):
    """hsvToRgb / rgbToHsv: Separate / Combine Color in HSV mode (Maya's hue in degrees)."""
    maya_type = A.group[_nodes.TEXTURE_PROP]
    if maya_type == "hsvToRgb":
        v = gc("inHsv")
        sep = A._new("ShaderNodeSeparateXYZ")
        if isinstance(v, tuple):
            sep.inputs[0].default_value = v
        else:
            tree.links.new(v, sep.inputs[0])
        comb = A._new("ShaderNodeCombineColor")
        comb.mode = 'HSV'
        A.feed(comb.inputs[0], A.div(sep.outputs[0], 360.0))
        tree.links.new(sep.outputs[1], comb.inputs[1])
        tree.links.new(sep.outputs[2], comb.inputs[2])
        return {"outRgb": comb.outputs[0]}
    sep = A._new("ShaderNodeSeparateColor")
    sep.mode = 'HSV'
    _feed_colour(A, tree, sep.inputs[0], gc("inRgb"))
    comb = A._new("ShaderNodeCombineXYZ")
    A.feed(comb.inputs[0], A.mul(sep.outputs[0], 360.0))
    tree.links.new(sep.outputs[1], comb.inputs[1])
    tree.links.new(sep.outputs[2], comb.inputs[2])
    return {"outHsv": comb.outputs[0]}


def _build_remap_hsv(tree, A, g, gc, k, gin):
    sep = A._new("ShaderNodeSeparateColor")
    sep.mode = 'HSV'
    _feed_colour(A, tree, sep.inputs[0], gc("color"))
    comb = A._new("ShaderNodeCombineColor")
    comb.mode = 'HSV'
    for i, base in enumerate(("hue", "saturation", "value")):
        t = A.div(A.sub(sep.outputs[i], g("inputMin")), A.sub(g("inputMax"), g("inputMin")))
        y = A.ramp(t, _points(k, base, f"{base}_Position", f"{base}_FloatValue", f"{base}_Interp"))
        A.feed(comb.inputs[i], A.add(g("outputMin"), A.mul(y, A.sub(g("outputMax"), g("outputMin")))))
    return {"outColor": comb.outputs[0]}


def _build_sampler(tree, A, g, gc, k, gin):
    """samplerInfo: the shading point's data (facingRatio = 1 - Layer Weight Facing, as Maya's 1 = facing)."""
    geo = A._new("ShaderNodeNewGeometry")
    lw = A._new("ShaderNodeLayerWeight")
    tc = A._new("ShaderNodeTexCoord")
    return {"facingRatio": A.sub(1.0, lw.outputs["Facing"]), "flippedNormal": geo.outputs["Backfacing"],
            "pointWorld": geo.outputs["Position"], "pointObj": tc.outputs["Object"],
            "normalCamera": geo.outputs["Normal"], "uvCoord": tc.outputs["UV"],
            "rayDirection": geo.outputs["Incoming"], "tangentUCamera": geo.outputs["Tangent"]}


_BUILDERS = {"file": _build_file, "checker": _build_checker, "ramp": _build_ramp, "noise": _build_noise,
             "place2dTexture": _build_place2d, "bump2d": _build_bump, "bump3d": _build_bump,
             "movie": _build_file, "psdFileTex": _build_file, "fractal": _build_fractal, "grid": _build_grid,
             "mountain": _build_mountain, "water": _build_water, "solidFractal": _build_solid,
             "volumeNoise": _build_solid, "brownian": _build_brownian, "cloud": _build_cloud,
             "granite": _build_granite, "leather": _build_leather, "marble": _build_marble, "wood": _build_wood,
             "rock": _build_rock, "stucco": _build_stucco, "envSky": _build_env_sky, "hsvToRgb": _build_hsv,
             "rgbToHsv": _build_hsv, "remapHsv": _build_remap_hsv, "samplerInfo": _build_sampler}


def _material_socket(mat, attr):
    """(socket, conversion) a Maya material attribute is wired to: conversion None / "transparency" (1 - average)
    / "opacity" (average) / a scale factor."""
    from ..operators import material
    from . import cmds_material_ops
    if attr == "normalCamera":
        bsdf = material._principled(mat)
        return (bsdf.inputs.get("Normal") if bsdf is not None else None), None
    link = cmds_material_ops._LINKS.get(material.maya_type(mat), {}).get(attr)
    if link is not None:
        if link[0] == "sock":
            return material.maya_input(mat, link[1]), (None if link[2] == 1.0 else link[2])
        if link[0] == "alpha":
            return material.maya_input(mat, "Alpha"), ("transparency" if link[1] == "transparency" else "opacity")
        if link[0] == "base":
            return material.maya_input(mat, "Base Color"), None
    from .cmds_attributes import _COLOR_ATTRS
    if attr in _COLOR_ATTRS:
        return material.maya_input(mat, _COLOR_ATTRS[attr]), None
    return None, None


def _clear_tree(tree):
    for n in list(tree.nodes):
        if n.get(TAG) or n.get(AUX) or (n.type == 'GROUP' and n.node_tree is not None
                                        and n.node_tree.get(_nodes.TEXTURE_PROP)):
            tree.nodes.remove(n)


def _upstream(names):
    """Shading nodes feeding ``names`` (node names), nearest first, with their depth."""
    depth, todo = {}, [(n, 1) for n in names]
    while todo:
        n, d = todo.pop(0)
        g = group_of(n)
        if g is None or depth.get(n, 0) >= d:
            continue
        depth[n] = d
        for s in _dict(g, IN_PROP).values():
            todo.append((_nodes.split_plug(s)[0], d + 1))
    return depth


def _build_material(mat):
    tree = mat.node_tree
    if tree is None:
        return
    _clear_tree(tree)
    conns = _dict(mat, IN_PROP)
    if not conns:
        return
    from ..operators import material
    bsdf = material._principled(mat)
    x0, y0 = (bsdf.location.x, bsdf.location.y) if bsdf is not None else (0.0, 0.0)
    depth = _upstream([_nodes.split_plug(s)[0] for s in conns.values()])
    inst, rows = {}, {}
    for name, d in sorted(depth.items(), key=lambda kv: (kv[1], kv[0])):
        g = group_of(name)
        n = tree.nodes.new("ShaderNodeGroup")
        n.node_tree = g
        n.name = n.label = name
        n[TAG] = name
        row = rows.get(d, 0)
        rows[d] = row + 1
        n.location = (x0 - 260 - 240 * d, y0 - 220 * row)
        inst[name] = n
    for name, n in inst.items():
        g = group_of(name)
        for d, s in _dict(g, IN_PROP).items():
            sn, sa = _nodes.split_plug(s)
            if sn in inst and sa in inst[sn].outputs and d in n.inputs:
                tree.links.new(inst[sn].outputs[sa], n.inputs[d])
    for attr, s in conns.items():
        sn, sa = _nodes.split_plug(s)
        if sn not in inst or sa not in inst[sn].outputs:
            continue
        sock, conv = _material_socket(mat, attr)
        if sock is None:
            continue
        out = inst[sn].outputs[sa]
        if conv == "transparency" or conv == "opacity":
            bw = tree.nodes.new("ShaderNodeRGBToBW")
            bw[AUX] = 1
            bw.location = (x0 - 200, y0 - 400)
            tree.links.new(out, bw.inputs[0])
            out = bw.outputs[0]
            if conv == "transparency":
                inv = tree.nodes.new("ShaderNodeMath")
                inv[AUX] = 1
                inv.operation = 'SUBTRACT'
                inv.inputs[0].default_value = 1.0
                inv.location = (x0 - 120, y0 - 400)
                tree.links.new(out, inv.inputs[1])
                out = inv.outputs[0]
        elif isinstance(conv, float):
            mul = tree.nodes.new("ShaderNodeMath")
            mul[AUX] = 1
            mul.operation = 'MULTIPLY'
            mul.inputs[1].default_value = conv
            tree.links.new(out, mul.inputs[0])
            out = mul.outputs[0]
        tree.links.new(out, sock)


# drivers: an object attribute fed by the network

def _drop_drivers(ob, leaves):
    from .cmds_connections import _ce
    ce = _ce()
    for leaf in leaves:
        res = ce.resolve(ob, leaf)
        if res is None:
            continue
        path, index, _kind = res
        fc = ce._fcurve(ob, path, index)
        if fc is None:
            continue
        if path.startswith("["):
            keep = ob[path[2:-2]]
            ob.driver_remove(path)
            ob[path[2:-2]] = keep
        elif index >= 0:
            keep = getattr(ob, path)[index]
            ob.driver_remove(path, index)
            getattr(ob, path)[index] = keep
        else:
            keep = getattr(ob, path)
            ob.driver_remove(path)
            setattr(ob, path, keep)


def _expression(src_text, comp, vars_):
    """Driver expression (Maya units) of source plug ``src_text`` (component ``comp`` of a compound source)."""
    from .cmds_connections import _ce
    ce = _ce()
    node, attr = _nodes.split_plug(src_text)
    group = group_of(node)
    if group is None:                       # an object attribute: a driver variable
        found = _dag_plug(src_text)
        if found is None:
            return 0.0
        ob, long = found
        leaf = ce.leaves(long)[comp or 0]
        res = ce.resolve(ob, leaf)
        if res is None:
            return 0.0
        path, index, kind = res
        key = (ob.name, path, index)
        if key not in vars_:
            vars_[key] = (f"v{len(vars_)}", ob)
        name = vars_[key][0]
        if kind == "VIS":
            return f"(1.0 - {name})"
        k = ce.maya_factor(kind, ce._unit(bpy.context.scene)) * ce.sign(leaf)
        return name if abs(k - 1.0) < 1e-12 else f"({name} * {k!r})"
    maya_type = type_of(group)
    plug = resolve(maya_type, attr)
    if plug.compound:
        plug = resolve(maya_type, _leaf_names(plug)[comp or 0])
    return _expr_plug(group, plug, vars_, 0)


def _expr_plug(group, plug, vars_, depth):
    if depth > 64:
        return 0.0
    if plug.output:
        maya_type = type_of(group)

        def g(leaf):
            return _expr_plug(group, resolve(maya_type, leaf), vars_, depth + 1)
        return _compute(maya_type, _Expr, g, _konst(group), plug.name)
    text, comp = _source(group, plug)
    if text is not None:
        return _expression(text, comp, vars_)
    v = raw_value(group, plug)
    v = v[plug.comp] if plug.comp is not None else v
    return float(v) if _num(v) or isinstance(v, bool) else 0.0


def _build_drivers(ob):
    from .cmds_connections import _ce
    ce = _ce()
    unit = ce._unit(bpy.context.scene)
    for leaf, src in _dict(ob, IN_PROP).items():
        res = ce.resolve(ob, leaf)
        if res is None:
            continue
        path, index, kind = res
        vars_ = {}
        node, attr = _nodes.split_plug(src)
        group = group_of(node)
        if group is None:
            continue
        plug = resolve(type_of(group), attr)
        value = _expression(src, plug.comp if plug is not None and plug.comp is not None else None, vars_) \
            if plug is not None and plug.compound else _expression(src, None, vars_)
        expr = _Expr._s(value)
        if kind == "VIS":
            expr = f"(abs({expr}) < 0.5)"
        else:
            k = ce.maya_factor(kind, unit) * ce.sign(leaf)
            if abs(k - 1.0) > 1e-12:
                expr = f"({expr} / {k!r})"
        old = ce._fcurve(ob, path, index)
        if old is not None:
            ob.driver_remove(path, index) if index >= 0 else ob.driver_remove(path)
        fc = ob.driver_add(path, index) if index >= 0 else ob.driver_add(path)
        drv = fc.driver
        drv.type = 'SCRIPTED'
        for (_n, p, i), (name, src_ob) in vars_.items():
            var = drv.variables.new()
            var.name = name
            var.type = 'SINGLE_PROP'
            var.targets[0].id_type = 'OBJECT'
            var.targets[0].id = src_ob
            var.targets[0].data_path = f"{p}[{i}]" if i >= 0 else p
            src_ob.update_tag()
        drv.expression = expr
        ob.update_tag()


def refresh():
    """Rebuild every shading node's group, the materials they feed and the object attributes they drive."""
    for g in all_nodes():
        _build_group(g)
    for m in bpy.data.materials:
        if m.get(IN_PROP) is not None:
            _build_material(m)
    for o in bpy.data.objects:
        if o.get(IN_PROP):
            _build_drivers(o)
    bpy.context.view_layer.update()


def delete_node(group):
    """Delete a shading node and its connections."""
    name = group.name
    for owner, d, s in _consumers():
        if _nodes.split_plug(s)[0] == name:
            conns = _dict(owner, IN_PROP)
            conns.pop(d, None)
            _put(owner, IN_PROP, conns)
            if isinstance(owner, bpy.types.Object):
                _drop_drivers(owner, [d])
    for m in bpy.data.materials:
        if m.node_tree is not None:
            for n in [n for n in m.node_tree.nodes if n.get(TAG) == name]:
                m.node_tree.nodes.remove(n)
    bpy.data.node_groups.remove(group)
    refresh()


# --- Hypershade Create -----------------------------------------------------------------------------------------------

_PLACE_LINKS = ("coverage", "translateFrame", "rotateFrame", "mirrorU", "mirrorV", "stagger", "wrapU", "wrapV",
                "repeatUV", "offset", "rotateUV", "noiseUV", "vertexUvOne", "vertexUvTwo", "vertexUvThree",
                "vertexCameraOne")


def new_place3d(name=None):
    """Maya's place3dTexture: a transform node (an Empty drawn as Maya's 2-unit cube, tagged with the node type) whose
    space places the 3D textures connected to it."""
    from ..operators import naming
    taken = _nodes._all_names()
    node_name = _shim.unique_name(str(name)) if name else f"{PLACE3D}{naming.next_number(PLACE3D, taken)}"
    ob = bpy.data.objects.new(node_name, None)
    ob.empty_display_type = 'CUBE'
    ob.empty_display_size = _shim.linear_factor()
    ob["allset_node_type"] = PLACE3D
    coll = bpy.context.collection or bpy.context.scene.collection
    coll.objects.link(ob)
    _shim.new_rotation_mode(ob)
    return ob


def create_render_node(maya_type, name=None):
    """Hypershade Create (Maya's createRenderNode): the node and, for a 2D texture, a place2dTexture wired like
    Maya's (a file / movie / PSD file gets the 16 placement attributes too); a 3D texture gets a place3dTexture
    (worldInverseMatrix[0] -> placementMatrix). Returns the texture group (place3dTexture alone: its object)."""
    if maya_type == PLACE3D:
        return new_place3d(name)
    tex = new_node(maya_type, name, TYPES[maya_type]["cat"])
    dim = TYPES[maya_type].get("dim", 2) if TYPES[maya_type]["cat"] == TEXTURE else None
    if dim == 2:
        place = new_node("place2dTexture", None, UTILITY)
        conns = _dict(tex, IN_PROP)
        if maya_type in _FILE_TYPES:
            for a in _PLACE_LINKS:
                conns[a] = f"{place.name}.{a}"
        conns["uvCoord"] = f"{place.name}.outUV"
        conns["uvFilterSize"] = f"{place.name}.outUvFilterSize"
        _put(tex, IN_PROP, conns)
        refresh()
    elif dim == 3:
        place = new_place3d()
        conns = _dict(tex, IN_PROP)
        conns["placementMatrix"] = f"{place.name}.worldInverseMatrix[0]"
        _put(tex, IN_PROP, conns)
        refresh()
    return tex


# --- commands ----------------------------------------------------------------------------------------------------------

def _wrap_shading_node(old):
    def shadingNode(*args, **kwargs):
        types = [str(t) for t in _flatten(args)]
        if len(types) == 1 and types[0] == PLACE3D:
            f = _shim._Flags("shadingNode", kwargs)
            for flag, short in (("asShader", None), ("asTexture", "at"), ("asUtility", "au"), ("asLight", "al"),
                                ("asRendering", "ar"), ("asPostProcess", "app"), ("isColorManaged", "icm"),
                                ("shared", "s")):
                f.get(flag, short, False)
            name = f.get("name", "n")
            skip = f.get("skipSelect", "ss", False)
            f.done()
            ob = new_place3d(name)
            if not skip:
                _shim._select_only([ob])
                _nodes.select_nodes([ob.name])
            return ob.name
        if len(types) != 1 or types[0] not in TYPES:
            kw = {k: v for k, v in kwargs.items() if k not in ("isColorManaged", "icm")}
            return old(*args, **kw)
        f = _shim._Flags("shadingNode", kwargs)
        f.get("asShader", None, False)
        as_texture = f.get("asTexture", "at", False)
        as_utility = f.get("asUtility", "au", False)
        f.get("asLight", "al", False)
        f.get("asRendering", "ar", False)
        f.get("asPostProcess", "app", False)
        f.get("isColorManaged", "icm", False)
        f.get("shared", "s", False)
        name = f.get("name", "n")
        skip = f.get("skipSelect", "ss", False)
        f.done()
        cat = TEXTURE if as_texture else UTILITY if as_utility else TYPES[types[0]]["cat"]
        group = new_node(types[0], name, cat)
        if not skip:
            _nodes.select_nodes([group.name])
        return group.name
    return shadingNode


def _wrap_get_attr(old):
    def getAttr(attr, **kwargs):
        node, name = _nodes.split_plug(str(attr))
        group = group_of(node) if name else None
        if group is None:
            return old(attr, **kwargs)
        kw = dict(kwargs)
        mi = kw.pop("multiIndices", kw.pop("mi", False))
        typ = kw.pop("type", kw.pop("typ", False))
        kw.pop("asString", None)
        kw.pop("silent", None)
        if kw:
            raise TypeError(f"getAttr: Invalid flag '{next(iter(kw))}'")
        if mi:
            base = TYPES[type_of(group)].get("short", {}).get(name, name)
            if base not in TYPES[type_of(group)].get("multi", {}):
                raise RuntimeError(f"getAttr: {node}.{name} is not a multi attribute")
            return multi_indices(group, base) or None
        if typ:
            plug = resolve(type_of(group), name)
            if plug is None:
                raise ValueError(f"No attribute '{name}' on {node}")
            return {F: "float", B: "bool", I: "long", S: "string"}.get(plug.kind, plug.kind) if not plug.compound \
                else plug.kind
        return maya_value(group, name)
    return getAttr


def _wrap_set_attr(old):
    def setAttr(attr, *values, **kwargs):
        node, name = _nodes.split_plug(str(attr))
        group = group_of(node) if name else None
        if group is None:
            return old(attr, *values, **kwargs)
        kw = {k: v for k, v in kwargs.items() if k not in ("type", "typ")}
        if kw:
            return None                     # -lock / -keyable on a shading node: kept as Maya's (not tracked)
        plug = resolve(type_of(group), name)
        if plug is None:
            raise ValueError(f"No attribute '{name}' on {node}")
        if plug.output:
            raise RuntimeError(f"setAttr: The attribute '{node}.{name}' is an output and can't be set.")
        if _source(group, plug)[0] is not None:
            raise RuntimeError(f"setAttr: The attribute '{node}.{name}' is locked or connected and cannot be "
                               f"modified.")
        set_value(group, plug, values)
        refresh()
        return None
    return setAttr


def _wrap_connect(old):
    def connectAttr(*args, **kwargs):
        plugs = [str(a) for a in _flatten(args)]
        if len(plugs) == 2 and involved(plugs):
            f = _shim._Flags("connectAttr", kwargs)
            force = f.get("force", "f", False)
            f.get("lock", "l", False)
            f.get("nextAvailable", "na", False)
            f.done()
            return connect(plugs[0], plugs[1], force)
        return old(*args, **kwargs)
    return connectAttr


def _wrap_disconnect(old):
    def disconnectAttr(*args, **kwargs):
        plugs = [str(a) for a in _flatten(args)]
        if len(plugs) == 2 and involved(plugs):
            return disconnect(plugs[0], plugs[1])
        return old(*args, **kwargs)
    return disconnectAttr


def _wrap_is_connected(old):
    def isConnected(*args, **kwargs):
        plugs = [str(a) for a in _flatten(args)]
        if len(plugs) == 2 and involved(plugs):
            return is_connected(plugs[0], plugs[1])
        return old(*args, **kwargs)
    return isConnected


def _wrap_list_connections(old):
    def listConnections(*args, **kwargs):
        names = [str(a) for a in _flatten(args)]
        if len(names) != 1:
            return old(*args, **kwargs)
        kw = dict(kwargs)
        src = kw.pop("source", kw.pop("s", True))
        dst = kw.pop("destination", kw.pop("d", True))
        plugs = kw.pop("plugs", kw.pop("p", False))
        pairs = kw.pop("connections", kw.pop("c", False))
        typ = kw.pop("type", kw.pop("t", None))
        kw.pop("skipConversionNodes", kw.pop("scn", None))
        kw.pop("shapes", kw.pop("sh", None))
        node, attr = _nodes.split_plug(names[0])
        group = group_of(node)
        if group is not None and not kw:
            rows = node_connections(names[0], src, dst)
            out = []
            for own, other in rows:
                o_node = other.split(".")[0]
                if typ is not None:
                    try:
                        if typ not in _nodes._chain(_nodes._type_of(o_node)):
                            continue
                    except RuntimeError:
                        continue
                shown = other if plugs else o_node
                out += [own, shown] if pairs else [shown]
            return out or None
        mat = _material(node) if attr else None
        if mat is not None and src and not kw:
            name = _material_attr(mat, attr) or attr
            found = plug_sources(mat, name)
            if found:
                return [s if plugs else _nodes.split_plug(s)[0] for s in found]
            try:
                return old(*args, **kwargs)
            except (ValueError, RuntimeError):
                return None
        out = old(*args, **kwargs)
        if group is None and not kw and _nodes._dag(node) is not None:
            extra = _dag_extra(node, attr, src, dst, plugs, pairs)
            if extra:
                out = (out or []) + extra
        return out
    return listConnections


def _dag_extra(node, attr, src, dst, plugs, pairs):
    """listConnections of an object's attributes to / from shading nodes."""
    ob = _nodes._dag(node)[1]
    from .cmds_connections import _ce
    leaves = set(_ce().leaves(_dag_plug(f"{node}.{attr}")[1])) if attr and _dag_plug(f"{node}.{attr}") else None
    out = []
    if src:
        for d, s in _dict(ob, IN_PROP).items():
            if leaves is None or d in leaves:
                shown = s if plugs else s.split(".")[0]
                out += [f"{ob.name}.{d}", shown] if pairs else [shown]
    if dst:
        for owner, d, s in _consumers():
            n, a = _nodes.split_plug(s)
            if n == ob.name and isinstance(owner, bpy.types.NodeTree) and (leaves is None or a in leaves):
                shown = f"{owner.name}.{d}" if plugs else owner.name
                out += [s, shown] if pairs else [shown]
    return out


def _wrap_ls(old):
    def ls(*args, **kwargs):
        texs = kwargs.get("textures", kwargs.get("tex", False))
        if texs:
            kw = {k: v for k, v in kwargs.items() if k not in ("textures", "tex")}
            names = [str(n) for n in _flatten(args)]
            nodes = [g for g in all_nodes() if type_of(g) in TEXTURE_TYPES
                     and (list_entry(g) is None or list_entry(g)[0] == TEXTURE)]
            nodes.sort(key=lambda g: (list_entry(g) or (TEXTURE, 0))[1])
            out = [g.name for g in nodes]
            if names:
                out = [n for n in out if n in names]
            if kw.get("selection") or kw.get("sl"):
                sel = set(_nodes.extra_selection())
                out = [n for n in out if n in sel]
            return out
        return old(*args, **kwargs)
    return ls


def _wrap_obj_exists(old):
    def objExists(name, **kwargs):
        node, attr = _nodes.split_plug(str(name))
        group = group_of(node)
        if group is not None:
            return not attr or resolve(type_of(group), attr) is not None
        return old(name, **kwargs)
    return objExists


def _wrap_delete(old):
    def delete(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        mine = [g for g in (group_of(n) for n in names) if g is not None]
        if not mine:
            return old(*args, **kwargs)
        gone = {g.name for g in mine}          # (read before the node groups are removed)
        for g in mine:
            delete_node(g)
        rest = [n for n in names if n not in gone and group_of(n) is None]
        return old(*rest, **kwargs) if rest else None
    return delete


def _wrap_list_attr(old):
    def listAttr(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        groups = [group_of(n) for n in names]
        if not names or any(g is None for g in groups):
            return old(*args, **kwargs)
        keyable = kwargs.get("keyable", kwargs.get("k", False))
        out = []
        for g in groups:
            spec = TYPES[type_of(g)]
            for (name, kind, _d, children), output in _rows(spec):
                if keyable and (output or kind in (S, M)):
                    continue
                if keyable and children:
                    out += list(children)
                else:
                    out += [name] + (list(children) if children else [])
        return out or None
    return listAttr


def _extend_shim():
    for t, chain in _CHAINS.items():
        _nodes.CHAINS.setdefault(t, list(chain))
    for name, wrap in (("shadingNode", _wrap_shading_node), ("getAttr", _wrap_get_attr),
                       ("setAttr", _wrap_set_attr), ("connectAttr", _wrap_connect),
                       ("disconnectAttr", _wrap_disconnect), ("isConnected", _wrap_is_connected),
                       ("listConnections", _wrap_list_connections), ("ls", _wrap_ls),
                       ("objExists", _wrap_obj_exists), ("delete", _wrap_delete), ("listAttr", _wrap_list_attr)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = []
