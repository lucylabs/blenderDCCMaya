# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya 2027 Constrain > Rivet and Constrain > Closest Point.

- Rivet (Maya 2027: a uvPin node driving a new locator) on the selected vertices / edges / faces: one ``pinOutput``
  locator per component at its UV, oriented by the surface (normal = X, tangent = Y, the uvPin defaults); the
  locator's own channels stay 0 (the pin drives it). Maya selects ``uvPin1`` and ``pinOutput``. Built on the kit's
  UV Pin (pin_create.uv_pin, Components / New Locator).
- Closest Point (Maya: a closestPointOnMesh node): an input locator ``cpConstraintIn`` at the origin and an output
  locator ``cpConstraintPos`` that sits on the selected mesh at the point nearest the input (Blender: Copy Location
  from the input, then Shrinkwrap Nearest Surface Point onto the mesh, named after the node); the selected locator
  isn't changed. Maya selects ``cpConstraintPos``.
"""

import bpy

from .. import results
from . import deformers

CP_NODE = "allset_closest_point_node"     # cpConstraintPos: its closestPointOnMesh node name (closestPointOnMesh1)
MSG_RIVET = "Select vertices, edges or faces of a mesh to rivet to."
MSG_CP = "Select a mesh (and a locator) to make a closest point constraint."


class ALLSET_OT_rivet(bpy.types.Operator):
    """Pin a new locator to each selected component, following the deforming surface (Maya Constrain > Rivet)"""
    bl_idname = "allset.rivet"
    bl_label = "Rivet"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        from . import pin_create
        if context.mode != 'EDIT_MESH':
            self.report({'WARNING'}, MSG_RIVET)
            return {'CANCELLED'}
        try:
            # Maya 2027's Rivet frame: X = the surface normal, Z = the U direction (the kit's pin axes: normal X,
            # tangent -Y, which reads as that frame in the Y-up display)
            node, pinned, _inherit = pin_create.uv_pin(context, 'COMPONENTS', 'LOCATOR', "X", "-Y")
        except RuntimeError as ex:
            self.report({'WARNING'}, str(ex))
            return {'CANCELLED'}
        pin_create.select_created(context, node, pinned)
        results.result(self, node)
        return {'FINISHED'}


def _locator(context, name, like):
    from . import pin_create
    return pin_create._empty(context, name, like)


def _node_name():
    used = {o.get(CP_NODE) for o in bpy.data.objects} | {o.name for o in bpy.data.objects}
    n = 1
    while f"closestPointOnMesh{n}" in used:
        n += 1
    return f"closestPointOnMesh{n}"


def closest_point(context, mesh):
    """(node name, input locator, output locator) of a new Closest Point setup on ``mesh``."""
    from . import create
    node = _node_name()
    inp = _locator(context, "cpConstraintIn", mesh)
    out = _locator(context, "cpConstraintPos", mesh)
    for o in (inp, out):
        o[create.LOCATOR_PROP] = True
    out[CP_NODE] = node
    c1 = out.constraints.new('COPY_LOCATION')
    c1.name = node + " input"
    c1.target = inp
    c2 = out.constraints.new('SHRINKWRAP')
    c2.name = node
    c2.target = mesh
    c2.shrinkwrap_type = 'NEAREST_SURFACE'
    context.view_layer.update()
    return node, inp, out


class ALLSET_OT_closest_point(bpy.types.Operator):
    """Make a locator that stays on the selected mesh at the point nearest an input locator (Maya Constrain >
    Closest Point)"""
    bl_idname = "allset.closest_point"
    bl_label = "Closest Point"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        mesh = next((o for o in context.selected_objects if o.type == 'MESH'), None)
        if mesh is None:
            self.report({'WARNING'}, MSG_CP)
            return {'CANCELLED'}
        node, _inp, out = closest_point(context, mesh)
        deformers._select_only(context, [out], out)
        results.result(self, node)
        return {'FINISHED'}


classes = (ALLSET_OT_rivet, ALLSET_OT_closest_point)
