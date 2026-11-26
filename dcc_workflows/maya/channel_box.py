# SPDX-License-Identifier: GPL-3.0-or-later
"""Y-up Channel Box: Maya-convention transform channels for the selected objects.

The channels are computed (get/set) properties: nothing extra is stored in the file.
Editing a value sets it on every selected object, like Maya.
Not yet: keying from the Channel Box (key the real Blender channels for now).
"""

import bpy
from math import radians

from . import axes


def _targets(obj):
    sel = [o for o in bpy.context.selected_objects if o != obj]
    return [obj] + sel


def _make_translate(i):
    def get(self):
        return axes.to_maya(self.location)[i]

    def set_(self, value):
        for o in _targets(self):
            v = axes.to_maya(o.location)
            v[i] = value
            o.location = axes.to_blender(v)
    return get, set_


def _make_rotate(i):
    def get(self):
        return axes.maya_rotation(self)[i]

    def set_(self, value):
        for o in _targets(self):
            r = axes.maya_rotation(o)
            r[i] = value
            axes.set_maya_rotation(o, r)
    return get, set_


def _make_scale(i):
    def get(self):
        return axes.maya_scale(self)[i]

    def set_(self, value):
        for o in _targets(self):
            s = axes.maya_scale(o)
            s[i] = value
            axes.set_maya_scale(o, s)
    return get, set_


def _vis_get(self):
    return not self.hide_get()


def _vis_set(self, value):
    for o in _targets(self):
        o.hide_set(not value)


CHANNELS = []  # (prop name, label)


def _define_props():
    props = {}
    for i, a in enumerate("XYZ"):
        g, s = _make_translate(i)
        props[f"dcc_maya_t{a.lower()}"] = (f"Translate {a}", bpy.props.FloatProperty(
            name=f"Translate {a}", get=g, set=s, subtype='DISTANCE', unit='LENGTH', options=set()))
    for i, a in enumerate("XYZ"):
        g, s = _make_rotate(i)
        props[f"dcc_maya_r{a.lower()}"] = (f"Rotate {a}", bpy.props.FloatProperty(
            name=f"Rotate {a}", get=g, set=s, subtype='ANGLE', unit='ROTATION', options=set()))
    for i, a in enumerate("XYZ"):
        g, s = _make_scale(i)
        props[f"dcc_maya_s{a.lower()}"] = (f"Scale {a}", bpy.props.FloatProperty(
            name=f"Scale {a}", get=g, set=s, options=set()))
    props["dcc_maya_visibility"] = ("Visibility", bpy.props.BoolProperty(
        name="Visibility", get=_vis_get, set=_vis_set, options=set()))
    return props


def draw_channel_box(layout, context):
    obj = context.active_object
    if obj is None:
        layout.label(text="Nothing selected")
        return

    col = layout.column(align=True)
    row = col.row(align=True)
    row.prop(obj, "name", text="")
    n_sel = len(context.selected_objects)
    if n_sel > 1:
        row.label(text=f"+{n_sel - 1}")

    flow = layout.column(align=True)
    flow.use_property_split = True
    flow.use_property_decorate = False
    for name, label in CHANNELS:
        if name == "dcc_maya_rx" or name == "dcc_maya_sx" or name == "dcc_maya_visibility":
            flow.separator(factor=0.5)
        flow.prop(obj, name, text=label)

    if obj.rotation_mode != axes.MAYA_XYZ_EQUIV:
        box = layout.box()
        box.label(text="Rotate order is not Maya xyz", icon='INFO')
        box.operator("dcc.maya_rotate_order", text="Use Maya Rotate Order")

    if obj.data is not None:
        layout.label(text="SHAPES")
        layout.prop(obj.data, "name", text="")

    if getattr(obj, "modifiers", None):
        layout.label(text="INPUTS")
        col = layout.column(align=True)
        for md in obj.modifiers:
            r = col.row(align=True)
            r.prop(md, "show_viewport", text="", emboss=False)
            r.label(text=md.name)


def _maya_mode(context):
    from ..prefs import current_mode
    return current_mode(context) == 'MAYA'


class DCC_OT_maya_rotate_order(bpy.types.Operator):
    """Switch the selected objects to Blender's 'XZY' Euler order, which matches Maya's default 'xyz' in Y-up, keeping their orientation"""
    bl_idname = "dcc.maya_rotate_order"
    bl_label = "Use Maya Rotate Order"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        for o in context.selected_objects or [context.active_object]:
            if o is None or o.rotation_mode == axes.MAYA_XYZ_EQUIV:
                continue
            rm = axes.object_rotation_matrix(o)
            o.rotation_mode = axes.MAYA_XYZ_EQUIV
            o.rotation_euler = rm.to_euler(axes.MAYA_XYZ_EQUIV)
        return {'FINISHED'}


class VIEW3D_PT_dcc_maya_channel_box(bpy.types.Panel):
    bl_label = "Channel Box"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Channel Box"

    @classmethod
    def poll(cls, context):
        return _maya_mode(context)

    def draw(self, context):
        draw_channel_box(self.layout, context)


class PROPERTIES_PT_dcc_maya_channel_box(bpy.types.Panel):
    bl_label = "Channel Box"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_context = "object"
    bl_order = 0

    @classmethod
    def poll(cls, context):
        return _maya_mode(context) and context.object is not None

    def draw(self, context):
        draw_channel_box(self.layout, context)


classes = (DCC_OT_maya_rotate_order, VIEW3D_PT_dcc_maya_channel_box, PROPERTIES_PT_dcc_maya_channel_box)


def _all_subclasses(cls):
    for sub in cls.__subclasses__():
        yield sub
        yield from _all_subclasses(sub)


def _move_channel_box_first():
    """Panels with equal bl_order show in registration order, and bl_order can't go below 0.
    Re-register the other Object-tab panels after ours so the Channel Box is on top."""
    others = []
    for c in _all_subclasses(bpy.types.Panel):
        if (c is not PROPERTIES_PT_dcc_maya_channel_box and c.is_registered
                and getattr(c, "bl_space_type", "") == 'PROPERTIES'
                and getattr(c, "bl_context", "") == "object" and c not in others):
            others.append(c)
    try:
        for c in reversed(others):
            bpy.utils.unregister_class(c)
    finally:
        # parents before children; sort is stable so Blender's own order is kept
        others.sort(key=lambda c: bool(getattr(c, "bl_parent_id", "")))
        for c in others:
            if not c.is_registered:
                bpy.utils.register_class(c)


def register():
    CHANNELS.clear()
    for name, (label, prop) in _define_props().items():
        setattr(bpy.types.Object, name, prop)
        CHANNELS.append((name, label))
    for c in classes:
        bpy.utils.register_class(c)
    try:
        _move_channel_box_first()
    except Exception as e:  # ordering is cosmetic; never block loading
        print(f"DCC Workflows: could not reorder Object panels: {e}")


def unregister():
    for c in reversed(classes):
        bpy.utils.unregister_class(c)
    for name, _label in CHANNELS:
        if hasattr(bpy.types.Object, name):
            delattr(bpy.types.Object, name)
    CHANNELS.clear()
