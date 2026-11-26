# SPDX-License-Identifier: GPL-3.0-or-later
"""MASH menu items and windows (operators/mash_nodes.py does the networks).

- MASH > Create MASH Network (option box: name, geometry type, distribution type), MASH Editor (the networks and
  their node chains: pick a node, add a node, delete a node or a network), Utilities > Switch MASH Geometry Type
  and Create Mesh from MASH Points.
- The 3D View sidebar's MASH tab: the picked network's node chain and the picked node's attributes (Maya's MASH
  Editor beside its Attribute Editor). Editing a value re-runs the network.
"""

import bpy
from bpy.props import BoolProperty, EnumProperty, StringProperty

from . import mash_nodes as mn

# node types the MASH Editor's Add Node list offers (Maya's MASH Editor node list, the kit's evaluated ones first)
ADD_TYPES = [(t, t[5:], "") for t in ("MASH_Offset", "MASH_Transform", "MASH_Signal", "MASH_Random", "MASH_Color",
                                       "MASH_Id", "MASH_Time", "MASH_Visibility", "MASH_Delay", "MASH_Strength",
                                       "MASH_Replicator", "MASH_Orient", "MASH_Symmetry", "MASH_Curve",
                                       "MASH_Influence", "MASH_Python")]
# the attributes the sidebar shows per node type (Maya's Attribute Editor main section)
MAIN_ATTRS = {
    "MASH_Distribute": ("arrangement", "pointCount", "amplitudeX", "amplitudeY", "amplitudeZ",
                        "centerLinearDistribution", "rotateX", "rotateY", "rotateZ", "scaleX", "scaleY", "scaleZ",
                        "radialRadius", "radialAngle", "gridx", "gridy", "gridz", "gridAmplitudeX", "gridAmplitudeY",
                        "gridAmplitudeZ", "meshType", "voxelDensity", "calcRotation", "seed"),
    "MASH_Offset": ("offsetType", "positionOffsetX", "positionOffsetY", "positionOffsetZ", "rotateOffsetX",
                    "rotateOffsetY", "rotateOffsetZ", "scaleOffset0", "scaleOffset1", "scaleOffset2"),
    "MASH_Transform": ("positionAmount0", "positionAmount1", "positionAmount2", "rotationAmount0", "rotationAmount1",
                       "rotationAmount2", "scaleAmount0", "scaleAmount1", "scaleAmount2"),
    "MASH_Signal": ("signalType", "positionX", "positionY", "positionZ", "rotationX", "rotationY", "rotationZ",
                    "scaleX", "scaleY", "scaleZ", "uniformScale", "timeScale", "signalScale", "enableStep",
                    "stepAmount", "trigonometryModeX", "trigonometryModeY", "trigonometryModeZ"),
    "MASH_Random": ("positionX", "positionY", "positionZ", "rotationX", "rotationY", "rotationZ", "scaleX", "scaleY",
                    "scaleZ", "uniformRandom", "randomSeed"),
    "MASH_Color": ("colorR", "colorG", "colorB", "colorSetName"),
    "MASH_Id": ("idtype", "numObjects", "fixed"),
    "MASH_Time": ("timeOffset",),
    "MASH_Visibility": ("reverse",),
    "MASH_Delay": ("timeStep", "offset", "enablePosition", "enableRotation", "enableScale"),
    "MASH_Strength": ("positionStrength0", "positionStrength1", "positionStrength2", "rotationStrength0",
                      "rotationStrength1", "rotationStrength2", "scaleStrength0", "scaleStrength1", "scaleStrength2"),
    "MASH_Replicator": ("replicants", "offsetPositionX", "offsetPositionY", "offsetPositionZ", "rotatePointsX",
                        "rotatePointsY", "rotatePointsZ", "scalePointsX", "scalePointsY", "scalePointsZ"),
    "MASH_Orient": ("orientMode", "targetInput0", "targetInput1", "targetInput2", "upVector0", "upVector1",
                    "upVector2"),
}
_UI = {"node": ""}      # the node the sidebar shows (UI state only)

MSG_NOTHING = "Select one or more objects to create a MASH network from."
MSG_NO_NETWORK = "Select a MASH network (its waiter, a node or its Repro / Instancer object)."


def picked_network(context):
    """The network of the picked MASH node or output object, else None."""
    from ..command_line import cmds_nodes
    for n in cmds_nodes.extra_selection():
        f = mn.find(n)
        if f is not None:
            return f[0].name
    for ob in context.selected_objects:
        w = ob.get(mn.OUTPUT_PROP)
        if w and mn.waiter_object(w) is not None:
            return w
    return None


def touch_attrs(node):
    """Give ``node``'s main attributes a stored value on its waiter, so the sidebar can draw them as fields."""
    f = mn.find(node)
    if f is None or f[1] != "node":
        return
    ob, _kind, nd = f
    for a in MAIN_ATTRS.get(nd["type"], ()):
        key = mn._key(node, a)
        if key not in ob.keys():
            v = mn.default(nd["type"], a)
            if v is not None and not isinstance(v, list):
                ob[key] = v


class ALLSET_OT_mash_create_network(bpy.types.Operator):
    """Create a MASH network for the selected objects (Repro mesh or Instancer, built on Geometry Nodes)"""
    bl_idname = "allset.mash_create_network"
    bl_label = "Create MASH Network"
    bl_options = {'REGISTER', 'UNDO'}

    network_name: StringProperty(name="Name", default="MASH Network")
    geometry: EnumProperty(name="Geometry Type", items=(('Repro', "Repro", ""), ('Instancer', "Instancer", "")),
                           default='Repro')
    distribution: EnumProperty(name="Distribution Type",
                               items=(('1', "Linear", ""), ('2', "Radial", ""), ('3', "Spherical", ""),
                                      ('6', "Grid", ""), ('7', "Initial State", ""), ('9', "Volume", "")),
                               default='1')
    option_box: BoolProperty(options={'SKIP_SAVE', 'HIDDEN'})

    def invoke(self, context, event):
        if self.option_box:
            return context.window_manager.invoke_props_dialog(self, confirm_text="Create")
        return self.execute(context)

    def execute(self, context):
        objs = [o.name for o in context.selected_objects if o.type in ('MESH', 'EMPTY', 'CURVE', 'SURFACE', 'FONT')]
        if not objs:
            self.report({'WARNING'}, MSG_NOTHING)
            return {'CANCELLED'}
        if bpy.context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        w = mn.create_network(objs, name=self.network_name, geometry=self.geometry,
                              style=int(self.distribution) if self.distribution != '1' else 0)
        for nd in mn.network(w)["nodes"]:
            touch_attrs(nd["name"])
        mn.select_mash([w])
        _UI["node"] = mn.network(w)["nodes"][0]["name"]
        return {'FINISHED'}


class ALLSET_OT_mash_add_node(bpy.types.Operator):
    """Add a MASH node to the picked network (MASH Editor > Add Node)"""
    bl_idname = "allset.mash_add_node"
    bl_label = "Add MASH Node"
    bl_options = {'REGISTER', 'UNDO'}

    node_type: EnumProperty(name="Node", items=ADD_TYPES)
    network: StringProperty(options={'SKIP_SAVE', 'HIDDEN'})

    def execute(self, context):
        w = self.network or picked_network(context)
        if not w or mn.waiter_object(w) is None:
            self.report({'WARNING'}, MSG_NO_NETWORK)
            return {'CANCELLED'}
        name = mn.add_node(w, self.node_type)
        touch_attrs(name)
        mn.select_mash([name])
        _UI["node"] = name
        return {'FINISHED'}


class ALLSET_OT_mash_pick_node(bpy.types.Operator):
    """Pick this MASH node (its attributes show in the MASH tab)"""
    bl_idname = "allset.mash_pick_node"
    bl_label = "Pick MASH Node"
    bl_options = {'REGISTER', 'UNDO'}

    node: StringProperty()

    def execute(self, context):
        if mn.find(self.node) is None:
            return {'CANCELLED'}
        touch_attrs(self.node)
        mn.select_mash([self.node])
        _UI["node"] = self.node
        return {'FINISHED'}


class ALLSET_OT_mash_delete(bpy.types.Operator):
    """Delete a MASH node from its network (the waiter: the whole network)"""
    bl_idname = "allset.mash_delete"
    bl_label = "Delete MASH Node"
    bl_options = {'REGISTER', 'UNDO'}

    node: StringProperty()

    def execute(self, context):
        f = mn.find(self.node)
        if f is None:
            return {'CANCELLED'}
        ob, kind, nd = f
        if kind == "waiter":
            mn.delete_network(ob.name)
        elif kind == "node" and nd["type"] != "MASH_Distribute":
            mn.remove_node(self.node)
        else:
            return {'CANCELLED'}
        _UI["node"] = ""
        return {'FINISHED'}


class ALLSET_OT_mash_switch_geometry(bpy.types.Operator):
    """Switch the picked MASH network between a Repro mesh and an Instancer"""
    bl_idname = "allset.mash_switch_geometry"
    bl_label = "Switch MASH Geometry Type"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        w = picked_network(context)
        if w is None:
            self.report({'WARNING'}, MSG_NO_NETWORK)
            return {'CANCELLED'}
        mn.switch_geometry(w)
        return {'FINISHED'}


class ALLSET_OT_mash_mesh_from_points(bpy.types.Operator):
    """Create a mesh with one vertex per visible point of the picked MASH network"""
    bl_idname = "allset.mash_mesh_from_points"
    bl_label = "Create Mesh from MASH Points"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        w = picked_network(context)
        if w is None:
            self.report({'WARNING'}, MSG_NO_NETWORK)
            return {'CANCELLED'}
        name = mn.mesh_from_points(w)
        from ..command_line import cmds_shim
        cmds_shim._select_only([bpy.data.objects[name]])
        return {'FINISHED'}


def draw_networks(layout, context):
    """The MASH Editor's tree: each network, its output and its node chain (newest at the bottom)."""
    obs = mn.waiter_objects()
    if not obs:
        layout.label(text="No MASH networks in the scene.")
        return
    for ob in obs:
        net = mn.network(ob)
        box = layout.box()
        row = box.row(align=True)
        row.operator("allset.mash_pick_node", text=ob.name, icon='NODETREE', emboss=False).node = ob.name
        row.label(text=net["output"])
        row.operator("allset.mash_delete", text="", icon='X').node = ob.name
        col = box.column(align=True)
        for nd in net["nodes"]:
            r = col.row(align=True)
            on = nd["name"] == _UI["node"]
            r.operator("allset.mash_pick_node", text=nd["name"], depress=on,
                       icon='DOT' if nd["type"] in mn.EVALUATED else 'ERROR').node = nd["name"]
            if nd["type"] != "MASH_Distribute":
                r.operator("allset.mash_delete", text="", icon='TRASH').node = nd["name"]
        op = box.operator_menu_enum("allset.mash_add_node", "node_type", text="Add Node", icon='ADD')
        op.network = ob.name


def draw_attributes(layout, node):
    f = mn.find(node)
    if f is None:
        return
    ob, kind, nd = f
    layout.label(text="%s (%s)" % (node, nd["type"]))
    if nd["type"] not in mn.EVALUATED:
        layout.label(text="Not evaluated by the kit yet: the points pass through.", icon='INFO')
    col = layout.column(align=True)
    for a in MAIN_ATTRS.get(nd["type"], ()):
        key = mn._key(node, a)
        if key in ob.keys():
            col.prop(ob, '["%s"]' % key, text=a)


class ALLSET_OT_mash_editor(bpy.types.Operator):
    """MASH Editor: the scene's MASH networks and their nodes"""
    bl_idname = "allset.mash_editor"
    bl_label = "MASH Editor"
    bl_options = {'REGISTER'}

    def invoke(self, context, event):
        return context.window_manager.invoke_popup(self, width=420)

    def draw(self, context):
        self.layout.label(text="MASH Editor")
        draw_networks(self.layout, context)
        if _UI["node"]:
            draw_attributes(self.layout.box(), _UI["node"])

    def execute(self, context):
        return {'FINISHED'}


class ALLSET_PT_mash(bpy.types.Panel):
    """Sidebar MASH tab: networks, node chain and the picked node's attributes"""
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "MASH"
    bl_label = "MASH"

    @classmethod
    def poll(cls, context):
        return bool(mn.waiter_objects())

    def draw(self, context):
        draw_networks(self.layout, context)
        if _UI["node"]:
            draw_attributes(self.layout.box(), _UI["node"])


classes = (ALLSET_OT_mash_create_network, ALLSET_OT_mash_add_node, ALLSET_OT_mash_pick_node, ALLSET_OT_mash_delete,
           ALLSET_OT_mash_switch_geometry, ALLSET_OT_mash_mesh_from_points, ALLSET_OT_mash_editor,
           ALLSET_PT_mash)
