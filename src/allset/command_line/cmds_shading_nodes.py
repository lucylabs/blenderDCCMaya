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
TEXTURE, UTILITY = "texture", "utility"
LISTS = {TEXTURE: ("defaultTextureList1", "textures"), UTILITY: ("defaultRenderUtilityList1", "utilities")}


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
TEXTURE_TYPES = tuple(t for t, s in TYPES.items() if s["cat"] == TEXTURE)
# nodeType -inherited (Maya's node hierarchy)
_CHAINS = {t: (["shadingDependNode", "texture2d", t] if s["cat"] == TEXTURE else [t]) for t, s in TYPES.items()}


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
    def is_const(v):
        return True


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


class _Expr:
    """Driver expression strings (Blender's simple expressions: no Python needed); numbers stay numbers."""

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
    return _texture_value(maya_type, g, k, leaf)


def _texture_value(maya_type, g, k, leaf):
    """Python value of a texture / place2d / bump output at uv (0, 0) (no image or noise lookup)."""
    if maya_type == "place2dTexture":
        if leaf.startswith("outUvFilterSize"):
            return 0.0
        return g("offsetU") if leaf == "outU" else g("offsetV")
    if maya_type == "bump2d":
        return g("normalCamera" + leaf[-1])
    rgb = [g("defaultColor" + c) for c in "RGB"]
    if maya_type == "checker":
        rgb = [g("color1" + c) for c in "RGB"]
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


def connect(src_text, dst_text, force=False):
    """connectAttr between shading nodes, a shading node and a material, or a shading node and an object."""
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


def disconnect(src_text, dst_text):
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
        pairs.append(("message", f"{lst}.{field}[{int(index)}]"))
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


_BUILDERS = {"file": _build_file, "checker": _build_checker, "ramp": _build_ramp, "noise": _build_noise,
             "place2dTexture": _build_place2d, "bump2d": _build_bump}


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


def create_render_node(maya_type, name=None):
    """Hypershade Create > 2D Textures (Maya's createRenderNode): the texture and, for a 2D texture, a
    place2dTexture wired like Maya's (a file gets the 16 placement attributes too). Returns the texture group."""
    tex = new_node(maya_type, name, TYPES[maya_type]["cat"])
    if TYPES[maya_type]["cat"] == TEXTURE:
        place = new_node("place2dTexture", None, UTILITY)
        conns = _dict(tex, IN_PROP)
        if maya_type == "file":
            for a in _PLACE_LINKS:
                conns[a] = f"{place.name}.{a}"
        conns["uvCoord"] = f"{place.name}.outUV"
        conns["uvFilterSize"] = f"{place.name}.outUvFilterSize"
        _put(tex, IN_PROP, conns)
        refresh()
    return tex


# --- commands ----------------------------------------------------------------------------------------------------------

def _wrap_shading_node(old):
    def shadingNode(*args, **kwargs):
        types = [str(t) for t in _flatten(args)]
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
        for g in mine:
            delete_node(g)
        rest = [n for n in names if group_of(n) is None and n not in {g.name for g in mine}]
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
                if keyable and (output or kind == S):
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
