# SPDX-License-Identifier: GPL-3.0-or-later
"""uifix lane, coordinator's items: Hypershade > File > Export Selected Network (writes the Hypershade's current /
selected materials as Maya ASCII) and Modify > Asset > Publish Node (Maya's "Publish Node" name prompt). The commands
live in command_line/cmds_uifix_ops.py."""

import bpy
from bpy.props import StringProperty
from bpy_extras.io_utils import ExportHelper

from .. import results


def _shim():
    from ..command_line import cmds_shim  # noqa: F401  (loads the shim and its node modules)
    from ..command_line import cmds_uifix_ops
    return cmds_shim, cmds_uifix_ops


def network_materials(context):
    """The materials Export Selected Network writes: the materials selected in the scene's Maya selection, else the
    Hypershade's current material."""
    cmds, _ops = _shim()
    mats = set(cmds.ls(materials=True) or [])
    names = [n for n in (cmds.ls(selection=True) or []) if n in mats and n in bpy.data.materials]
    if names:
        return names
    from ..ui.hypershade_materials import current
    cur = current(context)
    return [cur.name] if cur is not None else []


class ALLSET_OT_hs_export_network(bpy.types.Operator, ExportHelper):
    """Write the selected material network as a Maya ASCII file (Maya Hypershade > File > Export Selected Network)"""
    bl_idname = "allset.hs_export_network"
    bl_label = "Export Selection"
    bl_options = {'REGISTER'}

    filename_ext = ".ma"
    filter_glob: StringProperty(default="*.ma", options={'HIDDEN'})

    def invoke(self, context, event):
        if not network_materials(context):
            self.report({'ERROR'}, "Nothing selected to export.")
            return {'CANCELLED'}
        return ExportHelper.invoke(self, context, event)

    def execute(self, context):
        cmds, ops = _shim()
        try:
            path = ops.export_network(self.filepath, network_materials(context), cmds)
        except RuntimeError as ex:
            self.report({'ERROR'}, str(ex).strip())
            return {'CANCELLED'}
        results.result(self, f"Exported {path}")
        return {'FINISHED'}


class ALLSET_OT_publish_node(bpy.types.Operator):
    """Publish the selected asset member under a name and bind it (Maya Modify > Asset > Publish Node)"""
    bl_idname = "allset.publish_node"
    bl_label = "Publish Node"
    bl_options = {'REGISTER', 'UNDO'}

    publish_name: StringProperty(name="Enter name", default="name", options={'SKIP_SAVE'})

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self, title="Publish Node", confirm_text="OK")

    def draw(self, context):
        self.layout.label(text="Enter name:")
        self.layout.prop(self, "publish_name", text="")

    def execute(self, context):
        _cmds, ops = _shim()
        try:
            done = ops.publish_node(self.publish_name.strip())
        except RuntimeError as ex:
            self.report({'ERROR'}, str(ex).strip().splitlines()[-1])
            return {'CANCELLED'}
        results.result(self, f"Published {', '.join(n for _a, n in done)} as {self.publish_name.strip()}")
        return {'FINISHED'}


# --- Time Slider > Audio: the sound the Time Slider displays --------------------------------------------------------------

class ALLSET_OT_ts_display_sound(bpy.types.Operator):
    """Show this sound in the Time Slider (Maya Time Slider > Audio); Set Range to Sound Length uses it"""
    bl_idname = "allset.ts_display_sound"
    bl_label = "Display Sound"
    bl_options = {'REGISTER', 'UNDO'}

    sound: StringProperty(name="Sound", options={'SKIP_SAVE'})

    def execute(self, context):
        _cmds, ops = _shim()
        shown = ops.displayed_sound(context.scene)
        # Maya's list is a radio collection with an off state: picking the shown sound again hides it
        ops.display_sound(context.scene, None if shown is not None and shown.name == self.sound else self.sound)
        for area in context.screen.areas if context.screen else ():
            area.tag_redraw()
        return {'FINISHED'}


class ALLSET_MT_time_slider_audio(bpy.types.Menu):
    """Maya Time Slider > Audio: the scene's sounds; the checked one is displayed in the Time Slider"""
    bl_label = "Audio"

    def draw(self, context):
        _cmds, ops = _shim()
        scene = context.scene
        shown = ops.displayed_sound(scene)
        sounds = ops._scene_sounds(scene)
        if not sounds:
            self.layout.label(text="(none)")
        for s in sounds:
            self.layout.operator("allset.ts_display_sound", text=s.name, translate=False,
                                 icon='CHECKBOX_HLT' if shown is not None and shown.name == s.name
                                 else 'CHECKBOX_DEHLT').sound = s.name


classes = (ALLSET_OT_hs_export_network, ALLSET_OT_publish_node, ALLSET_OT_ts_display_sound,
           ALLSET_MT_time_slider_audio)
