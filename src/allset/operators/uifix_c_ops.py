# SPDX-License-Identifier: GPL-3.0-or-later
"""Operators of the uifix lane (option boxes of commands the menus left greyed).

``allset.uifix_c_run``: the menu item of a Maya command the kit runs through its maya.cmds look-alike, with the
option window of that path (operators/option_windows_uifix_c.py): the saved option values over Maya's defaults, like
Maya's menu item with its option variables. A Maya error stays an error (the look-alike's RuntimeError text).
"""

import bpy
from bpy.props import StringProperty

from .. import undo_steps


@undo_steps.no_redo_panel
class ALLSET_OT_uifix_c_run(bpy.types.Operator):
    """Run this Maya command with its option window's settings (the □ option box sets them)"""
    bl_idname = "allset.uifix_c_run"
    bl_label = "Maya Command"
    bl_options = {'REGISTER', 'UNDO'}

    item: StringProperty(name="Menu item", options={'SKIP_SAVE', 'HIDDEN'})

    @classmethod
    def description(cls, context, props):
        from . import option_windows
        w = option_windows.find_path(props.item) if props is not None else None
        return f"Maya {w.title[:-len(' Options')] if w and w.title.endswith(' Options') else props.item}" \
            if props is not None else cls.__doc__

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


def animated_sweep(context, start, end, by, uniform=True, degree=3, close=False):
    """Visualize > Create Animated Sweep (performAnimSweep): a copy of each selected curve per sample from ``start``
    to ``end`` every ``by`` frames (``transformN_k`` in ``snapshotNGroup``), lofted into ``loftedSurfaceN`` (Maya's
    uniform / chord-length parameterisation, linear or cubic, open or closed), which is selected; the current time
    stays. The defaults are the look-alike's AnimationSweep (frames 1 to 10)."""
    from ..command_line import cmds_shim as shim
    from . import anim_snapshot, curves_maya
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    curves = [o for o in shim._selection() if o.type == 'CURVE']
    if not curves:
        raise RuntimeError("AnimationSweep: select an animated curve")
    if by <= 0 or end < start:
        raise RuntimeError("AnimationSweep: the time range is empty")
    scene = context.scene
    keep = (scene.frame_current, scene.frame_subframe)
    frames, t = [], start
    while t <= end + 1e-6:
        frames.append(t)
        t += by
    out = None
    for src in curves:
        n = anim_snapshot.next_number({o.name for o in bpy.data.objects})
        coll = src.users_collection[0] if src.users_collection else context.collection
        grp = bpy.data.objects.new(f"snapshot{n}Group", None)
        grp.empty_display_size = 0.0
        grp["allset_node_type"] = anim_snapshot.GROUP_TYPE
        coll.objects.link(grp)
        shim.new_rotation_mode(grp)
        copies = []
        for k, frame in enumerate(frames, 1):
            whole = int(frame // 1)
            scene.frame_set(whole, subframe=frame - whole)
            c = curves_maya.maya_curve(src, world=True)
            ob = curves_maya._new_curve_object(context, f"transform{n}_{k}", [], select=False)
            ob.data.name = f"transform{n}_Shape{k}"
            curves_maya.set_maya_curve(ob, c, world=True)
            ob.parent = grp
            copies.append(ob)
        scene.frame_set(keep[0], subframe=keep[1])
        shim._view_layer()
        out = shim.loft(*[o.name for o in copies], uniform=uniform, degree=degree, close=close)
    return out


classes = (ALLSET_OT_uifix_c_run,)
