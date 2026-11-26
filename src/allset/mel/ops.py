# SPDX-License-Identifier: GPL-3.0-or-later
"""Script Editor > File > Source Script...: run a .mel file in the session's MEL interpreter (Maya's ``source``;
its global procs stay defined). Open Maya ASCII: a new scene from a .ma file (``ma_io``); File > Import / Export
All / Export Selection read and write .ma through ``operators/file_io.py``."""

import os

import bpy
from bpy.props import StringProperty


class ALLSET_OT_mel_source_file(bpy.types.Operator):
    """Run a MEL script file (Maya's Source Script): its procedures stay defined for later MEL"""
    bl_idname = "allset.mel_source_file"
    bl_label = "Source Script"
    bl_options = {'REGISTER', 'UNDO'}

    filepath: StringProperty(subtype='FILE_PATH', options={'SKIP_SAVE'})
    filter_glob: StringProperty(default="*.mel", options={'HIDDEN'})

    def invoke(self, context, event):
        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}

    def execute(self, context):
        path = bpy.path.abspath(self.filepath)
        if not os.path.isfile(path):
            self.report({'ERROR'}, f"No such file: {path}")
            return {'CANCELLED'}
        from ..command_line import runner
        quoted = path.replace("\\", "/").replace('"', '\\"')
        res = runner.run_mel(f'source "{quoted}";', remember=False)
        try:
            from ..ui import script_editor
            script_editor.write_history(self, f'source "{quoted}";', res, "MEL")
        except Exception:
            if res.error:
                self.report({'ERROR'}, res.text)
        return {'CANCELLED'} if res.error else {'FINISHED'}


class ALLSET_OT_open_maya_ascii(bpy.types.Operator):
    """Open a Maya ASCII scene (.ma): a new scene with the file's objects, history, materials and animation"""
    bl_idname = "allset.open_maya_ascii"
    bl_label = "Open Maya ASCII"
    bl_options = {'REGISTER', 'UNDO'}

    filepath: StringProperty(subtype='FILE_PATH', options={'SKIP_SAVE'})
    filter_glob: StringProperty(default="*.ma;*.mb", options={'HIDDEN'})

    def invoke(self, context, event):
        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}

    def execute(self, context):
        from . import ma_io
        path = bpy.path.abspath(self.filepath)
        try:
            b = ma_io.open_ma(path)
        except RuntimeError as ex:
            self.report({'ERROR'}, str(ex))
            return {'CANCELLED'}
        for msg in b.skipped[:20]:
            self.report({'WARNING'}, msg)
        from .. import results
        results.result(self, f"Opened {os.path.basename(path)}: {len(b.made)} object(s)")
        return {'FINISHED'}


classes = (ALLSET_OT_mel_source_file, ALLSET_OT_open_maya_ascii)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    from . import reset
    reset()
