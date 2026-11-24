# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya light linking on Blender's light linking (Lighting/Shading > Make / Break Light / Shadow Links).

Maya: a light lights every object until a link is broken; Make Light Links puts an object back. Blender: a light
with no receiver (blocker) collection lights (shadows) everything; with one, only its Include entries, or (no Include
entries) everything but its Exclude entries. Blender's own Link to Light with Include would leave the light lighting
only that object; here Make removes the object's Exclude entry (or adds Include when the light already lights only
its Include list), and Break adds Exclude (or drops the Include entry) - Maya's result.
"""

import bpy

from .. import results


def collection(light, shadow, create=False):
    ll = getattr(light, "light_linking", None)
    if ll is None:
        return None
    coll = ll.blocker_collection if shadow else ll.receiver_collection
    if coll is None and create:
        coll = bpy.data.collections.new(f"{'Shadow' if shadow else 'Light'} Linking for {light.name}")
        if shadow:
            ll.blocker_collection = coll
        else:
            ll.receiver_collection = coll
    return coll


def _states(coll):
    """{object: link state} of a light linking collection."""
    return {o: child.light_linking.link_state for o, child in zip(coll.objects, coll.collection_objects)}


def is_linked(light, ob, shadow=False):
    coll = collection(light, shadow)
    if coll is None:
        return True
    states = _states(coll)
    if ob in states:
        return states[ob] == 'INCLUDE'
    return 'INCLUDE' not in states.values()


def _set_state(coll, ob, state):
    if ob not in coll.objects[:]:
        coll.objects.link(ob)
    for o, child in zip(coll.objects, coll.collection_objects):
        if o == ob:
            child.light_linking.link_state = state


def link(light, ob, make=True, shadow=False):
    """Maya's lightlink -make / -break of one light and one object."""
    if is_linked(light, ob, shadow) == make:
        return False
    coll = collection(light, shadow, create=not make)
    states = _states(coll)
    include_mode = 'INCLUDE' in states.values()
    if make:
        if include_mode:
            _set_state(coll, ob, 'INCLUDE')
        elif ob in states:
            coll.objects.unlink(ob)
    else:
        if include_mode and states.get(ob) == 'INCLUDE':
            coll.objects.unlink(ob)
        else:
            _set_state(coll, ob, 'EXCLUDE')
    return True


def geometry(context):
    return [o for o in context.view_layer.objects if o.type in ('MESH', 'CURVE', 'SURFACE', 'META', 'FONT',
                                                                   'CURVES', 'POINTCLOUD', 'VOLUME')]


def lights(context):
    return [o for o in context.view_layer.objects if o.type == 'LIGHT']


class ALLSET_OT_light_links(bpy.types.Operator):
    """Make or break light (shadow) links between the selected lights and the selected objects (Maya Lighting/
    Shading > Make / Break Light / Shadow Links)"""
    bl_idname = "allset.light_links"
    bl_label = "Make Light Links"
    bl_options = {'REGISTER', 'UNDO'}

    make: bpy.props.BoolProperty(name="Make", default=True)
    shadow: bpy.props.BoolProperty(name="Shadow", default=False)

    @classmethod
    def description(cls, context, props):
        return "%s %s links between the selected lights and objects" % (
            "Make" if props.make else "Break", "shadow" if props.shadow else "light")

    def execute(self, context):
        sel = list(context.selected_objects)
        ls = [o for o in sel if o.type == 'LIGHT']
        obs = [o for o in sel if o.type != 'LIGHT']
        if not ls or not obs:
            self.report({'WARNING'}, "Select lights and objects.")
            return {'CANCELLED'}
        n = sum(link(L, o, self.make, self.shadow) for L in ls for o in obs)
        results.result(self, f"{'Made' if self.make else 'Broke'} {n} {'shadow' if self.shadow else 'light'} "
                              f"link(s)")
        return {'FINISHED'}


class ALLSET_OT_light_linked_select(bpy.types.Operator):
    """Select the objects the selected lights light (shadow) (Maya Lighting/Shading > Select Objects Illuminated /
    Shadowed by Light)"""
    bl_idname = "allset.light_linked_select"
    bl_label = "Select Objects Illuminated by Light"
    bl_options = {'REGISTER', 'UNDO'}

    shadow: bpy.props.BoolProperty(name="Shadow", default=False)

    def execute(self, context):
        ls = [o for o in context.selected_objects if o.type == 'LIGHT']
        if not ls:
            self.report({'WARNING'}, "Select a light.")
            return {'CANCELLED'}
        obs = [o for o in geometry(context) if any(is_linked(L, o, self.shadow) for L in ls)]
        for o in context.selected_objects:
            o.select_set(False)
        for o in obs:
            o.select_set(True)
        context.view_layer.objects.active = obs[-1] if obs else None
        results.result(self, f"Selected {len(obs)} object(s)")
        return {'FINISHED'}


classes = (ALLSET_OT_light_links, ALLSET_OT_light_linked_select)
