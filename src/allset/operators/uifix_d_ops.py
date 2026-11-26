# SPDX-License-Identifier: GPL-3.0-or-later
"""Operators of the uifix lane (window / editor items and FX option boxes).

- ``allset.manipulators_display``: Display > Show / Hide > Camera / Light Manipulators = the 3D Views' camera / light
  gizmos (Blender draws them on the active camera / light).
- ``allset.viewport_window``: Windows > General Editors > Viewport, a floating window with a copy of the main view.
- ``allset.range_slider_toggle``: Windows > UI Elements > Range Slider = the Timeline header (the kit draws Maya's
  Range Slider row there, ui/time_slider_header.py).
- ``allset.ui_elements``: Windows > UI Elements > Show All / Restore UI Elements.
"""

import bpy
from bpy.props import BoolProperty, EnumProperty

GIZMOS = {'CAMERA': ("show_gizmo_camera_lens", "show_gizmo_camera_dof_distance"),
          'LIGHT': ("show_gizmo_light_size", "show_gizmo_light_look_at")}


def view3d_spaces(context):
    for win in context.window_manager.windows:
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                yield area.spaces.active


class ALLSET_OT_manipulators_display(bpy.types.Operator):
    """Show or hide the camera / light manipulators in every 3D View (Maya Display > Show / Hide: Blender's camera
    and light gizmos, drawn on the active camera or light)"""
    bl_idname = "allset.manipulators_display"
    bl_label = "Camera / Light Manipulators"
    bl_options = {'REGISTER'}

    kind: EnumProperty(items=(('CAMERA', "Camera", ""), ('LIGHT', "Light", "")), name="Manipulators",
                       options={'SKIP_SAVE'})
    show: BoolProperty(name="Show", default=True, options={'SKIP_SAVE'})

    def execute(self, context):
        for space in view3d_spaces(context):
            for prop in GIZMOS[self.kind]:
                setattr(space, prop, self.show)
            if self.show:
                space.show_gizmo = True
        return {'FINISHED'}


def main_area(context):
    from ..ui.status_line import main_view3d
    window = context.window
    area = main_view3d(window.screen)[0] if window is not None else None
    if area is None and window is not None:
        views = [a for a in window.screen.areas if a.type == 'VIEW_3D']
        area = max(views, key=lambda a: a.width * a.height, default=None)
    return area


class ALLSET_OT_viewport_window(bpy.types.Operator):
    """Open a viewport in its own window (Maya Windows > General Editors > Viewport): a copy of the main 3D View"""
    bl_idname = "allset.viewport_window"
    bl_label = "Viewport"
    bl_options = {'REGISTER'}

    @classmethod
    def poll(cls, context):
        return context.window is not None and not bpy.app.background

    def execute(self, context):
        area = main_area(context)
        if area is None:
            self.report({'WARNING'}, "No 3D View to copy")
            return {'CANCELLED'}
        from .menu_extras import open_window
        open_window(context, area, "viewport")
        return {'FINISHED'}


def timeline_areas(context):
    for win in context.window_manager.windows:
        for area in win.screen.areas:
            if area.type == 'DOPESHEET_EDITOR' and area.spaces.active.mode == 'TIMELINE':
                yield area


class ALLSET_OT_range_slider_toggle(bpy.types.Operator):
    """Show or hide the Range Slider (Maya Windows > UI Elements > Range Slider): the Timeline header, where the kit
    draws Maya's Range Slider row"""
    bl_idname = "allset.range_slider_toggle"
    bl_label = "Range Slider"
    bl_options = {'REGISTER'}

    show: EnumProperty(items=(('TOGGLE', "Toggle", ""), ('SHOW', "Show", ""), ('HIDE', "Hide", "")),
                       name="Show", options={'SKIP_SAVE'})

    def execute(self, context):
        areas = list(timeline_areas(context))
        if not areas:
            self.report({'WARNING'}, "No Timeline (Time Slider) in this layout")
            return {'CANCELLED'}
        state = {'SHOW': True, 'HIDE': False}.get(self.show, not areas[0].spaces.active.show_region_header)
        for area in areas:
            area.spaces.active.show_region_header = state
            area.tag_redraw()
        return {'FINISHED'}


def leave_hide_all(context):
    """Leave Hide All UI Elements (a full-screen view without panels); True when it was on."""
    window, screen = context.window, context.screen
    if window is None or screen is None or not screen.show_fullscreen or not screen.areas:
        return False
    area = screen.areas[0]
    region = next((r for r in area.regions if r.type == 'WINDOW'), None)
    with context.temp_override(window=window, screen=screen, area=area, region=region):
        bpy.ops.screen.screen_full_area(use_hide_panels=True)
    return True


class ALLSET_OT_ui_elements(bpy.types.Operator):
    """Maya Windows > UI Elements > Show All UI Elements (Status Line, Shelf, Range Slider, Command Line, Help Line,
    Tool Box) / Restore UI Elements (the layout from before Hide All UI Elements)"""
    bl_idname = "allset.ui_elements"
    bl_label = "UI Elements"
    bl_options = {'REGISTER'}

    action: EnumProperty(items=(('SHOW_ALL', "Show All UI Elements", ""),
                                ('RESTORE', "Restore UI Elements", "")), name="Action", options={'SKIP_SAVE'})

    def execute(self, context):
        left = leave_hide_all(context)
        if self.action == 'RESTORE':
            return {'FINISHED'}
        from .. import preferences
        prefs = preferences.get(context)
        for prop in ("show_status_line", "show_command_line", "show_help_line"):
            if not getattr(prefs, prop):
                setattr(prefs, prop, True)
        for area in timeline_areas(context):
            area.spaces.active.show_region_header = True
        if bpy.app.background or left:
            return {'FINISHED'}     # the layout comes back on the next redraw; the panels below need it
        from ..ui.shelf_strip import shelf_row_area, strip_area
        from ..ui.toolbox_layouts import toolbox_shown
        screen = context.screen
        if strip_area(screen) is None and shelf_row_area(screen) is None:
            bpy.ops.allset.shelf_strip_toggle()
        if not toolbox_shown(context.screen):
            bpy.ops.allset.toolbox_toggle()
        return {'FINISHED'}


classes = (ALLSET_OT_manipulators_display, ALLSET_OT_viewport_window, ALLSET_OT_range_slider_toggle,
           ALLSET_OT_ui_elements)
