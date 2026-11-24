# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 6 (select / display / modify / key runtime commands):

- SelectSimilar = Select > Similar: on components the kit's component Select Similar (mesh.select_similar); on
  objects every object whose shape is of a selected one's type (mesh, locator...), like GUI Maya 2027 (parity 932).
- ConvertSelectionToShellBorder = Select > Convert Selection > To Shell Border (operators/select_convert.py); a
  conversion that finds nothing leaves nothing selected, like Maya.
- SelectAllWires = Select > All by Type > Wires: the wire deformer nodes (Maya selects the wire nodes, not the
  curves). SelectAllCameras / SelectAllTransforms (operators/by_type.py) also select Maya's startup cameras (persp,
  top, front, side; no Blender object: kept as the shim's non-DAG selection), the selection in name order.
- ConnectNodeToIKFK = Key > IK/FK Keys > Connect to IK/FK on the selection, the IK handle selected last
  (operators/ik_fk.py); listConnections sees the connection (cmds_connections.py).
- DisableConstraints / EnableConstraints = Modify > Evaluate Nodes > Constraints (operators/modify_maya.py).
- makeLive = Modify > Make Live (operators/live.py): the given / selected meshes become live and are deselected;
  ``-none`` clears it. Maya's makeLive has no queryable flag (``-q`` gives None).
- DeleteAllImagePlanes = Edit > Delete All by Type > Image Planes: the image planes' shapes go, their transforms
  stay (operators/history.py).
- geomToBBox = Modify > Convert > Geometry to Bounding Box (operators/modify_maya.py).

Loaded by cmds_shim.py (``__all__`` are new commands)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

__all__ = ["SelectSimilar", "ConvertSelectionToShellBorder", "SelectAllWires", "SelectAllCameras", "SelectAllTransforms",
           "ConnectNodeToIKFK",
           "DisableConstraints", "EnableConstraints", "makeLive", "DeleteAllImagePlanes", "geomToBBox"]


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _components_picked():
    return [s for s in (_shim.ls(selection=True) or []) if "." in str(s)]


# --- Select ----------------------------------------------------------------------------------------------------------

def SelectSimilar(*args, **kwargs):
    """Select > Similar: components similar to the selected ones (the kit's component Select Similar); on objects the
    objects of the selected shapes' types."""
    _runtime("SelectSimilar", args, kwargs)
    if bpy.context.mode == 'EDIT_MESH' and _components_picked():
        bpy.ops.mesh.select_similar()
        return None
    if bpy.context.mode != 'OBJECT':
        return None
    # objects (GUI Maya 2027): every object whose shape is of a selected object's type, in scene order
    sel = _shim._selection()
    kinds = {_shim.shape_type(o) for o in sel} - {None}
    if not kinds:
        return None
    vl = _shim._view_layer()
    similar = [o for o in vl.objects if o is not None and o not in sel and _shim.shape_type(o) in kinds]
    _shim._select_only(sel + similar)
    return None


def ConvertSelectionToShellBorder(*args, **kwargs):
    """Select > Convert Selection > To Shell Border on the current component selection."""
    _runtime("ConvertSelectionToShellBorder", args, kwargs)
    if bpy.context.mode == 'EDIT_MESH':
        bpy.ops.allset.select_convert(kind='SHELL_BORDER')
    if not _components_picked():
        if bpy.context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        _shim.select(clear=True)          # Maya: nothing converted, nothing selected
    return None


def SelectAllWires(*args, **kwargs):
    """Select > All by Type > Wires: every wire deformer node."""
    from . import cmds_nodes
    _runtime("SelectAllWires", args, kwargs)
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    cmds_nodes.select_nodes(list(_shim.ls(type="wire") or []))
    return None


def _select_all_by_type(cmd, kind, args, kwargs):
    from . import cmds_nodes
    _runtime(cmd, args, kwargs)
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.allset.select_all_by_type(type=kind)
    picked = [str(n) for n in _shim.ls(selection=True) or []]
    cams = [c for c in _shim.DEFAULT_CAMERAS if bpy.data.objects.get(c) is None]
    if cams:
        # joints stay the skeleton's pose selection; ls -sl lists them in name order with the rest, like Maya
        cmds_nodes.select_nodes(sorted(set(picked) | set(cams)), keep_objects=True)
    return None


def SelectAllCameras(*args, **kwargs):
    """Select > All by Type > Cameras: every camera (transform), the startup cameras too."""
    return _select_all_by_type("SelectAllCameras", 'CAMERAS', args, kwargs)


def SelectAllTransforms(*args, **kwargs):
    """Select > All by Type > Transforms: every transform and joint, the startup cameras too."""
    return _select_all_by_type("SelectAllTransforms", 'TRANSFORMS', args, kwargs)


# --- Key > IK/FK Keys ------------------------------------------------------------------------------------------------

def ConnectNodeToIKFK(*args, **kwargs):
    """Key > IK/FK Keys > Connect to IK/FK: every selected item but the IK handle (selected last) gets an ikBlend
    connected to the handle's."""
    from ..operators import ik_fk
    from .cmds_rig_common import find_joint
    _runtime("ConnectNodeToIKFK", args, kwargs)
    items = []
    for name in _shim.ls(selection=True) or []:
        hit = find_joint(name)
        if hit is not None:
            arm, bone = hit
            items.append(arm.pose.bones[bone.name])
        elif bpy.data.objects.get(str(name)) is not None:
            items.append(bpy.data.objects[str(name)])
    if len(items) < 2:
        raise RuntimeError(ik_fk.CONNECT_SELECT_TWO)
    handle = items[-1]
    if not ik_fk._is_handle(handle):
        raise RuntimeError(ik_fk.CONNECT_LAST_HANDLE)
    ik_fk.connect_to_ik_fk(items, handle)
    _shim._view_layer()
    return None


# --- Modify ----------------------------------------------------------------------------------------------------------

def _constraints_on(cmd, on, args, kwargs):
    _runtime(cmd, args, kwargs)
    ev = bpy.context.scene.allset_eval
    if ev.constraint != on:
        ev.constraint = on
    _shim._view_layer()
    return None


def DisableConstraints(*args, **kwargs):
    """Modify > Evaluate Nodes > Constraints off."""
    return _constraints_on("DisableConstraints", False, args, kwargs)


def EnableConstraints(*args, **kwargs):
    """Modify > Evaluate Nodes > Constraints on."""
    return _constraints_on("EnableConstraints", True, args, kwargs)


def makeLive(*args, **kwargs):
    """``makeLive [objects]`` = Modify > Make Live on the given (else selected) meshes; ``-none`` clears it."""
    from ..operators import live
    f = _Flags("makeLive", kwargs)
    query = f.get("query", "q", False)
    none = f.get("none", "n", False)
    f.done()
    if query:
        return None
    names = [str(n) for n in _flatten(args)]
    obs = [] if none else ([_shim._object(n) for n in names] if names else _shim._selection())
    # the kit snaps onto meshes only: a NURBS surface can't be live
    live.set_objects(bpy.context.scene, [o for o in obs if o.type == 'MESH'])
    if obs:
        for ob in obs:
            ob.select_set(False)          # Maya: the live object is no longer selected
    _shim._view_layer()
    return None


def DeleteAllImagePlanes(*args, **kwargs):
    """Edit > Delete All by Type > Image Planes."""
    from ..operators import history
    _runtime("DeleteAllImagePlanes", args, kwargs)
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    history.delete_by_type(bpy.context, 'IMAGE_PLANES', list(bpy.context.scene.objects))
    _shim._view_layer()
    return None


def geomToBBox(*args, **kwargs):
    """``geomToBBox [objects] -single -nameSuffix _BBox -shaderColor r g b -keepOriginal``: each selected hierarchy
    (each mesh without ``-single``) becomes its bounding box; returns nothing, the boxes are selected."""
    from ..operators import modify_maya
    f = _Flags("geomToBBox", kwargs)
    name = f.get("name", "n", "")
    suffix = f.get("nameSuffix", "ns", "_BBox")
    single = f.get("single", "s", False)
    colour = f.get("shaderColor", "sc", (0.5, 0.5, 0.5))
    keep = f.get("keepOriginal", "ko", False)
    f.get("combineMesh", "cm")
    f.done()
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    names = [str(n) for n in _flatten(args)]
    obs = [_shim._object(n) for n in names] if names else _shim._selection()
    _shim._view_layer()                   # the objects' current world matrices
    made = modify_maya.geometry_to_bbox(bpy.context, obs, str(name or ""), str(suffix), not single,
                                        tuple(float(c) for c in colour), bool(keep))
    if not made:
        raise RuntimeError("geomToBBox: select geometry first")
    _shim._view_layer()
    return None
