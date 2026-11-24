# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 10b:

- DisplacementToPolygon = Modify > Convert > Displacement to Polygons on the selected meshes whose shading group has a
  displacementShader (``connectAttr disp.displacement blinn1SG.displacementShader``, cmds_shading_nodes.py): a
  history-free copy ``<name>_displacementN`` (shape ``<shape>_displacementN``) in world space, its vertices moved
  along their normals by the displacement (``getAttr`` of the displacement plug times ``scale``: one value for the
  whole mesh, no per-vertex texture lookup); the copies are selected. Maya tessellates through its renderer's
  displacement approximation, so the copy keeps the original's faces (parity 1685, a documented limit).

Loaded by cmds_shim.py (``__all__`` are the commands it adds)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

__all__ = ["DisplacementToPolygon"]


def _extend_shim():
    """Nothing wrapped (kept for cmds_shim.py's registration pattern)."""


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _unique(base, taken):
    from ..operators import naming
    return f"{base}{naming.next_number(base, taken)}"


def _displacement(ob):
    """The displacement (Maya cm) of ``ob``'s first material that has a displacementShader, or None."""
    from . import cmds_shading_nodes as _sn
    for slot in ob.material_slots:
        if slot.material is None:
            continue
        found = _sn.displacement_source(slot.material)
        if found is None:
            continue
        group, attr = found
        value = float(_sn.evaluate(group, attr))
        if _sn.resolve(_sn.type_of(group), "scale") is not None:
            value *= float(_sn.evaluate(group, "scale"))
        return value
    return None


def DisplacementToPolygon(*args, **kwargs):
    """Modify > Convert > Displacement to Polygons (see the module notes)."""
    _runtime("DisplacementToPolygon", args, kwargs)
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    meshes = [o for o in _shim._selection() if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("DisplacementToPolygon: select a polygon mesh with a displacement shader")
    deps = bpy.context.evaluated_depsgraph_get()
    made = []
    for ob in meshes:
        d = _displacement(ob)
        if d is None:
            continue
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(deps), preserve_all_data_layers=True, depsgraph=deps)
        me.transform(ob.matrix_world)
        offset = _shim._to_bu(d)
        for v, n in zip(me.vertices, me.vertex_normals):
            v.co += n.vector * offset
        me.update()
        shape = _shim.shape_of(ob) or ob.data.name
        new = bpy.data.objects.new(_unique(ob.name + "_displacement", {o.name for o in bpy.data.objects}), me)
        for col in ob.users_collection or (bpy.context.scene.collection,):
            col.objects.link(new)
            break
        new.rotation_mode = ob.rotation_mode
        me.name = _unique(shape + "_displacement", {m.name for m in bpy.data.meshes if m is not me})
        made.append(new)
    if not made:
        raise RuntimeError("DisplacementToPolygon: the selected meshes have no displacement shader")
    _shim._view_layer()
    _shim._select_only(made)
    return None
