# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya menu items on materials and objects:

- Edit > Delete All by Type > Shading Groups and Materials (``allset.delete_all_materials``): every material but
  Maya's defaults (lambert1, standardSurface1, openPBR_shader1), assigned ones too; their shapes go back to
  initialShadingGroup (command_line/cmds_hypershade_ops.py, shared with the Hypershade's Edit menu).
- Modify > Replace Objects (``allset.replace_objects``, Maya's defaults: Replace with Duplicate, the targets'
  transforms): each selected object but the last picked is replaced by a duplicate of the last picked (Maya's next
  name, no history) placed with its transform, parent and the target's place in the hierarchy; the targets are
  deleted, nothing stays selected.
"""

import bpy

from .. import results
from . import pick_order


class ALLSET_OT_delete_all_materials(bpy.types.Operator):
    """Delete every material and shading group but Maya's defaults; their objects go back to the default material
    (Maya Edit > Delete All by Type > Shading Groups and Materials)"""
    bl_idname = "allset.delete_all_materials"
    bl_label = "Shading Groups and Materials"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        from ..command_line import cmds_shim  # noqa: F401  (loads the shim and its node modules)
        from ..command_line import cmds_hypershade_ops
        gone = cmds_hypershade_ops.delete_all_materials()
        wm = context.window_manager
        if getattr(wm, "allset_hs_material", "") in gone:
            wm.allset_hs_material = ""
        n = len(gone)
        results.result(self, f"Deleted {n} material{'s' if n != 1 else ''}")
        return {'FINISHED'}


class ALLSET_OT_replace_objects(bpy.types.Operator):
    """Replace the selected objects with duplicates of the last selected one, placed with their transforms (Maya
    Modify > Replace Objects)"""
    bl_idname = "allset.replace_objects"
    bl_label = "Replace Objects"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT'

    def execute(self, context):
        obs = pick_order.ordered(context)
        if len(obs) < 2:
            self.report({'WARNING'}, "Select the objects to replace, then the replacement object last")
            return {'CANCELLED'}
        active = context.view_layer.objects.active          # Maya's lead (the last picked) is the kit's active one
        source = active if active in obs else obs[-1]
        targets = [o for o in obs if o is not source]
        from ..command_line import cmds_shim
        made = []
        for target in targets:
            name = cmds_shim.duplicate(source.name)[0]
            ob = bpy.data.objects[name]
            if ob.parent is not target.parent:
                ob.parent = target.parent
            ob.matrix_parent_inverse = target.matrix_parent_inverse.copy()
            ob.rotation_mode = target.rotation_mode
            ob.location = target.location
            ob.rotation_euler = target.rotation_euler
            ob.rotation_quaternion = target.rotation_quaternion
            ob.scale = target.scale
            made.append(ob.name)
            bpy.data.objects.remove(target)
        for o in context.view_layer.objects:
            if o is not None and o.select_get():
                o.select_set(False)
        context.view_layer.objects.active = None
        results.result(self, f"Replaced with {', '.join(made)}")
        return {'FINISHED'}


classes = (ALLSET_OT_delete_all_materials, ALLSET_OT_replace_objects)
