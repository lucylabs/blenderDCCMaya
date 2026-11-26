# SPDX-License-Identifier: GPL-3.0-or-later
import bpy

from . import modes


def get_prefs(context=None):
    context = context or bpy.context
    addon = context.preferences.addons.get(__package__)
    return addon.preferences if addon else None


def current_mode(context=None):
    p = get_prefs(context)
    return p.mode if p else 'BLENDER'


def _mode_update(self, context):
    modes.apply_mode(self.mode, context)


def _theme_update(self, context):
    if self.mode != 'MAYA':
        return
    from .maya import theme
    theme.apply() if self.maya_theme else theme.restore()


def _redraw(self, context):
    for win in context.window_manager.windows:
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                area.tag_redraw()


class DCC_AddonPreferences(bpy.types.AddonPreferences):
    bl_idname = __package__

    mode: bpy.props.EnumProperty(
        name="Workflow Mode",
        items=[
            ('BLENDER', "Blender", "Blender's own workflow"),
            ('MAYA', "Maya", "Maya-style workflow: Y-up display, Channel Box, Maya view names"),
            ('NUKE', "Nuke (not yet)", "Nuke-style compositing workflow (in development, does nothing yet)"),
        ],
        default='BLENDER',
        update=_mode_update,
    )
    orient_widget: bpy.props.EnumProperty(
        name="Orientation Widget",
        description="Corner widget shown in the 3D viewport in Maya mode",
        items=[
            ('TRIAD', "Axis Triad", "Small Y-up axis triad in the bottom-left corner"),
            ('VIEWCUBE', "View Cube", "Clickable Y-up view cube in the top-right corner"),
            ('BOTH', "Both", "Show the triad and the view cube"),
        ],
        default='TRIAD',
        update=_redraw,
    )
    maya_theme: bpy.props.BoolProperty(
        name="Maya-style Theme",
        description="In Maya mode, swap the Y/Z axis colours and use Maya-style greys. "
                    "Your own theme colours are restored when you leave Maya mode",
        default=True,
        update=_theme_update,
    )

    def draw(self, context):
        layout = self.layout
        layout.prop(self, "mode")
        col = layout.column(heading="Maya Mode")
        col.prop(self, "orient_widget")
        col.prop(self, "maya_theme")
        col.operator("dcc.maya_workspace_create", icon='WORKSPACE')


def register():
    bpy.utils.register_class(DCC_AddonPreferences)


def unregister():
    bpy.utils.unregister_class(DCC_AddonPreferences)
