# SPDX-License-Identifier: GPL-3.0-or-later
"""Generate > Create Interactive Groom Splines and Generate > Convert Interactive Groom to Polygons (tag groom).

Both run the kit's maya.cmds look-alikes (command_line/cmds_groom_ops.py): ``xgmCreateSplineDescription`` on the
selected mesh (a hair Curves object with Maya's description / base / scale / sculpt nodes) and
``xgmSplineGeometryConvert`` (card meshes under ``<description>_convert``)."""

import bpy
from bpy.props import BoolProperty, FloatProperty, IntProperty, StringProperty


def _cmds():
    from ..command_line import cmds_shim
    return cmds_shim


def _unique(name):
    taken = {o.name for o in bpy.data.objects}
    if name not in taken:
        return name
    base = name.rstrip("0123456789")
    i = 1
    while "%s%d" % (base, i) in taken:
        i += 1
    return "%s%d" % (base, i)


class ALLSET_OT_xgen_create_groom_splines(bpy.types.Operator):
    """Grow interactive groom splines on the selected mesh (Maya Generate > Create Interactive Groom Splines)"""
    bl_idname = "allset.xgen_create_groom_splines"
    bl_label = "Create Interactive Groom Splines"
    bl_options = {'REGISTER', 'UNDO'}

    description_name: StringProperty(name="Name", default="description1",
                                     description="Name of the new description")
    density: FloatProperty(name="Density", default=1.0, min=0.0, soft_max=100.0,
                           description="Splines per square unit of the mesh surface")
    length: FloatProperty(name="Length", default=1.0, min=0.0, description="Length of each spline")
    width: FloatProperty(name="Width", default=1.0, min=0.0, description="Width of each spline (the base's Init "
                         "Width; the description's Width scales it)")
    cv_count: IntProperty(name="CV Count", default=5, min=4, max=100, description="Control vertices per spline")
    seed: IntProperty(name="Seed", default=0, min=0, description="Seed of the random root placement")
    create_hair: BoolProperty(name="Create Hair", default=True,
                              description="Grow the splines now (off: an empty description to groom with brushes)")

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        return ob is not None and ob.type == 'MESH'

    def invoke(self, context, event):
        self.description_name = _unique("description1")
        return context.window_manager.invoke_props_dialog(self)

    def execute(self, context):
        mesh = context.active_object
        try:
            _cmds().xgmCreateSplineDescription(mesh.name, name=self.description_name or "description1",
                                               density=self.density, length=self.length, width=self.width,
                                               cvCount=self.cv_count, generatorSeed=self.seed,
                                               createDefaultHair=self.create_hair)
        except RuntimeError as ex:
            self.report({'ERROR'}, str(ex))
            return {'CANCELLED'}
        return {'FINISHED'}


class ALLSET_OT_xgen_groom_to_polygons(bpy.types.Operator):
    """Convert the selected interactive groom to card meshes (Maya Generate > Convert Interactive Groom to Polygons)"""
    bl_idname = "allset.xgen_groom_to_polygons"
    bl_label = "Convert Interactive Groom to Polygons"
    bl_options = {'REGISTER', 'UNDO'}

    combine_mesh: BoolProperty(name="Combine Mesh", default=True,
                               description="One mesh for every card (off: one mesh per spline)")

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        return ob is not None and ob.type == 'CURVES'

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)

    def execute(self, context):
        ob = context.active_object
        try:
            _cmds().xgmSplineGeometryConvert(ob.name, combineMesh=self.combine_mesh, createGuideJoints=False,
                                             createStripJoints=False, autoBindSkin=False)
        except RuntimeError as ex:
            self.report({'ERROR'}, str(ex))
            return {'CANCELLED'}
        return {'FINISHED'}


classes = (ALLSET_OT_xgen_create_groom_splines, ALLSET_OT_xgen_groom_to_polygons)
