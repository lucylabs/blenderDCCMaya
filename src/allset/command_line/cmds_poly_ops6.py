# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Edit Mesh runtime commands that Maya runs on the current selection.

``SmartExtrude`` (Edit Mesh > Smart Extrude): from a script Maya makes the ``polySmartExtrudeN`` node at once with no
offset (the extruded faces sit on the old ones until the manipulator moves them) and selects the faces and the node.
The kit's Smart Extrude is an interactive tool that keeps no node, so the command runs the kit's face extrusion
(Maya's ids, like ``polyExtrudeFacet`` with Keep Faces Together) and notes ``polySmartExtrudeN`` in the mesh's
history (operators/prim_history.note_node).

Loaded by cmds_shim.py (``__all__`` are new commands)."""

import re

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags

_FACES = re.compile(r"^([^.]+)\.f\[")


def _edges_by_faces(ob):
    """Maya's polySmartExtrude builds a new mesh from its faces: edge ids in the order the faces' corners first
    reach them (face 0's corner 0 - 1, 1 - 2 ...), vertex and face ids as the extrusion left them."""
    import bmesh
    from ..operators import maya_ids
    edit = ob.mode == 'EDIT'
    bm = bmesh.from_edit_mesh(ob.data) if edit else bmesh.new()
    if not edit:
        bm.from_mesh(ob.data)
    bm.faces.ensure_lookup_table()
    key = {}
    for f in bm.faces:
        for lp in f.loops:
            key.setdefault(lp.edge, len(key))
    maya_ids.reorder(bm, None, key, None)
    if edit:
        bmesh.update_edit_mesh(ob.data)
    else:
        bm.to_mesh(ob.data)
        bm.free()
        ob.data.update()


def SmartExtrude(*args, **kwargs):
    """``SmartExtrude`` = Edit Mesh > Smart Extrude on the selected faces: the faces extruded in place, the
    ``polySmartExtrudeN`` node noted on each mesh; the faces and the nodes end up selected. Returns nothing (a runtime
    command)."""
    from ..operators import prim_history
    f = _Flags("SmartExtrude", kwargs)
    f.done()
    if args:
        raise TypeError("SmartExtrude takes no arguments (it works on the selection)")
    picked = [str(s) for s in _shim.ls(selection=True)]
    by_object = {}
    for item in picked:
        m = _FACES.match(item)
        if m:
            by_object.setdefault(m.group(1), []).append(item)
    if not by_object:
        raise RuntimeError("SmartExtrude: select faces to extrude")
    nodes = []
    for name, faces in by_object.items():
        ob = _shim._object(name)
        owner = prim_history.owner_of(ob)
        kept = owner[prim_history.KEY].to_dict() if owner is not None else None
        _shim.polyExtrudeFacet(*faces, ch=False, keepFacesTogether=True)
        _edges_by_faces(ob)
        # -ch 0 bakes the history: the creation node (polyCube1) stays upstream of the Smart Extrude node in Maya
        if owner is not None and kept is not None and prim_history.KEY not in owner:
            owner[prim_history.KEY] = kept
        node = prim_history.next_node_name("polySmartExtrude")
        if owner is not None:
            prim_history.note_node(ob, node, "polySmartExtrude")
        else:                   # no creation node to note it on: the mesh's own node list (like polyUnite)
            from .cmds_nodes import HISTORY_PROP, _all_names, unique_node_name
            node = unique_node_name(node, _all_names())
            entries = [dict(e) for e in ob.data.get(HISTORY_PROP, ())]
            ob.data[HISTORY_PROP] = entries + [{"name": node, "type": "polySmartExtrude", "values": {}}]
        nodes.append(node)
    from .cmds_nodes import select_nodes
    _shim.select(*[i for fs in by_object.values() for i in fs])
    _shim._view_layer()
    select_nodes(nodes, keep_objects=True)           # the nodes beside the faces, like Maya
    return None


__all__ = ["SmartExtrude"]
