# SPDX-License-Identifier: GPL-3.0-or-later
"""Operators of the uirest lane e (parity/ui editor menus, GUI Maya 2027.3 recordings).

- ``allset.uirest_e_bookmark``: Graph Editor List > Bookmarks > Bookmark Current Objects / Bookmark Selected Curves.
  The menu item makes the bookmark set at once (Bookmark, Bookmark1 ..., operators/graph_bookmarks); its option box
  asks for the name first, like Maya's "Create Bookmark" prompt ("Bookmark name:").
- ``allset.uirest_e_rename_tab``: Script Editor Tabs > Rename Tab: Maya's "Rename Tab" prompt ("New Tab Name:")
  renames the text the tab (Text Editor) shows.
- ``allset.uirest_e_props`` registers the window values that live outside the saved option values (the Change Curve
  Color window's colour swatch).
"""

import bpy
from bpy.props import BoolProperty, EnumProperty, FloatVectorProperty, StringProperty


class ALLSET_OT_uirest_e_bookmark(bpy.types.Operator):
    """Keep the Graph Editor's listed objects (or selected curves) as a bookmark set; the option box asks its name"""
    bl_idname = "allset.uirest_e_bookmark"
    bl_label = "Create Bookmark"
    bl_options = {'REGISTER', 'UNDO'}

    action: EnumProperty(items=(('OBJECTS', "Bookmark Current Objects", ""),
                                ('CURVES', "Bookmark Selected Curves", "")), default='OBJECTS',
                         options={'SKIP_SAVE', 'HIDDEN'})
    name: StringProperty(name="Bookmark name:", options={'SKIP_SAVE'})
    option_box: BoolProperty(options={'SKIP_SAVE', 'HIDDEN'})

    @classmethod
    def poll(cls, context):
        from . import graph_bookmarks
        return graph_bookmarks._space(context) is not None

    def invoke(self, context, event):
        from . import graph_bookmarks
        if not self.option_box:
            return self.execute(context)
        self.name = graph_bookmarks.next_name()
        return context.window_manager.invoke_props_dialog(self, title="Create Bookmark", confirm_text="OK")

    def draw(self, context):
        self.layout.prop(self, "name")

    def execute(self, context):
        from . import graph_bookmarks, sets
        from ..ui import editor_chrome
        space = graph_bookmarks._space(context)
        name = self.name.strip() or graph_bookmarks.next_name()
        if self.action == 'OBJECTS':
            obs = graph_bookmarks.current_objects(context, space)
            if not obs:
                self.report({'WARNING'}, "Select objects to bookmark")
                return {'CANCELLED'}
            sets.create(name, obs, text=graph_bookmarks.TEXT)
        else:
            curves = graph_bookmarks.selected_curves(context)
            if not curves:
                self.report({'WARNING'}, "Select curves to bookmark")
                return {'CANCELLED'}
            names = list(dict.fromkeys(c[0] for c in curves))
            coll = sets.create(name, [context.scene.objects[n] for n in names], text=graph_bookmarks.TEXT)
            coll[graph_bookmarks.CURVES] = [f"{o}\t{p}\t{i}" for o, p, i in curves]
        editor_chrome._redraw_editors(context)
        return {'FINISHED'}


def _script_text(context):
    """The text a Script Editor tab shows: the Text Editor's under the pointer, else the first one showing a text."""
    space = getattr(context, "space_data", None)
    if space is not None and space.type == 'TEXT_EDITOR' and space.text is not None:
        return space.text
    screen = getattr(context, "screen", None)
    for area in screen.areas if screen else ():
        if area.type == 'TEXT_EDITOR' and area.spaces.active.text is not None:
            return area.spaces.active.text
    return None


class ALLSET_OT_uirest_e_rename_tab(bpy.types.Operator):
    """Rename the current Script Editor tab (Blender: the text it shows), Maya Script Editor Tabs > Rename Tab"""
    bl_idname = "allset.uirest_e_rename_tab"
    bl_label = "Rename Tab"
    bl_options = {'REGISTER', 'UNDO'}

    name: StringProperty(name="New Tab Name:", options={'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return _script_text(context) is not None

    def invoke(self, context, event):
        self.name = _script_text(context).name
        return context.window_manager.invoke_props_dialog(self, title="Rename Tab", confirm_text="OK")

    def draw(self, context):
        self.layout.prop(self, "name")

    def execute(self, context):
        text = _script_text(context)
        name = self.name.strip()
        if text is None or not name:
            return {'CANCELLED'}
        text.name = name
        return {'FINISHED'}


class ALLSET_OT_uirest_e_props(bpy.types.Operator):
    """Registers the uirest lane e window values (never run)"""
    bl_idname = "allset.uirest_e_props"
    bl_label = "Editor Window Values"
    bl_options = {'INTERNAL'}

    @classmethod
    def register(cls):
        bpy.types.WindowManager.allset_e_curve_color = FloatVectorProperty(
            name="Color", subtype='COLOR', size=3, min=0.0, max=1.0, default=(1.0, 1.0, 1.0),
            description="The colour Change Curve Color gives the selected curves")

    @classmethod
    def unregister(cls):
        del bpy.types.WindowManager.allset_e_curve_color

    @classmethod
    def poll(cls, context):
        return False

    def execute(self, context):
        return {'CANCELLED'}


classes = (ALLSET_OT_uirest_e_bookmark, ALLSET_OT_uirest_e_rename_tab, ALLSET_OT_uirest_e_props)
