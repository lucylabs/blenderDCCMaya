# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Mesh > Reduce (polyReduce): a Decimate modifier (Channel Box INPUTS polyReduceN) at Maya's default
Percentage 50, so the menu item reduces the mesh at once like Maya (Blender's own default ratio 1 reduced nothing).
"""

import bpy

PERCENTAGE = 50.0          # polyReduce -percentage default


class ALLSET_OT_reduce(bpy.types.Operator):
    """Reduce the selected meshes to half their triangles (Maya Mesh > Reduce, Percentage 50): a Decimate
    modifier, its Ratio editable as the polyReduce node"""
    bl_idname = "allset.reduce"
    bl_label = "Reduce"
    bl_options = {'REGISTER', 'UNDO'}

    percentage: bpy.props.FloatProperty(name="Percentage", default=PERCENTAGE, min=0.0, max=100.0,
                                        options={'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return context.mode in {'OBJECT', 'EDIT_MESH'}

    def execute(self, context):
        from . import maya_errors
        try:
            maya_errors.check_modifier(context, 'DECIMATE')     # Maya's polyReduce selection errors
        except maya_errors.MayaError as err:
            self.report({'ERROR'}, err.text)
            return {'CANCELLED'}
        obs = [o for o in context.selected_objects if o.type == 'MESH']
        if not obs and context.active_object is not None and context.active_object.type == 'MESH':
            obs = [context.active_object]
        if not obs:
            return {'CANCELLED'}
        for ob in obs:
            mod = ob.modifiers.new("Decimate", 'DECIMATE')
            mod.ratio = max(0.0, min(1.0, 1.0 - self.percentage / 100.0))
        return {'FINISHED'}


classes = (ALLSET_OT_reduce,)
