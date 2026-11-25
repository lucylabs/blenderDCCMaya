# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Maya material nodes (operators/material.py ``TYPES``) attribute by attribute.

- ``ATTRS``: every Maya material type's attributes in Maya's ``listAttr -keyable`` order (Maya 2027 node reference
  and the parity goldens), with Maya's defaults. Colours are float3 compounds with R / G / B children (``colorR``);
  ``lightDataArray`` (and an empty layeredShader's ``inputs``) are listed but can't be read, like Maya's.
- Values live where the kit's material keeps them (``_LINKS``): the Principled BSDF inputs and the Maya Diffuse /
  ramp nodes the Attribute Editor shows (Color = the diffuse node's colour, standardSurface specular 1 = Specular IOR
  Level 0.5, Blinn eccentricity = Roughness^2 ...); attributes Blender has no input for are kept on the material
  (``STORE_PROP``) with Maya's default until set.
- rampShader's multi attributes: ``color[i].color_Color`` / ``color_Position`` / ``color_Interp`` and
  ``specularColor[i].specularColor_*`` = element ``i`` of its "Maya Color" / "Maya Specular Color" Color Ramp nodes.
- ``ls -materials`` / ``ls -type <shader>`` know the scene's default materials (lambert1, standardSurface1,
  openPBR_shader1, particleCloud1, Maya's new-scene order); ``listConnections`` between shading groups, materials and
  shapes (initialShadingGroup.surfaceShader = openPBR_shader1, shape -> its shading groups, material -> its group);
  ``listAttr`` of a material.

Loaded by cmds_shim.py after the other modules (wraps their getAttr / setAttr / listAttr / ls / listConnections)."""

import re

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten

STORE_PROP = "allset_maya_attrs"     # material: {Maya attribute: value} of attributes without a Blender input
UNREADABLE = "unreadable"
PARTICLE_CLOUD = "particleCloud1"     # Maya's default volume material (no kit counterpart: listed only)

_F, _C, _I, _B = "float", "float3", "long", "bool"
_LIGHT_DATA = [f"lightDataArray.{n}" for n in (
    "lightDirectionX", "lightDirectionY", "lightDirectionZ", "lightIntensityR", "lightIntensityG", "lightIntensityB",
    "lightAmbient", "lightDiffuse", "lightSpecular")]


def _g(v):
    return (v, v, v)


# (name, kind, default, keyable); kind UNREADABLE = listed, getAttr fails (Maya: a multi with no elements)
_LAMBERT = [
    ("diffuse", _F, 0.8), ("color", _C, _g(0.5)), ("transparency", _C, _g(0.0)), ("ambientColor", _C, _g(0.0)),
    ("incandescence", _C, _g(0.0)), ("translucence", _F, 0.0), ("translucenceFocus", _F, 0.5),
    ("translucenceDepth", _F, 0.5), ("opacityDepth", _F, 0.0), ("glowIntensity", _F, 0.0),
    ("materialAlphaGain", _F, 1.0), ("surfaceThickness", _F, 0.0), ("shadowAttenuation", _F, 0.5),
    ("lightAbsorbance", _F, 0.0), *[(n, UNREADABLE, None) for n in _LIGHT_DATA], ("matteOpacity", _F, 1.0)]
_LAMBERT_HIDDEN = [("refractiveIndex", _F, 1.0), ("refractionLimit", _I, 6), ("refractions", _B, False),
                   ("matteOpacityMode", _I, 2), ("hideSource", _B, False)]
_REFLECT = [("specularColor", _C, _g(0.5)), ("reflectedColor", _C, _g(0.0))]
_REFLECT_HIDDEN = [("reflectivity", _F, 0.5), ("reflectionLimit", _I, 1), ("reflectionSpecularity", _F, 1.0)]

_STANDARD_SURFACE = [
    ("base", _F, 1.0), ("baseColor", _C, _g(0.8)), ("diffuseRoughness", _F, 0.0), ("metalness", _F, 0.0),
    ("specular", _F, 1.0), ("specularColor", _C, _g(1.0)), ("specularRoughness", _F, 0.2),
    ("specularIOR", _F, 1.5), ("specularAnisotropy", _F, 0.0), ("specularRotation", _F, 0.0),
    ("transmission", _F, 0.0), ("transmissionColor", _C, _g(1.0)), ("transmissionDepth", _F, 0.0),
    ("transmissionScatter", _C, _g(0.0)), ("transmissionScatterAnisotropy", _F, 0.0),
    ("transmissionDispersion", _F, 0.0), ("transmissionExtraRoughness", _F, 0.0),
    ("subsurface", _F, 0.0), ("subsurfaceColor", _C, _g(1.0)), ("subsurfaceRadius", _C, _g(1.0)),
    ("subsurfaceScale", _F, 1.0), ("subsurfaceAnisotropy", _F, 0.0),
    ("sheen", _F, 0.0), ("sheenColor", _C, _g(1.0)), ("sheenRoughness", _F, 0.3),
    ("coat", _F, 0.0), ("coatColor", _C, _g(1.0)), ("coatRoughness", _F, 0.1), ("coatAnisotropy", _F, 0.0),
    ("coatRotation", _F, 0.0), ("coatIOR", _F, 1.5), ("coatAffectColor", _F, 0.0), ("coatAffectRoughness", _F, 0.0),
    ("thinFilmThickness", _F, 0.0), ("thinFilmIOR", _F, 1.5),
    ("emission", _F, 0.0), ("emissionColor", _C, _g(1.0)), ("opacity", _C, _g(1.0))]
_STANDARD_SURFACE_HIDDEN = [("thinWalled", _B, False)]
# Arnold's aiStandardSurface: base 0.8 x baseColor 1 (the same rendered colour as standardSurface's 1 x 0.8)
_AI_STANDARD_SURFACE = [("base", _F, 0.8), ("baseColor", _C, _g(1.0)), *_STANDARD_SURFACE[2:]]

_OPENPBR = [
    ("baseWeight", _F, 1.0), ("baseColor", _C, _g(0.8)), ("baseDiffuseRoughness", _F, 0.0), ("baseMetalness", _F, 0.0),
    ("specularWeight", _F, 1.0), ("specularColor", _C, _g(1.0)), ("specularRoughness", _F, 0.3),
    ("specularIOR", _F, 1.5), ("specularRoughnessAnisotropy", _F, 0.0),
    ("transmissionWeight", _F, 0.0), ("transmissionColor", _C, _g(1.0)), ("transmissionDepth", _F, 0.0),
    ("transmissionScatter", _C, _g(0.0)), ("transmissionScatterAnisotropy", _F, 0.0),
    ("transmissionDispersionScale", _F, 0.0), ("transmissionDispersionAbbeNumber", _F, 20.0),
    ("subsurfaceWeight", _F, 0.0), ("subsurfaceColor", _C, _g(0.8)), ("subsurfaceRadius", _F, 1.0),
    ("subsurfaceRadiusScale", _C, (1.0, 0.5, 0.25)), ("subsurfaceScatterAnisotropy", _F, 0.0),
    ("fuzzWeight", _F, 0.0), ("fuzzColor", _C, _g(1.0)), ("fuzzRoughness", _F, 0.5),
    ("coatWeight", _F, 0.0), ("coatColor", _C, _g(1.0)), ("coatRoughness", _F, 0.0),
    ("coatRoughnessAnisotropy", _F, 0.0), ("coatIOR", _F, 1.6), ("coatDarkening", _F, 1.0),
    ("thinFilmWeight", _F, 0.0), ("thinFilmThickness", _F, 0.5), ("thinFilmIOR", _F, 1.4),
    ("emissionLuminance", _F, 0.0), ("emissionColor", _C, _g(1.0)), ("geometryOpacity", _F, 1.0),
    *[(n, UNREADABLE, None) for n in _LIGHT_DATA]]
_OPENPBR_HIDDEN = [("geometryThinWalled", _B, False)]

_RAMP_SHADER = [   # keyable order not checked against Maya (no golden lists it)
    ("diffuse", _F, 0.8), ("forwardScatter", _F, 0.0), ("translucence", _F, 0.0), ("translucenceDepth", _F, 0.5),
    ("translucenceFocus", _F, 0.5), ("specularity", _F, 0.3), ("eccentricity", _F, 0.3),
    ("glowIntensity", _F, 0.0), ("matteOpacity", _F, 1.0)]
_RAMP_SHADER_HIDDEN = [("colorInput", _I, 0), ("matteOpacityMode", _I, 2),
                       ("outColor", _C, _g(0.0))]     # unrendered: kept as set (Toon fill presets, cmds_cov15_ops)

# Maya type -> (keyable attributes, the other attributes the kit knows)
ATTRS = {
    "lambert": (_LAMBERT, _LAMBERT_HIDDEN),
    "blinn": (_LAMBERT + _REFLECT + [("eccentricity", _F, 0.3), ("specularRollOff", _F, 0.7)],
              _LAMBERT_HIDDEN + _REFLECT_HIDDEN),
    "phong": (_LAMBERT + _REFLECT + [("cosinePower", _F, 20.0)], _LAMBERT_HIDDEN + _REFLECT_HIDDEN),
    "phongE": (_LAMBERT + _REFLECT + [("roughness", _F, 0.5), ("whiteness", _C, _g(0.5))],
               _LAMBERT_HIDDEN + _REFLECT_HIDDEN + [("highlightSize", _F, 0.5)]),
    "anisotropic": (_LAMBERT + _REFLECT + [("spreadX", _F, 13.0), ("spreadY", _F, 3.0), ("roughness", _F, 0.7),
                                           ("angle", _F, 0.0), ("fresnelRefractiveIndex", _F, 6.0)],
                    _LAMBERT_HIDDEN + _REFLECT_HIDDEN + [("anisotropicReflectivity", _B, True)]),
    "surfaceShader": ([("materialAlphaGain", _F, 1.0)],
                      [("outColor", _C, _g(0.0)), ("outTransparency", _C, _g(0.0)), ("outGlowColor", _C, _g(0.0)),
                       ("outMatteOpacity", _C, _g(1.0))]),
    "layeredShader": ([(f"inputs.{c}{x}", UNREADABLE, None) for c in ("color", "transparency", "glowColor")
                       for x in "RGB"] + [("renderPassMode", _I, 1), ("matteOpacity", _F, 1.0)],
                      [("compositingFlag", _I, 0), ("matteOpacityMode", _I, 2)]),
    "rampShader": (_RAMP_SHADER, _RAMP_SHADER_HIDDEN),
    "standardSurface": (_STANDARD_SURFACE, _STANDARD_SURFACE_HIDDEN),
    "aiStandardSurface": (_AI_STANDARD_SURFACE, _STANDARD_SURFACE_HIDDEN),
    "openPBRSurface": (_OPENPBR, _OPENPBR_HIDDEN),
    # keyable order of these not checked against Maya (the goldens read a few values only)
    "useBackground": ([("specularColor", _C, _g(0.5)), ("reflectivity", _F, 0.5), ("reflectionLimit", _I, 1),
                       ("shadowMask", _F, 1.0), ("matteOpacity", _F, 1.0)], [("matteOpacityMode", _I, 2)]),
    "lightFog": ([("color", _C, _g(1.0)), ("density", _F, 1.0), ("colorBasedTransparency", _B, True),
                  ("fastDropOff", _B, False), ("matteOpacity", _F, 1.0)], [("matteOpacityMode", _I, 2)]),
    "volumeFog": ([("color", _C, _g(0.9)), ("transparency", _C, _g(0.5)), ("incandescence", _C, _g(0.0)),
                   ("glowIntensity", _F, 0.0), ("density", _F, 1.0), ("dropoffShape", _I, 0),
                   ("edgeDropoff", _F, 0.0), ("axialDropoff", _F, 0.0), ("dropoffMethod", _I, 0),
                   ("matteOpacity", _F, 1.0)], [("matteOpacityMode", _I, 2)]),
    "volumeShader": ([("outColor", _C, _g(0.0)), ("outTransparency", _C, _g(0.0)), ("outGlowColor", _C, _g(0.0)),
                      ("outMatteOpacity", _C, _g(1.0))], []),
    "shadingMap": ([("color", _C, _g(0.5)), ("shadingMapColor", _C, _g(0.0)), ("mapFunctionU", _I, 0),
                    ("mapFunctionV", _I, 1), ("glowIntensity", _F, 0.0), ("matteOpacity", _F, 1.0)],
                   [("matteOpacityMode", _I, 2)]),
    # envFog: colour / density only (Maya's defaults not checked by a golden)
    "envFog": ([("color", _C, _g(0.5)), ("density", _F, 0.1)], []),
    "hairTubeShader": ([("specularColor", _C, _g(0.3)), ("specularPower", _F, 20.0), ("translucence", _F, 0.5),
                        ("glowIntensity", _F, 0.0), ("matteOpacity", _F, 1.0)], [("matteOpacityMode", _I, 2)]),
    # oceanShader / particleCloud: the values the goldens read (1875, 1876); the other attributes are not listed
    "oceanShader": ([("translucence", _F, 0.3), ("translucenceDepth", _F, 10.0), ("glowIntensity", _F, 0.0),
                     ("matteOpacity", _F, 1.0)], [("matteOpacityMode", _I, 2)]),
    "particleCloud": ([("density", _F, 1.0), ("glowIntensity", _F, 0.0), ("matteOpacity", _F, 1.0)],
                      [("matteOpacityMode", _I, 2)]),
}

# --- where the kit keeps a value ------------------------------------------------------------------------------------
# ("sock", maya_input name, Blender per Maya unit) | ("len", name) a scene length | ("prop", Material property)
# | ("alpha", mode) Principled Alpha from a transparency / opacity colour or float (kept on the material too)
# | ("base", weight attr, colour attr) Base Color = weight x colour | ("rot",) Anisotropic Rotation = angle / 360
# | ("film",) Thin Film Thickness (nm) = thinFilmWeight > 0 ? thinFilmThickness (um) x 1000 : 0
# Attributes without a link are kept on the material (STORE_PROP).
_DIFFUSE = "Diffuse"
_LAMBERT_LINKS = {"diffuse": ("sock", _DIFFUSE, 1.0), "color": ("sock", "Base Color", 1.0),
                  "incandescence": ("sock", "Emission Color", 1.0), "transparency": ("alpha", "transparency")}
_REFLECT_LINKS = {**_LAMBERT_LINKS, "specularColor": ("sock", "Specular Tint", 1.0)}
_SS_LINKS = {
    "base": ("base", "base", "baseColor"), "baseColor": ("base", "base", "baseColor"),
    "diffuseRoughness": ("sock", "Diffuse Roughness", 1.0), "metalness": ("sock", "Metallic", 1.0),
    "specular": ("sock", "Specular IOR Level", 0.5), "specularColor": ("sock", "Specular Tint", 1.0),
    "specularRoughness": ("sock", "Roughness", 1.0), "specularIOR": ("sock", "IOR", 1.0),
    "specularAnisotropy": ("sock", "Anisotropic", 1.0), "specularRotation": ("sock", "Anisotropic Rotation", 1.0),
    "transmission": ("sock", "Transmission Weight", 1.0), "subsurface": ("sock", "Subsurface Weight", 1.0),
    "subsurfaceRadius": ("sock", "Subsurface Radius", 1.0), "subsurfaceScale": ("len", "Subsurface Scale"),
    "subsurfaceAnisotropy": ("sock", "Subsurface Anisotropy", 1.0), "sheen": ("sock", "Sheen Weight", 1.0),
    "sheenColor": ("sock", "Sheen Tint", 1.0), "sheenRoughness": ("sock", "Sheen Roughness", 1.0),
    "coat": ("sock", "Coat Weight", 1.0), "coatColor": ("sock", "Coat Tint", 1.0),
    "coatRoughness": ("sock", "Coat Roughness", 1.0), "coatIOR": ("sock", "Coat IOR", 1.0),
    "thinFilmThickness": ("sock", "Thin Film Thickness", 1.0), "thinFilmIOR": ("sock", "Thin Film IOR", 1.0),
    "emission": ("sock", "Emission Strength", 1.0), "emissionColor": ("sock", "Emission Color", 1.0),
    "opacity": ("alpha", "opacity")}
_OPENPBR_LINKS = {
    "baseWeight": ("base", "baseWeight", "baseColor"), "baseColor": ("base", "baseWeight", "baseColor"),
    "baseDiffuseRoughness": ("sock", "Diffuse Roughness", 1.0), "baseMetalness": ("sock", "Metallic", 1.0),
    "specularWeight": ("sock", "Specular IOR Level", 0.5), "specularColor": ("sock", "Specular Tint", 1.0),
    "specularRoughness": ("sock", "Roughness", 1.0), "specularIOR": ("sock", "IOR", 1.0),
    "specularRoughnessAnisotropy": ("sock", "Anisotropic", 1.0),
    "transmissionWeight": ("sock", "Transmission Weight", 1.0),
    "subsurfaceWeight": ("sock", "Subsurface Weight", 1.0), "subsurfaceRadius": ("len", "Subsurface Scale"),
    "subsurfaceRadiusScale": ("sock", "Subsurface Radius", 1.0),
    "subsurfaceScatterAnisotropy": ("sock", "Subsurface Anisotropy", 1.0),
    "fuzzWeight": ("sock", "Sheen Weight", 1.0), "fuzzColor": ("sock", "Sheen Tint", 1.0),
    "fuzzRoughness": ("sock", "Sheen Roughness", 1.0), "coatWeight": ("sock", "Coat Weight", 1.0),
    "coatColor": ("sock", "Coat Tint", 1.0), "coatRoughness": ("sock", "Coat Roughness", 1.0),
    "coatIOR": ("sock", "Coat IOR", 1.0), "thinFilmWeight": ("film",), "thinFilmThickness": ("film",),
    "thinFilmIOR": ("sock", "Thin Film IOR", 1.0),
    # emission luminance in nits; Blender's Emission Strength 1 is taken as 1000 nits
    "emissionLuminance": ("sock", "Emission Strength", 0.001), "emissionColor": ("sock", "Emission Color", 1.0),
    "geometryOpacity": ("alpha", "geometryOpacity")}
_LINKS = {
    "lambert": _LAMBERT_LINKS,
    "blinn": {**_REFLECT_LINKS, "eccentricity": ("prop", "allset_eccentricity"),
              "specularRollOff": ("sock", "Specular IOR Level", 1.0)},
    "phong": {**_REFLECT_LINKS, "cosinePower": ("prop", "allset_cosine_power")},
    "phongE": {**_REFLECT_LINKS, "roughness": ("sock", "Roughness", 1.0)},
    "anisotropic": {**_REFLECT_LINKS, "roughness": ("sock", "Roughness", 1.0), "angle": ("rot",)},
    "rampShader": {"diffuse": ("sock", _DIFFUSE, 1.0), "specularity": ("sock", "Specularity", 1.0),
                   "eccentricity": ("sock", "Eccentricity", 1.0)},
    "standardSurface": _SS_LINKS,
    "aiStandardSurface": _SS_LINKS,
    "openPBRSurface": _OPENPBR_LINKS,
    # materials built from other nodes (operators/render_more.py): ("node", Blender node idname, input, scale)
    "lightFog": {"color": ("node", "ShaderNodeVolumeScatter", "Color", 1.0),
                 "density": ("node", "ShaderNodeVolumeScatter", "Density", 1.0)},
    "volumeFog": {"color": ("node", "ShaderNodeVolumeScatter", "Color", 1.0),
                  "density": ("node", "ShaderNodeVolumeScatter", "Density", 1.0)},
    "volumeShader": {"outColor": ("node", "ShaderNodeVolumePrincipled", "Color", 1.0)},
    "envFog": {"color": ("node", "ShaderNodeVolumePrincipled", "Color", 1.0),
               "density": ("node", "ShaderNodeVolumePrincipled", "Density", 1.0)},
    "shadingMap": {"color": ("node", "ShaderNodeBsdfDiffuse", "Color", 1.0)},
    "particleCloud": {"density": ("node", "ShaderNodeVolumePrincipled", "Density", 1.0)},
}


def _material():
    from ..operators import material
    return material


def _type(mat):
    return _material().maya_type(mat)


def _table(mat):
    """{name: (kind, default, keyable)} of the material's Maya type, or None for a type without a table."""
    spec = ATTRS.get(_type(mat))
    if spec is None:
        return None
    out = {}
    for rows, keyable in ((spec[0], True), (spec[1], False)):
        for name, kind, default in rows:
            out[name] = (kind, default, keyable)
    return out


def _children(name):
    return [name + x for x in "RGB"]


def _resolve(mat, attr):
    """(attribute, component index or None, kind, default) of ``attr`` on ``mat`` (colorR = color, 0), or None."""
    table = _table(mat)
    if table is None:
        return None
    if attr in table:
        kind, default, _k = table[attr]
        return attr, None, kind, default
    if attr[-1:] in ("R", "G", "B") and attr[:-1] in table and table[attr[:-1]][0] == _C:
        kind, default, _k = table[attr[:-1]]
        return attr[:-1], "RGB".index(attr[-1]), kind, default
    return None


# --- stored values -----------------------------------------------------------------------------------------------

def _stored(mat, name, default):
    store = mat.get(STORE_PROP)
    if store is not None and name in store:
        v = store[name]
        return tuple(float(x) for x in v) if hasattr(v, "__len__") else v
    return default


def _store(mat, name, value):
    if mat.get(STORE_PROP) is None:
        mat[STORE_PROP] = {}
    mat[STORE_PROP][name] = list(value) if isinstance(value, (list, tuple)) else value


def _socket(mat, name):
    sock = _material().maya_input(mat, name)
    return sock if sock is not None and hasattr(sock, "default_value") else None


def _node_socket(mat, idname, name):
    """Input ``name`` of the material's first ``idname`` node (the Blender node a built material's attribute lives
    on), or None."""
    tree = mat.node_tree
    node = next((n for n in tree.nodes if n.bl_idname == idname), None) if tree is not None else None
    sock = node.inputs.get(name) if node is not None else None
    return sock if sock is not None and hasattr(sock, "default_value") else None


def apply_defaults(mat):
    """Maya's default values on the Blender nodes of a built material's linked attributes (``_LINKS`` "node")."""
    table = _table(mat) or {}
    for name, link in _LINKS.get(_type(mat), {}).items():
        if link[0] == "node" and name in table:
            sock = _node_socket(mat, link[1], link[2])
            if sock is not None:
                _sock_set(sock, table[name][1], link[3])


def _sock_get(sock, scale):
    v = sock.default_value
    if hasattr(v, "__len__"):
        return tuple(float(c) / scale for c in v[:3])
    return float(v) / scale


def _sock_set(sock, value, scale):
    if hasattr(sock.default_value, "__len__"):
        n = len(sock.default_value)
        vals = [float(c) * scale for c in value]
        sock.default_value = (*vals, 1.0) if n == 4 else vals[:n]
    else:
        sock.default_value = float(value) * scale


def _get(mat, name, kind, default):
    link = _LINKS.get(_type(mat), {}).get(name)
    if link is not None:
        how = link[0]
        if how in ("sock", "len"):
            sock = _socket(mat, link[1])
            if sock is not None:
                return _sock_get(sock, link[2] if how == "sock" else _shim.linear_factor())
        elif how == "prop":
            return float(getattr(mat, link[1]))
        elif how == "base":
            weight = _stored(mat, link[1], _default_of(mat, link[1]))
            if name == link[1]:
                return weight
            sock = _socket(mat, "Base Color")
            if sock is not None and weight > 1e-9:
                return tuple(float(c) / weight for c in sock.default_value[:3])
            return _stored(mat, name, default)
        elif how == "rot":
            sock = _socket(mat, "Anisotropic Rotation")
            if sock is not None:
                return float(sock.default_value) * 360.0
        elif how == "node":
            sock = _node_socket(mat, link[1], link[2])
            if sock is not None:
                return _sock_get(sock, link[3])
    value = _stored(mat, name, default)
    if kind == _I:
        return int(value)
    if kind == _B:
        return bool(value)
    return value


def _default_of(mat, name):
    entry = (_table(mat) or {}).get(name)
    return entry[1] if entry else 0.0


def _set(mat, name, kind, value):
    material = _material()
    link = _LINKS.get(_type(mat), {}).get(name)
    how = link[0] if link else None
    if how in ("sock", "len"):
        sock = _socket(mat, link[1])
        if sock is not None:
            _sock_set(sock, value, link[2] if how == "sock" else _shim.linear_factor())
            material.sync_display(mat)
            return
    if how == "prop":
        setattr(mat, link[1], float(value))
        return
    if how == "node":
        sock = _node_socket(mat, link[1], link[2])
        if sock is not None:
            _sock_set(sock, value, link[3])
            return
    if how == "base":
        weight_attr, colour_attr = link[1], link[2]
        colour = _get(mat, colour_attr, _C, _default_of(mat, colour_attr))
        if name == weight_attr:
            _store(mat, weight_attr, float(value))
            weight = float(value)
        else:
            colour = tuple(float(c) for c in value)
            weight = _stored(mat, weight_attr, _default_of(mat, weight_attr))
        _store(mat, colour_attr, colour)
        sock = _socket(mat, "Base Color")
        if sock is not None:
            sock.default_value = (*[c * weight for c in colour], 1.0)
            material.sync_display(mat)
        return
    if how == "rot":
        sock = _socket(mat, "Anisotropic Rotation")
        if sock is not None:
            sock.default_value = (float(value) / 360.0) % 1.0
        return
    _store(mat, name, value)
    if how == "alpha":
        sock = _socket(mat, "Alpha")
        if sock is not None:
            if link[1] == "transparency":
                alpha = 1.0 - sum(value) / 3.0
            elif link[1] == "opacity":
                alpha = sum(value) / 3.0
            else:
                alpha = float(value)
            sock.default_value = max(0.0, min(1.0, alpha))
    elif how == "film":
        sock = _socket(mat, "Thin Film Thickness")
        if sock is not None:
            weight = _stored(mat, "thinFilmWeight", 0.0)
            thickness = _stored(mat, "thinFilmThickness", 0.5)
            sock.default_value = thickness * 1000.0 if weight > 0.0 else 0.0


# --- rampShader multi attributes -------------------------------------------------------------------------------------

_RAMP_PLUG = re.compile(r"^(color|specularColor)\[(\d+)\]\.(\w+)$")
_RAMP_NODES = {"color": "Maya Color", "specularColor": "Maya Specular Color"}
_INTERP = {'CONSTANT': 0, 'LINEAR': 1, 'EASE': 2, 'CARDINAL': 3, 'B_SPLINE': 3}
_INTERP_SET = {0: 'CONSTANT', 1: 'LINEAR', 2: 'EASE', 3: 'B_SPLINE'}


def _ramp_plug(mat, attr):
    """(Color Ramp node, element index, child: Color / Position / Interp) of a rampShader multi plug, or None."""
    m = _RAMP_PLUG.match(attr)
    if m is None or _type(mat) != "rampShader" or mat.node_tree is None:
        return None
    base, index, child = m.group(1), int(m.group(2)), m.group(3)
    if not child.startswith(base + "_") or child[len(base) + 1:] not in ("Color", "Position", "Interp"):
        return None
    node = mat.node_tree.nodes.get(_RAMP_NODES[base])
    if node is None or node.type != 'VALTORGB':
        return None
    return node, index, child[len(base) + 1:]


def _ramp_get(plug):
    node, index, child = plug
    els = node.color_ramp.elements
    if index >= len(els):
        return None
    el = els[index]
    if child == "Color":
        return [tuple(float(c) for c in el.color[:3])]
    if child == "Position":
        return float(el.position)
    return _INTERP.get(node.color_ramp.interpolation, 1)


def _ramp_set(plug, values):
    node, index, child = plug
    els = node.color_ramp.elements
    while index >= len(els):
        els.new(0.0)       # Maya makes the element on first use (position 0)
    el = els[index]
    if child == "Color" and len(values) == 3:
        el.color = (*[float(v) for v in values], 1.0)
    elif child == "Position" and len(values) == 1:
        el.position = float(values[0])
    elif child == "Interp" and len(values) == 1:
        node.color_ramp.interpolation = _INTERP_SET.get(int(values[0]), 'LINEAR')
    else:
        return False
    return True


# --- value access (cmds_attributes._node_attr_value / _set_node_attr) ------------------------------------------------

MISSING = object()


def value(mat, attr):
    """Maya value of material attribute ``attr`` (a float, int, bool or [(r, g, b)]); UNREADABLE for listed
    attributes Maya can't read either; MISSING when the kit's table doesn't know it (the older lookup goes on)."""
    plug = _ramp_plug(mat, attr)
    if plug is not None:
        v = _ramp_get(plug)
        return UNREADABLE if v is None else v
    found = _resolve(mat, attr)
    if found is None:
        return MISSING
    name, index, kind, default = found
    if kind == UNREADABLE:
        return UNREADABLE
    v = _get(mat, name, kind, default)
    if kind == _C:
        v = tuple(float(c) for c in v)
        return float(v[index]) if index is not None else [v]
    return float(v) if kind == _F else v


def set_value(mat, attr, values):
    """Set material attribute ``attr`` from setAttr's values; False when the table doesn't know it."""
    v = list(_flatten(values))
    plug = _ramp_plug(mat, attr)
    if plug is not None:
        return _ramp_set(plug, v)
    found = _resolve(mat, attr)
    if found is None:
        return False
    name, index, kind, default = found
    if kind == UNREADABLE:
        raise RuntimeError(f"setAttr: {mat.name}.{attr} has no elements to set")
    if kind == _C:
        cur = list(_get(mat, name, kind, default))
        if index is not None:
            if len(v) != 1:
                return False
            cur[index] = float(v[0])
        elif len(v) == 3:
            cur = [float(x) for x in v]
        else:
            return False
        _set(mat, name, kind, tuple(cur))
        return True
    if len(v) != 1:
        return False
    _set(mat, name, kind, int(v[0]) if kind == _I else bool(v[0]) if kind == _B else float(v[0]))
    return True


def attr_names(mat, keyable_only=False):
    """Maya ``listAttr`` names of a material (compounds before their children); None without a table."""
    spec = ATTRS.get(_type(mat))
    if spec is None:
        return None
    out = []
    for rows, keyable in ((spec[0], True), (spec[1], False)):
        if keyable_only and not keyable:
            continue
        for name, kind, _d in rows:
            if kind == _C:
                out += _children(name) if keyable_only else [name, *_children(name)]
            else:
                out.append(name)
    return out


# --- commands ------------------------------------------------------------------------------------------------------

def _found_material(name):
    from .cmds_nodes import _node, _dag
    if _dag(name) is not None:
        return None
    found = _node(name)
    return found.data if found is not None and found.kind == 'MATERIAL' else None


def _wrap_get_attr(old):
    def getAttr(attr, **kwargs):
        from .cmds_nodes import split_plug
        node, name = split_plug(str(attr))
        mat = _found_material(node) if name else None
        if mat is not None and value(mat, name) is UNREADABLE:
            raise RuntimeError(f"getAttr: The value for the attribute could not be retrieved: {node}.{name}")
        return old(attr, **kwargs)
    return getAttr


def _wrap_list_attr(old):
    def listAttr(*args, **kwargs):
        import fnmatch
        names = list(_flatten(args)) or [n for n in (_shim.ls(sl=True) or [])]
        mats = [_found_material(n) for n in names]
        if not names or any(m is None for m in mats):
            return old(*args, **kwargs)
        kw = dict(kwargs)
        keyable = kw.pop("keyable", kw.pop("k", False))
        user = kw.pop("userDefined", kw.pop("ud", False))
        pattern = kw.pop("string", kw.pop("st", None))
        out = []
        for mat in mats:
            if user:
                continue
            listed = attr_names(mat, keyable) or []
            if pattern is not None:
                pats = pattern if isinstance(pattern, (list, tuple)) else [pattern]
                listed = [n for n in listed if any(fnmatch.fnmatchcase(n, p) for p in pats)]
            out += listed
        return out or None
    return listAttr


def ordered_materials():
    """Kit materials in Maya's ls order: the new-scene defaults first (lambert1, standardSurface1, openPBR_shader1),
    the others after (Blender keeps no creation order: by name)."""
    material = _material()
    from .cmds_nodes import _materials
    mats = _materials()
    roles = {material._role(m): m for m in mats if material._role(m)}
    first = [roles[r] for r in material.DEFAULTS if r in roles]
    return first + [m for m in mats if m not in first]


def _wrap_ls(old):
    def ls(*args, **kwargs):
        material = _material()
        mats = kwargs.get("materials", kwargs.get("mat", False))
        typ = kwargs.get("type", kwargs.get("typ"))
        if (mats or typ) and material.maya_materials():
            material.ensure_defaults()        # Maya's new scene holds them before anything is made
        out = old(*args, **kwargs)
        if mats and out and not list(_flatten(args)):
            order = [m.name for m in ordered_materials()]
            known = [n for n in order if n in out]
            out = known + [n for n in out if n not in known]
            if material.maya_materials() and PARTICLE_CLOUD not in out:
                out.insert(len([n for n in known if bpy.data.materials[n].get(material.DEFAULT_PROP)]),
                           PARTICLE_CLOUD)
        return out
    return ls


def _shading_groups_of(ob):
    material = _material()
    out = []
    for slot in getattr(ob, "material_slots", ()):
        if slot.material is not None:
            sg = material.shading_group_name(slot.material)
            if sg not in out:
                out.append(sg)
    if not out and ob.type in material.SHADED_TYPES:
        out.append(material.DEFAULT_GROUP)
    return out


def _sg_material(sg):
    """The material of a shading group name (initialShadingGroup = the default surface shader), or None."""
    material = _material()
    if sg == material.DEFAULT_GROUP:
        return material.default_material() if material.maya_materials() else None
    from .cmds_nodes import _shading_groups
    return _shading_groups().get(sg)


def _material_groups(mat):
    material = _material()
    from .cmds_nodes import _shading_groups
    out = [n for n, m in _shading_groups().items() if m is mat]
    if material.is_default(mat) and material.DEFAULT_GROUP not in out:
        out.insert(0, material.DEFAULT_GROUP)
    return out


def shading_connections(name, typ, plugs, source, destination):
    """listConnections between shading groups, materials and shapes, or MISSING when ``name`` is none of them."""
    material = _material()
    from .cmds_nodes import _node, _dag
    text = str(name)
    node, _dot, attr = text.partition(".")
    dag = _dag(node)
    if dag is not None:
        kind, ob = dag
        if kind != 'S' or attr or typ not in ("shadingEngine", None) or ob.type not in material.SUPPORTED:
            return MISSING
        if typ is None:
            return MISSING        # other connections of a shape stay the older lookup's
        if not destination:
            return None
        sgs = _shading_groups_of(ob)
        return [f"{g}.dagSetMembers" for g in sgs] if plugs else sgs
    found = _node(node)
    if found is None:
        return MISSING
    if found.kind in ('SG', 'DEFAULT_SET') and found.type == "shadingEngine":
        if attr in ("", "surfaceShader", "ss"):
            mat = _sg_material(found.name) if source else None
            mats = [] if mat is None or typ not in (None, _type(mat), "shadingDependNode") else [mat.name]
            if attr:
                out = [f"{m}.outColor" for m in mats] if plugs else mats
                return out or None
            shapes = []
            if destination is not False and typ in (None, "mesh", "nurbsSurface", "shape"):
                from .cmds_sets_shading import _set_members
                shapes = [s for s in _set_members(found)]
            return (mats + shapes) or None
        return MISSING
    if found.kind == 'MATERIAL' and not attr:
        if typ not in (None, "shadingEngine") or not destination:
            return None if typ == "shadingEngine" else MISSING
        sgs = _material_groups(found.data)
        return ([f"{g}.surfaceShader" for g in sgs] if plugs else sgs) or None
    return MISSING


def _wrap_list_connections(old):
    def listConnections(*args, **kwargs):
        names = [str(a) for a in _flatten(args)]
        if len(names) == 1:
            kw = dict(kwargs)
            typ = kw.get("type", kw.get("t"))
            plugs = kw.get("plugs", kw.get("p", False))
            src = kw.get("source", kw.get("s", True))
            dst = kw.get("destination", kw.get("d", True))
            out = shading_connections(names[0], typ, plugs, src, dst)
            if out is not MISSING:
                return out
        return old(*args, **kwargs)
    return listConnections


def _extend_shim():
    for name, wrap in (("getAttr", _wrap_get_attr), ("listAttr", _wrap_list_attr), ("ls", _wrap_ls),
                       ("listConnections", _wrap_list_connections)):
        old = getattr(_shim, name)
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = []
