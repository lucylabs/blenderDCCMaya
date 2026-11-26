# SPDX-License-Identifier: GPL-3.0-or-later
"""Operators of the uirest lane b (parity/ui).

``allset.uirest_b_run``: a Maya menu item mapped by this lane (ui/menu_map_uirest_b.py), run with its option window
(operators/option_windows_uirest_b.py): the saved option values over Maya's defaults, like Maya's menu item with its
option variables. A Maya error stays an error.
"""

import bpy
from bpy.props import StringProperty

from .. import undo_steps


@undo_steps.no_redo_panel
class ALLSET_OT_uirest_b_run(bpy.types.Operator):
    """Run this Maya command with its option window's settings (the option box sets them)"""
    bl_idname = "allset.uirest_b_run"
    bl_label = "Maya Command"
    bl_options = {'REGISTER', 'UNDO'}

    item: StringProperty(name="Menu item", options={'SKIP_SAVE', 'HIDDEN'})

    @classmethod
    def description(cls, context, props):
        from . import option_windows
        w = option_windows.find_path(props.item) if props is not None else None
        if props is None:
            return cls.__doc__
        return f"Maya {w.title[:-len(' Options')] if w and w.title.endswith(' Options') else props.item}"

    def execute(self, context):
        from . import option_windows
        window = option_windows.find_path(self.item)
        if window is None:
            self.report({'ERROR'}, f"No Maya command for {self.item}")
            return {'CANCELLED'}
        res = option_windows.run(window, context, option_windows.saved(window.key))
        if isinstance(res, str):
            self.report({'ERROR'}, res)
            return {'CANCELLED'}
        return {'FINISHED'}


classes = (ALLSET_OT_uirest_b_run,)
