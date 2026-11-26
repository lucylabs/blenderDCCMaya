# SPDX-License-Identifier: GPL-3.0-or-later
"""Operators of the uirest lane a (parity/ui).

``allset.uirest_a_file``: the file step of a Maya file command's option window (Save Scene As, Create Reference,
Alembic / GPU / geometry cache, weight maps; operators/option_windows_uirest_a.py): Maya's option window holds the
options and its command button asks for the file; here the kit's file browser asks, then the window's command
(``FILE_RUNS``) runs with the options it was given.
"""

import json
import os

import bpy
from bpy.props import BoolProperty, StringProperty


class ALLSET_OT_uirest_a_file(bpy.types.Operator):
    """Pick the file for this Maya command, then run it with its option window's settings"""
    bl_idname = "allset.uirest_a_file"
    bl_label = "Choose File"
    bl_options = {'REGISTER', 'UNDO', 'INTERNAL'}

    key: StringProperty(options={'SKIP_SAVE', 'HIDDEN'})
    values: StringProperty(options={'SKIP_SAVE', 'HIDDEN'})
    save: BoolProperty(options={'SKIP_SAVE', 'HIDDEN'})
    filepath: StringProperty(subtype='FILE_PATH', options={'SKIP_SAVE'})
    filter_glob: StringProperty(default="*", options={'HIDDEN', 'SKIP_SAVE'})
    check_existing: BoolProperty(default=True, options={'HIDDEN', 'SKIP_SAVE'})

    def invoke(self, context, event):
        from . import project
        if not self.filepath or not os.path.isabs(self.filepath):
            try:
                root = project.ensure_root(context)
            except (OSError, RuntimeError, AttributeError):
                root = ""
            if root:
                self.filepath = os.path.join(root, self.filepath or "")
        self.check_existing = self.save
        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}

    def execute(self, context):
        from . import option_windows, option_windows_uirest_a
        fn = option_windows_uirest_a.FILE_RUNS.get(self.key)
        if fn is None:
            self.report({'ERROR'}, f"No Maya file command {self.key}")
            return {'CANCELLED'}
        path = bpy.path.abspath(self.filepath)
        if not path or os.path.isdir(path):
            self.report({'ERROR'}, "No file name")
            return {'CANCELLED'}
        if not self.save and not os.path.isfile(path):
            self.report({'ERROR'}, f"Unable to open file {self.filepath}")
            return {'CANCELLED'}
        try:
            values = json.loads(self.values) if self.values else {}
        except ValueError:
            values = {}
        window = option_windows._BY_KEY.get(self.key)
        if window is not None:
            values = {**window.defaults(), **values}
        try:
            res = fn(context, path, values)
        except RuntimeError as ex:
            self.report({'ERROR'}, str(ex).strip().splitlines()[-1])
            return {'CANCELLED'}
        return res if isinstance(res, set) else {'FINISHED'}


classes = (ALLSET_OT_uirest_a_file,)
