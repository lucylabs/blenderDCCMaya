# SPDX-License-Identifier: GPL-3.0-or-later
"""'Maya' workspace: a copy of the current workspace whose Properties area is set to the
Object tab, where the Channel Box panel sits at the top."""

import bpy

WS_NAME = "Maya"


def _largest(screen, kind):
    areas = [a for a in screen.areas if a.type == kind]
    return max(areas, key=lambda a: a.width * a.height) if areas else None


class DCC_OT_maya_workspace_create(bpy.types.Operator):
    """Create (or switch to) a 'Maya' workspace with a Channel Box area on the right"""
    bl_idname = "dcc.maya_workspace_create"
    bl_label = "Create Maya Workspace"

    def execute(self, context):
        win = context.window
        ws = bpy.data.workspaces.get(WS_NAME)
        if ws is None:
            bpy.ops.workspace.duplicate()
            ws = win.workspace
            ws.name = WS_NAME
            # The new screen may not exist until the next redraw; finish layout in a timer.
            bpy.app.timers.register(lambda: _layout(win), first_interval=0.05)
        win.workspace = ws
        return {'FINISHED'}


def _layout(win):
    screen = win.screen
    props = _largest(screen, 'PROPERTIES')
    if props is None:
        view = _largest(screen, 'VIEW_3D')
        if view is None:
            return None
        before = {a.as_pointer() for a in screen.areas}
        region = next(r for r in view.regions if r.type == 'WINDOW')
        with bpy.context.temp_override(window=win, area=view, region=region):
            bpy.ops.screen.area_split(direction='VERTICAL', factor=0.78)
        new = [a for a in screen.areas if a.as_pointer() not in before]
        pair = [view] + new
        props = max(pair, key=lambda a: a.x)
        props.type = 'PROPERTIES'
    props.spaces.active.context = 'OBJECT'
    return None


def register():
    bpy.utils.register_class(DCC_OT_maya_workspace_create)


def unregister():
    bpy.utils.unregister_class(DCC_OT_maya_workspace_create)
