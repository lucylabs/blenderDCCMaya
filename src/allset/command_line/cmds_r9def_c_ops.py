# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 9 (batch-11 follow-ups, part C: display, LOD, lighting, texturing,
constrain runtime commands; values from Maya 2027.3):

- LevelOfDetailGroup / LevelOfDetailUngroup = Edit > LOD > Create / Ungroup LOD Group (operators/lod.py); the group
  is a ``lodGroup`` node for ``ls -type`` / ``nodeType``.
- PolyDisplayReset = Display > Polygons > Reset Display: the selected meshes' polygon display attributes (borders,
  normals, face centres, triangles, vertices, UVs ...: the ones ``polyOptions`` sets) back to their defaults.
- SelectObjectsIlluminatedByLight / SelectObjectsShadowedByLight = Lighting/Shading > Select Objects Illuminated /
  Shadowed by Light: the objects the selected lights light (cast shadows from) become the selection.
- CreateTextureReferenceObject = Texturing > Create Texture Reference Object: a history-free copy
  ``<name>_reference`` (shape ``<shape>_reference``) at the same place, selected like Maya's (the kit leaves it
  pickable: a Template can't stay selected in Blender); the original's ``referenceObject`` plug lists it
  (``listConnections``).
- FlowPathObject = Constrain > Motion Paths > Flow Path Object (defaults) on the selected objects
  (operators/flow_path_228.py).
- UVPin = Constrain > UV Pin (defaults: Transforms, Current): geometry selected first, then the objects to pin;
  a component selection pins nothing (GUI Maya 2027.3 makes no uvPin node then, parity 1669).
- SplitMeshWithProjectedCurve = Edit Mesh > Split Mesh with Projected Curve: in Maya the runtime command only
  starts the interactive split tool (polySplitCtx2), so a script run changes nothing (parity 1665).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

__all__ = ["LevelOfDetailGroup", "LevelOfDetailUngroup", "PolyDisplayReset", "SelectObjectsIlluminatedByLight",
           "SelectObjectsShadowedByLight", "CreateTextureReferenceObject", "FlowPathObject", "UVPin",
           "SplitMeshWithProjectedCurve", "nodeType", "ls", "listConnections"]

_BASE = {}
LOD_TYPE = "lodGroup"
REFERENCE = "allset_reference_object"     # object ID prop: its texture reference object (Maya referenceObject)


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in ("nodeType", "ls", "listConnections"):
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


# --- Edit > LOD --------------------------------------------------------------------------------------------------------

def _lod_groups():
    from ..operators import lod
    return [ob.name for ob in bpy.context.scene.objects if ob.get(lod.GROUP)]


def _is_lod(name):
    return isinstance(name, str) and name.rsplit("|", 1)[-1] in _lod_groups()


def LevelOfDetailGroup(*args, **kwargs):
    """Edit > LOD (Level of Detail) > Create LOD Group on the selection; the new group is selected."""
    _runtime("LevelOfDetailGroup", args, kwargs)
    _object_mode()
    bpy.ops.allset.lod(action='CREATE')
    _shim._view_layer()
    return None


def LevelOfDetailUngroup(*args, **kwargs):
    """Edit > LOD (Level of Detail) > Ungroup LOD Group of the selected group (or level); its objects are selected."""
    _runtime("LevelOfDetailUngroup", args, kwargs)
    _object_mode()
    bpy.ops.allset.lod(action='UNGROUP')
    _shim._view_layer()
    return None


def nodeType(*args, **kwargs):
    """``nodeType``; also a LOD group (lodGroup)."""
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs and _is_lod(names[0]):
        return LOD_TYPE
    return _BASE["nodeType"](*args, **kwargs)


def ls(*args, **kwargs):
    """``ls``; ``-type lodGroup`` lists the LOD groups (a list of names or a selection-only ``ls`` too)."""
    typ = kwargs.get("type", kwargs.get("typ"))
    if typ == LOD_TYPE and set(kwargs) <= {"type", "typ"}:
        names = [str(n).rsplit("|", 1)[-1] for n in _flatten(args)]
        groups = _lod_groups()
        return [g for g in groups if g in names] if names else groups
    return _BASE["ls"](*args, **kwargs)


# --- Display > Polygons > Reset Display --------------------------------------------------------------------------------

_POLY_DISPLAY = ("displayNormal", "normalType", "normalSize", "displayBorders", "borderWidth", "displayVertices",
                 "vertexSize", "displayEdges", "displayCenter", "displayTriangles", "displayUVs", "uvSize",
                 "displayMapBorders", "displayInvisibleFaces")


def PolyDisplayReset(*args, **kwargs):
    """Display > Polygons > Reset Display: the selected meshes' polygon display attributes back to their defaults."""
    from . import cmds_display_ops as disp
    _runtime("PolyDisplayReset", args, kwargs)
    for ob in disp._mesh_targets(()):
        for attr in _POLY_DISPLAY:
            disp.set_value(ob, True, attr, [disp._MESH[attr][1]])
    return None


# --- Lighting/Shading > Select Objects Illuminated / Shadowed by Light ---------------------------------------------------

def _linked_select(cmd, shadow, args, kwargs):
    from ..operators import light_links as ll
    _runtime(cmd, args, kwargs)
    _object_mode()
    lights = [o for o in _shim._selection() if o.type == 'LIGHT']
    if not lights:
        raise RuntimeError(f"{cmd}: select a light")
    obs = [o for o in ll.geometry(bpy.context) if any(ll.is_linked(L, o, shadow) for L in lights)]
    _shim._select_only(obs)
    return None


def SelectObjectsIlluminatedByLight(*args, **kwargs):
    """Lighting/Shading > Select Objects Illuminated by Light: the objects the selected lights light."""
    return _linked_select("SelectObjectsIlluminatedByLight", False, args, kwargs)


def SelectObjectsShadowedByLight(*args, **kwargs):
    """Lighting/Shading > Select Objects Shadowed by Light: the objects the selected lights cast shadows from."""
    return _linked_select("SelectObjectsShadowedByLight", True, args, kwargs)


# --- Texturing > Create Texture Reference Object -------------------------------------------------------------------------

def CreateTextureReferenceObject(*args, **kwargs):
    """Texturing > Create Texture Reference Object: a history-free copy ``<name>_reference`` of each
    selected mesh (its shape ``<shape>_reference``); the copies are selected."""
    _runtime("CreateTextureReferenceObject", args, kwargs)
    _object_mode()
    meshes = [o for o in _shim._selection() if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("CreateTextureReferenceObject: select a polygon mesh")
    deps = bpy.context.evaluated_depsgraph_get()
    made = []
    for ob in meshes:
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(deps), preserve_all_data_layers=True, depsgraph=deps)
        shape = _shim.shape_of(ob) or ob.data.name
        ref = bpy.data.objects.new(ob.name + "_reference", me)
        for col in ob.users_collection or (bpy.context.scene.collection,):
            col.objects.link(ref)
            break
        ref.parent = ob.parent
        ref.rotation_mode = ob.rotation_mode
        ref.matrix_world = ob.matrix_world.copy()
        ref.name = ob.name + "_reference"
        me.name = shape + "_reference"
        ref.data.materials.clear()
        for slot in ob.material_slots:
            ref.data.materials.append(slot.material)
        ob[REFERENCE] = ref
        made.append(ref)
    _shim._view_layer()
    _shim._select_only(made)
    return None


def listConnections(*args, **kwargs):
    """``listConnections``; ``<shape or transform>.referenceObject`` gives its texture reference object."""
    names = [str(a) for a in _flatten(args)]
    if len(names) == 1 and "." in names[0] and set(kwargs) <= {"source", "s"}:
        node, plug = names[0].split(".", 1)
        if plug in ("referenceObject", "rob"):
            ob = _shim._object(node)
            ref = ob.get(REFERENCE) if ob is not None else None
            if isinstance(ref, bpy.types.Object) and ref.name in bpy.context.scene.objects:
                return [ref.name]
            return None
    return _BASE["listConnections"](*args, **kwargs)


# --- Constrain ---------------------------------------------------------------------------------------------------------

def FlowPathObject(*args, **kwargs):
    """Constrain > Motion Paths > Flow Path Object (Divisions 5 / 2 / 2, Lattice around Object) on the selection."""
    _runtime("FlowPathObject", args, kwargs)
    _object_mode()
    if bpy.ops.allset.flow_path() != {'FINISHED'}:
        raise RuntimeError("FlowPathObject: select an object that has a motion path")
    _shim._view_layer()
    return None


def UVPin(*args, **kwargs):
    """Constrain > UV Pin (Transforms, Current): the geometry selected first, then the objects to pin. With
    components selected Maya pins nothing (the default Pin locations is Transforms) and keeps the selection."""
    from ..operators import pin_create
    _runtime("UVPin", args, kwargs)
    if bpy.context.mode != 'OBJECT':
        print("Warning: " + pin_create.HINT_UV)
        return None
    if bpy.ops.allset.uv_pin() != {'FINISHED'}:
        raise RuntimeError("UVPin: " + pin_create.HINT_UV)
    _shim._view_layer()
    return None


def SplitMeshWithProjectedCurve(*args, **kwargs):
    """Edit Mesh > Split Mesh with Projected Curve: Maya's runtime command starts the interactive split tool
    (polySplitCtx2); nothing is split until the tool is used, so a script run leaves the mesh as it is."""
    _runtime("SplitMeshWithProjectedCurve", args, kwargs)
    return None
