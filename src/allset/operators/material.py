# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya materials and material assignment.

Lighting/Shading > Material Attributes / Assign New / Favorite / Existing Material
 and the same items at the end of the RMB object
menu list. Maya assigns to the selection,
or to the object the RMB menu was opened on when nothing is selected.

- Object assignment = the whole shape gets the material (Maya: the shape joins the
  shading group): one slot, every face/spline index 0.
- Face assignment (mesh edit mode, face select mode, selected faces) = only those
  faces: the material's slot is found or added and their ``material_index`` set.
  A mesh without slots first gets an empty slot so the other faces stay without a material.

Maya materials (preference Maya Materials, on by default; issues #470 / #474 / #475):
- A new Maya scene holds lambert1, standardSurface1 and openPBR_shader1 (``DEFAULTS``; Maya 2027 names the OpenPBR
  default ``openPBR_shader1``); new shapes join initialShadingGroup, whose surface shader is openPBR_shader1 (Maya
  2026+), so the first Standard Surface you make is standardSurface2, the first Lambert lambert2 and the first OpenPBR
  Surface openPBRSurface1.
- Every Maya entry that makes a material (shelf, Assign New / Favorite Material, Hypershade Create) makes a Maya node
  type (``TYPES``) named like Maya (<type><n>, one past the highest) with Maya's default values, built from Blender
  shader nodes around one Principled BSDF so EEVEE / Cycles render it and the Attribute Editor shows Maya's rows.
With the preference off, new shapes have no material and ``new_material()`` makes Blender's material.
"""

import contextlib

import bmesh
import bpy
from bpy.props import BoolProperty, StringProperty

from .. import undo_steps
from .. import update_summary
from .. import compat, depsgraph_filter

SUPPORTED = {'MESH', 'CURVE', 'SURFACE', 'FONT', 'META'}

# ID property: the Maya node type a kit material was made as (lambert, blinn, rampShader ...).
TYPE_PROP = "allset_type"
# Materials made by this Maya material system (their Maya Diffuse node is part of the type, not an old-kit leftover
# for Convert Old Kit Materials).
MAYA_PROP = "allset_maya_shading"
# New materials keep their viewport display colour equal to Base Color (the kit's shaded display mode draws it).
SYNC_PROP = "allset_display_sync"
NEW_NAME = "Material"
DEFAULT_GROUP = "initialShadingGroup"
SHADED_TYPES = {'MESH', 'SURFACE'}   # Maya polygon and NURBS surface shapes (curves have no shading group)

# --- Maya node types and their default values -------------------------------------------------------------------
# Values are Maya's node defaults (Autodesk Maya 2027 node reference) put on Principled BSDF inputs.
_GREY = (0.5, 0.5, 0.5, 1.0)
_BLACK = (0.0, 0.0, 0.0, 1.0)
_WHITE = (1.0, 1.0, 1.0, 1.0)
MAYA_DIFFUSE = 0.8
MAYA_ECCENTRICITY, MAYA_ROLL_OFF, MAYA_COSINE_POWER = 0.3, 0.7, 20.0
RAMP_SPECULARITY, RAMP_ECCENTRICITY = 0.3, 0.3     # rampShader specularity / eccentricity


def eccentricity_roughness(e):
    """Principled Roughness for a Maya Blinn eccentricity: Blinn's highlight is the Trowbridge-Reitz distribution
    with c3 = eccentricity (Blinn 1977) = the GGX alpha, and Principled's alpha = roughness^2."""
    return max(0.0, min(1.0, e)) ** 0.5


def cosine_power_roughness(n):
    """Principled Roughness for a Maya Phong cosine power: exponent n <-> microfacet alpha = sqrt(2 / (n + 2)),
    alpha = roughness^2."""
    return (2.0 / (max(2.0, n) + 2.0)) ** 0.25


# standardSurface (and Arnold's aiStandardSurface): base 1 x baseColor 0.8, specular 1 (= Specular IOR Level 0.5),
# specularColor 1, specularRoughness 0.2, specularIOR 1.5, subsurfaceRadius 1 1 1, subsurfaceScale 1 (scene length),
# coatRoughness 0.1, coatIOR 1.5, sheenRoughness 0.3, thinFilmIOR 1.5, emission 0 x emissionColor 1, opacity 1.
_STANDARD_SURFACE = {
    "Base Color": (0.8, 0.8, 0.8, 1.0), "Metallic": 0.0, "Diffuse Roughness": 0.0, "Roughness": 0.2, "IOR": 1.5,
    "Alpha": 1.0, "Specular IOR Level": 0.5, "Specular Tint": _WHITE, "Anisotropic": 0.0,
    "Anisotropic Rotation": 0.0, "Transmission Weight": 0.0, "Subsurface Weight": 0.0,
    "Subsurface Radius": (1.0, 1.0, 1.0), "Subsurface Scale": 1.0, "Subsurface Anisotropy": 0.0,
    "Coat Weight": 0.0, "Coat Roughness": 0.1, "Coat IOR": 1.5, "Coat Tint": _WHITE,
    "Sheen Weight": 0.0, "Sheen Roughness": 0.3, "Sheen Tint": _WHITE,
    "Emission Color": _WHITE, "Emission Strength": 0.0, "Thin Film Thickness": 0.0, "Thin Film IOR": 1.5,
}
# openPBRSurface: specularRoughness 0.3, coatRoughness 0, coatIOR 1.6, fuzzRoughness 0.5 (Sheen), subsurfaceRadius 1 x
# subsurfaceRadiusScale (1, 0.5, 0.25), thinFilmWeight 0 (Blender: thickness 0 = no film), thinFilmIOR 1.4.
_OPENPBR = {**_STANDARD_SURFACE, "Roughness": 0.3, "Coat Roughness": 0.0, "Coat IOR": 1.6,
            "Sheen Roughness": 0.5, "Subsurface Radius": (1.0, 0.5, 0.25), "Thin Film IOR": 1.4}
# lambert family: color 0.5 (Maya Diffuse node B), diffuse 0.8 (its factor), incandescence black, no specular.
_LAMBERT = {"Base Color": _GREY, "Emission Color": _BLACK, "Emission Strength": 1.0, "Roughness": 1.0,
            "Specular IOR Level": 0.0}
_SPECULAR = {**_LAMBERT, "Specular Tint": _GREY}       # specularColor 0.5
# Principled inputs whose Maya value is a scene length (scaled by the scene's Maya unit).
LENGTH_INPUTS = {"Subsurface Scale"}

# Maya type -> (UI label, Principled values). Order = Maya's Hypershade Create > Maya > Surface list (alphabetical).
TYPES = {
    "aiStandardSurface": ("aiStandardSurface", _STANDARD_SURFACE),
    "anisotropic": ("Anisotropic", {**_SPECULAR, "Roughness": 0.7, "Specular IOR Level": 0.5, "Anisotropic": 0.5,
                                    "Anisotropic Rotation": 0.0}),
    "blinn": ("Blinn", {**_SPECULAR, "Roughness": eccentricity_roughness(MAYA_ECCENTRICITY),
                        "Specular IOR Level": MAYA_ROLL_OFF}),
    "lambert": ("Lambert", _LAMBERT),
    "layeredShader": ("Layered Shader", {"Emission Color": _BLACK}),
    "openPBRSurface": ("OpenPBR Surface", _OPENPBR),
    "phong": ("Phong", {**_SPECULAR, "Roughness": cosine_power_roughness(MAYA_COSINE_POWER),
                        "Specular IOR Level": 0.5}),
    # phongE: roughness 0.5, highlightSize 0.5 (Specular IOR Level), whiteness / specularColor 0.5 (Specular Tint)
    "phongE": ("Phong E", {**_SPECULAR, "Roughness": 0.5, "Specular IOR Level": 0.5}),
    # rampShader: Specular Tint = specular colour ramp x specularity, Roughness = sqrt(eccentricity) (``_build``)
    "rampShader": ("Ramp Shader", {**_LAMBERT, "Specular IOR Level": 0.5}),
    "standardSurface": ("Standard Surface", _STANDARD_SURFACE),
    # surfaceShader: outColor black, shown as emission only (no diffuse, no specular)
    "surfaceShader": ("Surface Shader", {"Base Color": _BLACK, "Specular IOR Level": 0.0, "Roughness": 1.0,
                                         "Emission Color": _BLACK, "Emission Strength": 1.0}),
    "useBackground": ("Use Background", {}),
}
# Maya surface shader types the command line's shadingNode accepts (command_line/cmds_sets_shading.py; it still makes
# ``new_material()`` for them). ``TYPES`` are all the Maya types ``new_material(kind)`` makes.
SURFACE_TYPES = ("standardSurface", "aiStandardSurface", "lambert", "blinn", "phong", "phongE", "anisotropic")
# Older calls (shelf buttons, marking menus saved by older kit versions) name the type by these keys.
OLD_KINDS = {'STANDARD_SURFACE': "standardSurface", 'AI_STANDARD_SURFACE': "aiStandardSurface",
             'LAMBERT': "lambert", 'BLINN': "blinn", 'PHONG': "phong", 'PHONG_E': "phongE",
             'ANISOTROPIC': "anisotropic", 'SURFACE': "surfaceShader", 'RAMP': "rampShader",
             'LAYERED': "layeredShader", 'USE_BACKGROUND': "useBackground", 'OPENPBR': "openPBRSurface"}
# The type a material entry without a type makes (the shelf's Standard Surface Material button, Assign New Material
# run without its type list).
DEFAULT_KIND = "standardSurface"
# The Assign Favorite Material submenu (Maya 2026+: its favourite surface shaders).
FAVORITES = ("openPBRSurface", "standardSurface", "lambert", "blinn", "phong")
DIFFUSE_TYPES = {"lambert", "blinn", "phong", "phongE", "anisotropic", "rampShader"}
# Kinds whose look comes from extra nodes around the Principled BSDF (``_build``)
BUILT = {"rampShader", "layeredShader", "useBackground"}
# Maya materials built from other Blender nodes, no Principled BSDF (operators/render_more.py EXTRA_KINDS): Maya type
# -> render_more kind
EXTRA_TYPES = {"lightFog": 'LIGHT_FOG', "volumeFog": 'VOLUME_FOG', "volumeShader": 'VOLUME_SHADER',
               "shadingMap": 'SHADING_MAP', "hairTubeShader": 'HAIR_TUBE', "envFog": 'ENV_FOG',
               "oceanShader": 'OCEAN_SHADER', "particleCloud": 'PARTICLE_CLOUD'}

# Maya's new scene: these materials exist before anything is made (fake user, kept by Delete Unused like Maya's
# default nodes); DEFAULT_SURFACE is initialShadingGroup's surface shader, the one new shapes get (Maya 2026+).
DEFAULT_PROP = "allset_maya_default"        # value: the default material's role (its Maya name)
DEFAULTS = ("lambert1", "standardSurface1", "openPBR_shader1")
DEFAULT_SURFACE = "openPBR_shader1"
DEFAULT_SURFACE_COLOR = (0.4, 0.4, 0.4, 1.0)
DEFAULT_TYPES = {"lambert1": "lambert", "standardSurface1": "standardSurface", "openPBR_shader1": "openPBRSurface"}
# a default's role as files of older kit versions recorded it -> the role now
OLD_ROLES = {"openPBRSurface1": "openPBR_shader1"}


def kind_type(kind):
    """The Maya type of an entry's ``kind`` (a Maya type, an older kit key, or empty = DEFAULT_KIND); None when
    unknown."""
    if not kind:
        return DEFAULT_KIND
    kind = OLD_KINDS.get(kind, kind)
    return kind if kind in TYPES else None


def maya_materials(context=None):
    """The Maya Materials preference (on when the preferences can't be read, e.g. during register)."""
    from .. import preferences
    try:
        return bool(preferences.get(context or bpy.context).maya_materials)
    except (KeyError, AttributeError):
        return True


# --- data ------------------------------------------------------------------------------------

def _make(name, maya_type):
    """A material named ``name`` (Blender adds a suffix when taken) of Maya type ``maya_type`` with Maya's values."""
    from . import units
    _label, values = TYPES[maya_type]
    mat = bpy.data.materials.new(name)
    mat[TYPE_PROP] = maya_type
    mat[MAYA_PROP] = 1
    mat[SYNC_PROP] = True
    compat.ensure_material_nodes(mat)
    node = _principled(mat)
    try:
        k = units.maya_unit()
    except AttributeError:          # no scene (restricted context)
        k = 1.0
    for socket, value in values.items():
        inp = node.inputs.get(socket)
        if inp is not None:
            inp.default_value = value * k if socket in LENGTH_INPUTS else value
    if maya_type in BUILT:
        _build(mat, node, maya_type)
    if maya_type in DIFFUSE_TYPES:
        ensure_diffuse(mat)
    sync_display(mat)
    return mat


def new_material(kind=None):
    """A new material. ``kind`` None: Blender's new material (a Principled BSDF with Blender's values, named Material,
    Material.001 ...). Otherwise a Maya type (``kind_type``): named like Maya (lambert2, blinn1, standardSurface2:
    with Maya Materials on the scene's default materials exist first) with Maya's default values."""
    if kind is None:
        mat = bpy.data.materials.new(NEW_NAME)
        mat[SYNC_PROP] = True
        compat.ensure_material_nodes(mat)
        sync_display(mat)
        return mat
    from . import naming
    maya_type = kind_type(kind)
    if maya_type is None:
        raise ValueError(f"Unknown Maya material type: {kind}")
    if maya_materials():
        ensure_defaults()
    n = naming.next_number(maya_type, {m.name for m in bpy.data.materials})
    return _make(f"{maya_type}{n}", maya_type)


def maya_type(mat):
    """The Maya node type the command line reports for a material: the type it was made as, else
    standardSurface for a Principled BSDF material (its attributes take Standard Surface names), else "material"."""
    if mat is None:
        return "material"
    recorded = mat.get(TYPE_PROP)
    if isinstance(recorded, str) and recorded and (_principled(mat) is not None or recorded in EXTRA_TYPES):
        return recorded
    return "standardSurface" if _principled(mat) is not None else "material"


# --- default materials (#474) -------------------------------------------------------------------------------------

def default_material(name=DEFAULT_SURFACE, create=True):
    """The scene's default material ``name`` (lambert1 / standardSurface1 / openPBR_shader1, found by its role so a
    rename keeps it); made on first use."""
    mat = next((m for m in bpy.data.materials if _role(m) == name and m.library is None), None)
    if mat is not None or not create:
        return mat
    maya_type = DEFAULT_TYPES.get(name) or name.rstrip("0123456789")
    mat = _make(name, maya_type)       # another material owns the name: Blender's suffix, names untouched
    mat[DEFAULT_PROP] = name
    if name in (DEFAULT_SURFACE, "standardSurface1"):
        # Maya 2027's openPBR_shader1 and standardSurface1 are darker than new ones: baseColor 0.4 (parity 1165, 1969)
        bsdf = _principled(mat)
        if bsdf is not None:
            bsdf.inputs["Base Color"].default_value = DEFAULT_SURFACE_COLOR
            mat["allset_maya_attrs"] = {"baseColor": list(DEFAULT_SURFACE_COLOR[:3])}
            sync_display(mat)
    mat.use_fake_user = True
    return mat


def ensure_defaults():
    """Maya's new-scene materials (``DEFAULTS``), made once each."""
    return [default_material(name) for name in DEFAULTS]


def _role(mat):
    role = mat.get(DEFAULT_PROP)
    return OLD_ROLES.get(role, role) if isinstance(role, str) else role


def is_default(mat):
    return mat is not None and _role(mat) == DEFAULT_SURFACE


# scene: {shading group name: material name or ""} made by maya.cmds ``sets -renderable`` (command_line/cmds_uv_ops.py)
SCRIPT_GROUPS_PROP = "allset_cmds_shading_groups"


def shading_group_name(mat):
    """Maya's shading group of a material: initialShadingGroup for the default surface shader, the group a script
    made with ``sets -renderable`` and connected it to (Toon > Assign Fill Shader: rampShader1SG), else
    <material>SG."""
    if is_default(mat):
        return DEFAULT_GROUP
    own = f"{mat.name}SG"
    scene = bpy.context.scene
    groups = scene.get(SCRIPT_GROUPS_PROP) if scene is not None else None
    if groups:
        named = [g for g, m in groups.items() if m == mat.name]
        if named and own not in named:
            return named[0]
    return own


def give_default(ob):
    """A new shape without a material joins initialShadingGroup (the default surface shader); True when assigned."""
    if ob is None or ob.type not in SHADED_TYPES or ob.data is None or ob.library is not None:
        return False
    if ob.name.startswith((".", "allset_")) or "Tmp" in ob.name:
        return False             # the kit's temporary helper objects (removed again by the operator that made them)
    if any(m is not None for m in ob.data.materials) or any(s.material is not None for s in ob.material_slots):
        return False
    ensure_defaults()
    ob.data.materials.clear()
    ob.data.materials.append(default_material())
    return True


# --- the "Maya Diffuse" node ------------------------------------------------------------------------------------
# Maya's lambert family renders color x diffuse x light (diffuse 0.8 for lambert / blinn / phong / phongE /
# anisotropic / rampShader); a texture on color is multiplied by diffuse as well. Principled has no diffuse weight,
# so a Mix node (RGBA, MIX, factor = diffuse, A = black, B = the Maya colour) feeds Base Color. The Principled Base
# Color default keeps the Maya colour too (``_sync_base``), and File > Export links the colour straight to Base Color
# while it writes (``diffuse_bypass``). Lighting/Shading > Convert Old Kit Materials (``convert_old``) removes the
# node from materials of older kit versions only (not from the Maya types above, ``MAYA_PROP``).

DIFFUSE_NODE = "Maya Diffuse"
DIFFUSE_SOCKET = "Diffuse"       # AE / map-button name of the diffuse factor (operators/shading_maps.py)
# rampShader's highlight nodes (#475): Specularity scales the specular colour ramp into Specular Tint (strength);
# Eccentricity goes through a power node (sqrt) into Roughness (size).
SPECULARITY_NODE, SPECULARITY_SOCKET = "Maya Specularity", "Specularity"
ECCENTRICITY_NODE, ECCENTRICITY_SOCKET = "Maya Eccentricity", "Eccentricity"


def _principled(mat):
    if mat is None or mat.node_tree is None:
        return None
    return next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)


def _ident(sockets, ident):
    return next((s for s in sockets if s.identifier == ident), None)


def diffuse_node(mat):
    """The material's "Maya Diffuse" Mix node, or None."""
    if mat is None or mat.node_tree is None:
        return None
    node = mat.node_tree.nodes.get(DIFFUSE_NODE)
    return node if node is not None and node.type == 'MIX' else None


def color_socket(mat):
    """The socket that is Maya's Color: the diffuse node's B colour when the material has one, else Principled Base
    Color (None without a Principled BSDF)."""
    node = diffuse_node(mat)
    if node is not None:
        return _ident(node.inputs, "B_Color")
    bsdf = _principled(mat)
    return bsdf.inputs.get("Base Color") if bsdf is not None else None


def _named_input(mat, node_name, index):
    node = mat.node_tree.nodes.get(node_name) if mat.node_tree is not None else None
    return node.inputs[index] if node is not None else None


def maya_input(mat, name):
    """A material input by its AE / map-button name: "Base Color" = Maya Color (``color_socket``), DIFFUSE_SOCKET =
    the diffuse factor, Specularity / Eccentricity = a rampShader's highlight nodes, else the Principled input of
    that name."""
    bsdf = _principled(mat)
    if bsdf is None:
        return None
    if name == "Base Color":
        return color_socket(mat)
    if name == DIFFUSE_SOCKET:
        node = diffuse_node(mat)
        return _ident(node.inputs, "Factor_Float") if node is not None else None
    if name == SPECULARITY_SOCKET:
        return _named_input(mat, SPECULARITY_NODE, "Scale")
    if name == ECCENTRICITY_SOCKET:
        return _named_input(mat, ECCENTRICITY_NODE, 0)
    return bsdf.inputs.get(name)


def ensure_diffuse(mat, value=MAYA_DIFFUSE):
    """Give a Principled material the Maya Diffuse node (whatever fed Base Color moves to its B input) and set the
    diffuse to ``value``; the node, or None without a Principled BSDF."""
    bsdf = _principled(mat)
    if bsdf is None:
        return None
    node = diffuse_node(mat)
    if node is None:
        tree = mat.node_tree
        base = bsdf.inputs["Base Color"]
        node = tree.nodes.new('ShaderNodeMix')
        node.name = node.label = DIFFUSE_NODE
        node.data_type, node.blend_type, node.clamp_result = 'RGBA', 'MIX', False
        node.location = (bsdf.location.x - 220, bsdf.location.y - 60)
        _ident(node.inputs, "A_Color").default_value = _BLACK
        b = _ident(node.inputs, "B_Color")
        b.default_value = base.default_value
        for link in list(base.links):
            tree.links.new(link.from_socket, b)
            tree.links.remove(link)
        tree.links.new(_ident(node.outputs, "Result_Color"), base)
    _ident(node.inputs, "Factor_Float").default_value = value
    return node


def _single_entry_ramp(ramp, colour):
    """Maya ramp attributes start with one entry: keep one element at position 0 with ``colour``."""
    els = ramp.color_ramp.elements
    while len(els) > 1:
        els.remove(els[-1])
    els[0].position = 0.0
    els[0].color = colour


def _build(mat, bsdf, maya_type):
    """Node set-ups of Maya shaders that aren't one Principled BSDF:
    rampShader = colour from a ramp over the facing ratio (Layer Weight Facing -> Color Ramp -> Maya Color); its
      highlight (#475): a specular colour ramp x Specularity (Vector Math Scale) -> Specular Tint = strength, and
      Eccentricity -> Math Power 0.5 -> Roughness = size;
    layeredShader = two layers mixed (Mix Shader; Maya's top layer transparency = the mix factor);
    useBackground = the surface shows the background (Holdout)."""
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    out = next(n for n in nodes if n.type == 'OUTPUT_MATERIAL')
    x, y = bsdf.location.x, bsdf.location.y
    if maya_type == "rampShader":
        facing = nodes.new('ShaderNodeLayerWeight')
        ramp = nodes.new('ShaderNodeValToRGB')
        facing.location = (x - 1000, y)
        ramp.location = (x - 520, y)
        ramp.name = ramp.label = "Maya Color"
        _single_entry_ramp(ramp, _GREY)
        links.new(facing.outputs["Facing"], ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])     # moves to the diffuse node (ensure_diffuse)
        spec_ramp = nodes.new('ShaderNodeValToRGB')
        spec_ramp.name = spec_ramp.label = "Maya Specular Color"
        spec_ramp.location = (x - 760, y - 300)
        _single_entry_ramp(spec_ramp, _GREY)
        links.new(facing.outputs["Facing"], spec_ramp.inputs["Fac"])
        scale = nodes.new('ShaderNodeVectorMath')
        scale.operation = 'SCALE'
        scale.name = scale.label = SPECULARITY_NODE
        scale.location = (x - 480, y - 300)
        scale.inputs["Scale"].default_value = RAMP_SPECULARITY
        links.new(spec_ramp.outputs["Color"], scale.inputs[0])
        links.new(scale.outputs["Vector"], bsdf.inputs["Specular Tint"])
        power = nodes.new('ShaderNodeMath')
        power.operation = 'POWER'
        power.name = power.label = ECCENTRICITY_NODE
        power.location = (x - 480, y - 500)
        power.inputs[0].default_value = RAMP_ECCENTRICITY
        power.inputs[1].default_value = 0.5
        links.new(power.outputs["Value"], bsdf.inputs["Roughness"])
    elif maya_type == "layeredShader":
        second = nodes.new('ShaderNodeBsdfPrincipled')
        mix = nodes.new('ShaderNodeMixShader')
        second.location = (x, y - 700)
        mix.location = (out.location.x - 200, out.location.y)
        out.location.x += 100
        mix.inputs["Fac"].default_value = 0.0      # top layer (input 1) fully opaque
        links.new(bsdf.outputs["BSDF"], mix.inputs[1])
        links.new(second.outputs["BSDF"], mix.inputs[2])
        links.new(mix.outputs["Shader"], out.inputs["Surface"])
    elif maya_type == "useBackground":
        hold = nodes.new('ShaderNodeHoldout')
        hold.location = (x, y + 200)
        links.new(hold.outputs["Holdout"], out.inputs["Surface"])


def convert_old(mat):
    """Turn an older kit material's Maya Diffuse node into a plain Principled set-up: whatever feeds the node's
    colour input is linked straight to Base Color, a plain colour becomes colour x diffuse, and the node is removed.
    Returns None (nothing to convert), 'COLOR' or 'TEXTURE' (a linked colour: it now renders without the diffuse
    factor, so it looks brighter). Maya-type materials of this version (``MAYA_PROP``) are not old: left alone."""
    node, bsdf = diffuse_node(mat), _principled(mat)
    if node is None or bsdf is None or mat.library is not None or mat.get(MAYA_PROP):
        return None
    tree, base = mat.node_tree, bsdf.inputs["Base Color"]
    b = _ident(node.inputs, "B_Color")
    fac = _ident(node.inputs, "Factor_Float")
    for link in list(base.links):
        if link.from_node == node:
            tree.links.remove(link)
    if b.is_linked:
        tree.links.new(b.links[0].from_socket, base)
        kind = 'TEXTURE'
    else:
        f = 1.0 if fac.is_linked else max(0.0, min(1.0, float(fac.default_value)))
        r, g, bl, a = b.default_value
        base.default_value = (r * f, g * f, bl * f, a)
        kind = 'COLOR'
    tree.nodes.remove(node)
    sync_display(mat)
    return kind


def _sync_base(mat):
    """Keep the Principled Base Color default equal to the Maya colour (B) of a diffuse node; True when written."""
    node, bsdf = diffuse_node(mat), _principled(mat)
    if node is None or bsdf is None:
        return False
    b, base = _ident(node.inputs, "B_Color"), bsdf.inputs["Base Color"]
    if all(abs(x - y) < 1e-6 for x, y in zip(base.default_value, b.default_value)):
        return False
    base.default_value = b.default_value
    return True


@contextlib.contextmanager
def diffuse_bypass():
    """Exchange-format writers (FBX / OBJ / glTF ...) read Base Color's default or an image node linked straight to
    it: for the duration, link whatever feeds each diffuse node's B directly to Base Color (default = the B colour),
    then put the diffuse node back (kit File > Export, operators/file_io_export.write; Blender's own File > Export menu is
    not wrapped)."""
    saved = []
    for mat in bpy.data.materials:
        node, bsdf = diffuse_node(mat), _principled(mat)
        if node is None or bsdf is None or mat.library is not None:
            continue
        base = bsdf.inputs["Base Color"]
        if not base.is_linked or base.links[0].from_node != node:
            continue
        tree, b = mat.node_tree, _ident(node.inputs, "B_Color")
        old = tuple(base.default_value)
        tree.links.remove(base.links[0])
        if b.is_linked:
            tree.links.new(b.links[0].from_socket, base)
        base.default_value = b.default_value
        saved.append((mat, old))
    try:
        yield len(saved)
    finally:
        for mat, old in saved:
            node, bsdf = diffuse_node(mat), _principled(mat)
            if node is None or bsdf is None:
                continue
            base = bsdf.inputs["Base Color"]
            for link in list(base.links):
                mat.node_tree.links.remove(link)
            mat.node_tree.links.new(_ident(node.outputs, "Result_Color"), base)
            base.default_value = old


# --- viewport colour (issue #14) ---------------------------------------------------------------
# Maya's shaded mode (5) draws the material colour. Blender's Solid shading with colour type MATERIAL (the kit's
# display mode SHADED, operators/display.py) draws ``Material.diffuse_color``, the viewport display colour, which
# a Principled Base Color edit (Attribute Editor Color, Blender's material panel) doesn't change. Kit materials
# keep it equal to their colour (Base Color; older kit materials: surfaceShader = Emission Color, rampShader = the
# ramp's mean colour) and transparency (Alpha); materials made in Blender keep Blender's own display colour.

def _maya_colour(mat):
    """(r, g, b, a) the shaded display mode shows for a kit material, or None (not a kit material / no colour)."""
    if mat is None or not (mat.get(TYPE_PROP) or mat.get(SYNC_PROP)) or mat.node_tree is None:
        return None
    bsdf = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if bsdf is None:
        return None
    sock = bsdf.inputs.get("Emission Color") if mat.get(TYPE_PROP) == "surfaceShader" else color_socket(mat)
    if sock is None:
        return None
    if sock.is_linked:
        src = sock.links[0].from_node
        if src.type != 'VALTORGB' or not len(src.color_ramp.elements):
            return None              # a texture: Maya's 5 shows no texture either, keep the display colour
        els = src.color_ramp.elements
        rgb = [sum(e.color[i] for e in els) / len(els) for i in range(3)]
    else:
        rgb = list(sock.default_value[:3])
    alpha = bsdf.inputs.get("Alpha")
    a = 1.0 if alpha is None or alpha.is_linked else float(alpha.default_value)
    return (*rgb, a)


def sync_display(mat):
    """Set a kit material's viewport display colour to its colour; True when it changed."""
    col = _maya_colour(mat)
    if col is None or all(abs(x - y) < 1e-6 for x, y in zip(mat.diffuse_color, col)):
        return False
    mat.diffuse_color = col
    return True

# New shapes (any path: kit create, Blender's Add menu, separate, import) are found by comparing the scene's objects
# with the last known set; file load, undo and redo only re-baseline (their objects aren't new). A shape that comes
# with a material (duplicate, import) keeps it.
_known = {}
_busy = [False]


def _baseline(*_args):
    _known.clear()
    for scene in bpy.data.scenes:
        _known[scene.as_pointer()] = {o.session_uid for o in scene.objects}


@bpy.app.handlers.persistent
def _on_load(*_args):
    _baseline()
    if not bpy.data.filepath and maya_materials():   # File > New: Maya's new scene already has its default materials
        ensure_defaults()


@bpy.app.handlers.persistent
def _on_undo(*_args):
    _baseline()


@bpy.app.handlers.persistent
def _on_depsgraph(scene, depsgraph):
    if _busy[0]:
        return
    if depsgraph.id_type_updated('MATERIAL') or depsgraph.id_type_updated('NODETREE'):
        update_summary.wrote()
        _busy[0] = True
        try:
            for mat in bpy.data.materials:
                if mat.library is None and (mat.get(TYPE_PROP) or mat.get(SYNC_PROP)):
                    sync_display(mat)
                if mat.library is None:
                    _sync_base(mat)
        finally:
            _busy[0] = False
    if not depsgraph.id_type_updated('OBJECT'):
        return
    key = scene.as_pointer()
    known = _known.get(key)
    # objects are only added with a Scene / Collection update: a move skips the walk over every object (the count
    # alone can't tell: a helper object removed and a new shape added in one operator keep it)
    if known is not None and not depsgraph_filter.structure_changed(depsgraph):
        return
    now = {o.session_uid for o in scene.objects}
    _known[key] = now
    if known is None or not (now - known) or not maya_materials():
        return
    update_summary.wrote()
    _busy[0] = True
    try:
        for ob in scene.objects:
            if ob.session_uid not in known:
                give_default(ob)
    finally:
        _busy[0] = False


HANDLERS = ((bpy.app.handlers.load_post, _on_load), (bpy.app.handlers.undo_post, _on_undo),
            (bpy.app.handlers.redo_post, _on_undo), (bpy.app.handlers.depsgraph_update_post, _on_depsgraph))


# --- Maya attributes stored as Principled inputs -------------------------------------------------------------------
# The Attribute Editor shows Maya's numbers: Blinn Eccentricity and Phong Cosine Power are read from / written to the
# Principled Roughness through the conversions above (nothing stored, so a Roughness edit elsewhere shows here).

def _roughness_socket(mat):
    bsdf = _principled(mat)
    return bsdf.inputs.get("Roughness") if bsdf is not None else None


def _get_eccentricity(self):
    ramp = maya_input(self, ECCENTRICITY_SOCKET)       # a Ramp Shader keeps its eccentricity on its own node
    if ramp is not None:
        return float(ramp.default_value)
    sock = _roughness_socket(self)
    return MAYA_ECCENTRICITY if sock is None else float(sock.default_value) ** 2


def _set_eccentricity(self, value):
    ramp = maya_input(self, ECCENTRICITY_SOCKET)
    if ramp is not None:
        ramp.default_value = value
        return
    sock = _roughness_socket(self)
    if sock is not None:
        sock.default_value = eccentricity_roughness(value)


def _get_cosine_power(self):
    sock = _roughness_socket(self)
    if sock is None:
        return MAYA_COSINE_POWER
    r4 = max(float(sock.default_value), 1e-3) ** 4
    return max(2.0, 2.0 / r4 - 2.0)


def _set_cosine_power(self, value):
    sock = _roughness_socket(self)
    if sock is not None:
        sock.default_value = cosine_power_roughness(value)


def _get_diffuse(self):
    sock = maya_input(self, DIFFUSE_SOCKET)
    return 1.0 if sock is None else float(sock.default_value)


def _set_diffuse(self, value):
    sock = maya_input(self, DIFFUSE_SOCKET)       # only lambert-family materials have a diffuse factor
    if sock is not None:
        sock.default_value = max(0.0, min(1.0, value))


def _node_value(name, fallback):
    def get(self):
        sock = maya_input(self, name)
        return fallback if sock is None else float(sock.default_value)

    def set_(self, value):
        sock = maya_input(self, name)
        if sock is not None:
            sock.default_value = value
    return get, set_


MATERIAL_PROPS = ("allset_eccentricity", "allset_cosine_power", "allset_diffuse", "allset_specularity",
                  "allset_ramp_eccentricity")


def register_props():
    from bpy.props import FloatProperty
    bpy.types.Material.allset_eccentricity = FloatProperty(
        name="Eccentricity", min=0.0, max=1.0, precision=3, get=_get_eccentricity, set=_set_eccentricity,
        description="Maya Blinn eccentricity (size of the highlight); Principled Roughness = sqrt(eccentricity)")
    bpy.types.Material.allset_cosine_power = FloatProperty(
        name="Cosine Power", min=2.0, soft_max=100.0, precision=3, get=_get_cosine_power, set=_set_cosine_power,
        description="Maya Phong cosine power (higher = smaller highlight); Principled Roughness = "
                    "(2 / (power + 2)) ^ 0.25")
    bpy.types.Material.allset_diffuse = FloatProperty(
        name="Diffuse", min=0.0, max=1.0, precision=3, get=_get_diffuse, set=_set_diffuse,
        description="Maya diffuse: the share of the colour reflected (Base Color = Color x Diffuse through the "
                    "Maya Diffuse node)")
    get, set_ = _node_value(SPECULARITY_SOCKET, RAMP_SPECULARITY)
    bpy.types.Material.allset_specularity = FloatProperty(
        name="Specularity", min=0.0, soft_max=1.0, precision=3, get=get, set=set_,
        description="Maya Ramp Shader specularity: the strength of the highlight (scales the Specular Color ramp "
                    "into Specular Tint; the highlight's size is Eccentricity)")
    get, set_ = _node_value(ECCENTRICITY_SOCKET, RAMP_ECCENTRICITY)
    bpy.types.Material.allset_ramp_eccentricity = FloatProperty(
        name="Eccentricity", min=0.0, max=1.0, precision=3, get=get, set=set_,
        description="Maya Ramp Shader eccentricity: the size of the highlight (Roughness = sqrt(eccentricity))")


def unregister_props():
    for name in MATERIAL_PROPS:
        if hasattr(bpy.types.Material, name):
            delattr(bpy.types.Material, name)


def register_handlers():
    for lst, fn in HANDLERS:
        if fn not in lst:
            lst.append(fn)
    try:
        _baseline()
    except AttributeError:   # register runs with restricted bpy.data at startup: the first update baselines
        pass


def unregister_handlers():
    for lst, fn in HANDLERS:
        if fn in lst:
            lst.remove(fn)
    _known.clear()


def targets(context, rmb=False):
    """Objects to assign to: the edited objects, the selection, else (from the RMB
    menu) the object the menu was opened on, like Maya."""
    if context.mode.startswith('EDIT'):
        return [o for o in context.objects_in_mode if o.type in SUPPORTED]
    obs = [o for o in context.selected_objects if o.type in SUPPORTED]
    if not obs and rmb:
        ob = bpy.data.objects.get(getattr(context.window_manager, "allset_mm_target", ""))
        if ob is not None and ob.type in SUPPORTED:
            obs = [ob]
    return obs


def _poll(context):
    # Poll can't see ``rmb``: the object under the last RMB menu counts too (Maya doesn't
    # grey these items either; without a target the operator reports and cancels).
    return bool(targets(context, rmb=True))


def _face_mode(context):
    return context.mode == 'EDIT_MESH' and context.tool_settings.mesh_select_mode[2]


def assign_object(ob, mat):
    """The whole object gets ``mat``; returns its slot index (0)."""
    data = ob.data
    if ob.type == 'MESH':
        if ob.mode == 'EDIT':
            bm = bmesh.from_edit_mesh(data)
            for f in bm.faces:
                f.material_index = 0
            bmesh.update_edit_mesh(data)
        else:
            data.polygons.foreach_set("material_index", [0] * len(data.polygons))
    elif ob.type in {'CURVE', 'SURFACE'}:
        for spline in data.splines:
            spline.material_index = 0
    data.materials.clear()
    data.materials.append(mat)
    ob.active_material_index = 0
    ob.active_material = mat  # also right for object-linked slots
    return 0


def assign_faces(ob, mat):
    """Selected faces of an edited mesh get ``mat``; returns the slot index, or None
    when no face is selected."""
    bm = bmesh.from_edit_mesh(ob.data)
    faces = [f for f in bm.faces if f.select]
    if not faces:
        return None
    slots = ob.material_slots
    index = next((i for i, s in enumerate(slots) if s.material == mat), None)
    if index is None:
        if not slots:   # the rest of the mesh stays without a material (an empty slot)
            ob.data.materials.append(None)
        ob.data.materials.append(mat)
        index = len(ob.material_slots) - 1
        bm = bmesh.from_edit_mesh(ob.data)
        faces = [f for f in bm.faces if f.select]
    for f in faces:
        f.material_index = index
    bmesh.update_edit_mesh(ob.data)
    return index


def assign(context, mat, obs):
    """Assign ``mat`` the Maya way; returns {object name: slot index}."""
    done = {}
    faces = _face_mode(context)
    for ob in obs:
        index = assign_faces(ob, mat) if faces and ob.type == 'MESH' and ob.mode == 'EDIT' else None
        done[ob.name] = assign_object(ob, mat) if index is None else index
    return done


def _show_in_ae(context, done):
    """Point the Attribute Editor's tab at the assigned material (Maya shows a new
    material in the AE, AEpopupWhenCreatingShaders)."""
    from ..ui import attribute_editor
    ob = context.active_object
    if ob is None or ob.name not in done:
        ob = bpy.data.objects.get(next(iter(done)))
    attribute_editor.set_tab(context, f"MAT:{done[ob.name]}")


# --- operators -------------------------------------------------------------------------------

_RMB = BoolProperty(name="From RMB Menu", options={'HIDDEN', 'SKIP_SAVE'},
                    description="Use the object under the RMB menu when nothing is selected")


# The Maya type the entry makes (a Maya type name like "lambert", or an older kit key like 'LAMBERT'); empty =
# DEFAULT_KIND. With the Maya Materials preference off every entry makes Blender's new material.
_KIND = StringProperty(name="Type", options={'HIDDEN', 'SKIP_SAVE'})


def entry_material(kind=""):
    """The material a Maya material entry makes: a Maya type (``new_material(kind)``), or Blender's new material when
    the Maya Materials preference is off. None for an unknown type."""
    if not maya_materials():
        return new_material()
    if kind_type(kind) is None:
        return None
    return new_material(kind or DEFAULT_KIND)


def create_and_assign(op, context):
    obs = targets(context, op.rmb)
    if not obs:
        op.report({'WARNING'}, "Select objects or faces to assign a material to")
        return {'CANCELLED'}
    mat = entry_material(op.kind)
    if mat is None:
        op.report({'WARNING'}, f"Unknown material type: {op.kind}")
        return {'CANCELLED'}
    _show_in_ae(context, assign(context, mat, obs))
    return {'FINISHED'}


def draw_type_list(layout, operator, rmb=None, types=None):
    """One button per Maya material type (Maya's Assign New Material / Hypershade Create list)."""
    for maya_type in types or TYPES:
        op = layout.operator(operator, text=TYPES[maya_type][0], icon='MATERIAL')
        op.kind = maya_type
        if rmb is not None:
            op.rmb = rmb


class ALLSET_OT_shelf_material(bpy.types.Operator):
    """Create a material of this Maya type (Standard Surface when none is given) and assign it to the selected
    objects or faces (Maya shelf material buttons, Assign Favorite Material)"""
    bl_idname = "allset.shelf_material"
    bl_label = "Assign New Material"
    bl_options = {'REGISTER', 'UNDO'}

    kind: _KIND
    rmb: _RMB

    @classmethod
    def poll(cls, context):
        return _poll(context)

    def execute(self, context):
        return create_and_assign(self, context)


@undo_steps.no_redo_panel      # no Adjust Last Operation (Maya has none)
class ALLSET_OT_assign_new_material(bpy.types.Operator):
    """Pick a material type, create it and assign it to the selected objects or faces (Maya Assign New Material,
    Shift+T)"""
    bl_idname = "allset.assign_new_material"
    bl_label = "Assign New Material"
    bl_options = {'REGISTER', 'UNDO'}

    kind: _KIND
    rmb: _RMB

    @classmethod
    def poll(cls, context):
        return _poll(context)

    def invoke(self, context, event):
        if self.kind or not maya_materials(context):
            return self.execute(context)
        rmb = self.rmb

        def draw(menu, _context):          # Maya's Assign New Material window: the material types
            draw_type_list(menu.layout, "allset.shelf_material", rmb)

        context.window_manager.popup_menu(draw, title="Assign New Material")
        return {'FINISHED'}

    def execute(self, context):
        return create_and_assign(self, context)


class ALLSET_OT_assign_material(bpy.types.Operator):
    """Assign this material to the selected objects or faces (Maya Assign Existing Material)"""
    bl_idname = "allset.assign_material"
    bl_label = "Assign Existing Material"
    bl_options = {'REGISTER', 'UNDO'}

    material: StringProperty(name="Material", options={'SKIP_SAVE'})
    rmb: _RMB

    @classmethod
    def poll(cls, context):
        return _poll(context)

    def execute(self, context):
        mat = bpy.data.materials.get(self.material)
        obs = targets(context, self.rmb)
        if mat is None or not obs:
            self.report({'WARNING'}, "Select objects or faces and a material")
            return {'CANCELLED'}
        assign(context, mat, obs)
        return {'FINISHED'}


class ALLSET_OT_material_attributes(bpy.types.Operator):
    """Show the object's material in the Attribute Editor (Maya Material Attributes)"""
    bl_idname = "allset.material_attributes"
    bl_label = "Material Attributes"

    rmb: _RMB

    @staticmethod
    def _object(context, rmb):
        if rmb:
            ob = bpy.data.objects.get(getattr(context.window_manager, "allset_mm_target", ""))
            if ob is not None:
                return ob
        return context.active_object

    @classmethod
    def poll(cls, context):
        ob = cls._object(context, True)
        return ob is not None and any(s.material for s in ob.material_slots)

    def execute(self, context):
        from ..ui import attribute_editor
        ob = self._object(context, self.rmb)
        if ob is None:
            return {'CANCELLED'}
        slots = ob.material_slots
        i = ob.active_material_index
        if i >= len(slots) or slots[i].material is None:
            i = next((n for n, s in enumerate(slots) if s.material), None)
        if i is None:
            self.report({'WARNING'}, f"{ob.name} has no material")
            return {'CANCELLED'}
        if context.active_object is not ob and context.view_layer.objects.get(ob.name):
            context.view_layer.objects.active = ob
        attribute_editor.show_dock(context, 'ATTRIBUTE_EDITOR')
        attribute_editor.set_tab(context, f"MAT:{i}")
        for area in context.screen.areas if context.screen else ():
            if area.type == 'VIEW_3D':
                area.tag_redraw()
        return {'FINISHED'}


class ALLSET_OT_convert_old_materials(bpy.types.Operator):
    """Turn the materials made by older kit versions into plain Principled BSDF materials: the Maya Diffuse node in
    front of Base Color is removed (a plain colour keeps its look, a texture now shows at full brightness)"""
    bl_idname = "allset.convert_old_materials"
    bl_label = "Convert Old Kit Materials"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        done = {'COLOR': 0, 'TEXTURE': 0}
        for mat in bpy.data.materials:
            kind = convert_old(mat)
            if kind is not None:
                done[kind] += 1
        total = done['COLOR'] + done['TEXTURE']
        from .. import results
        if not total:
            results.result(self, "No old kit materials to convert")
            return {'CANCELLED'}
        msg = f"Converted {total} material(s) to plain Principled BSDF"
        if done['TEXTURE']:
            msg += (f"; {done['TEXTURE']} with a texture on Color now show it at full brightness "
                    "(brighter than before)")
        if done['TEXTURE']:
            self.report({'WARNING'}, msg)
        else:
            results.result(self, msg)
        return {'FINISHED'}


# --- menus -----------------------------------------------------------------------------------

class ALLSET_MT_assign_favorite_material(bpy.types.Menu):
    """Create a material of a favourite type and assign it (Maya Assign Favorite Material)"""
    bl_idname = "ALLSET_MT_assign_favorite_material"
    bl_label = "Assign Favorite Material"
    rmb = False

    def draw(self, context):
        if not maya_materials(context):
            op = self.layout.operator("allset.shelf_material", text="New Material", icon='MATERIAL')
            op.rmb = self.rmb
            return
        draw_type_list(self.layout, "allset.shelf_material", self.rmb, FAVORITES)


class ALLSET_MT_assign_existing_material(bpy.types.Menu):
    """Assign a material of the scene (Maya Assign Existing Material)"""
    bl_idname = "ALLSET_MT_assign_existing_material"
    bl_label = "Assign Existing Material"
    rmb = False

    def draw(self, context):
        mats = sorted((m for m in bpy.data.materials if not m.is_grease_pencil), key=lambda m: m.name.lower())
        if not mats:
            self.layout.label(text="No materials in the scene")
            return
        for mat in mats:
            op = self.layout.operator("allset.assign_material", text=mat.name, icon='MATERIAL')
            op.material = mat.name
            op.rmb = self.rmb


class ALLSET_MT_assign_existing_material_rmb(ALLSET_MT_assign_existing_material):
    """Assign a material of the scene to the selection or the object under the RMB menu"""
    bl_idname = "ALLSET_MT_assign_existing_material_rmb"
    rmb = True


class ALLSET_OT_create_render_node(bpy.types.Operator):
    """Maya Hypershade Create: a 2D texture with its place2dTexture wired like Maya's, or a utility node
    (command_line/cmds_shading_nodes.py; the node is selected for the command line's getAttr / connectAttr)"""
    bl_idname = "allset.create_render_node"
    bl_label = "Create Render Node"
    bl_options = {'REGISTER', 'UNDO'}

    node_type: StringProperty(name="Node Type", default="checker",
                              description="Maya node type: file, checker, ramp, noise, place2dTexture, bump2d, "
                                          "multiplyDivide, plusMinusAverage, reverse, condition, blendColors, clamp, "
                                          "remapValue or setRange")

    def execute(self, context):
        from ..command_line import cmds_shim  # noqa: F401  (loads the shim and its node modules)
        from ..command_line import cmds_nodes, cmds_shading_nodes
        if self.node_type not in cmds_shading_nodes.TYPES and self.node_type != cmds_shading_nodes.PLACE3D:
            self.report({'WARNING'}, f"Can't create a '{self.node_type}' node.")
            return {'CANCELLED'}
        group = cmds_shading_nodes.create_render_node(self.node_type)
        cmds_nodes.select_nodes([group.name], keep_objects=True)
        from .. import results
        results.result(self, f"Created {group.name}")
        return {'FINISHED'}


classes = (ALLSET_OT_shelf_material, ALLSET_OT_create_render_node, ALLSET_OT_assign_new_material, ALLSET_OT_assign_material,
           ALLSET_OT_material_attributes, ALLSET_OT_convert_old_materials, ALLSET_MT_assign_favorite_material,
           ALLSET_MT_assign_existing_material, ALLSET_MT_assign_existing_material_rmb)
