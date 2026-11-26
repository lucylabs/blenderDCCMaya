# SPDX-License-Identifier: GPL-3.0-or-later
"""Operators of the uirest lane c (parity/ui): Maya window / editor / tool items the menus left greyed.

- ``allset.uirest_c_ik_handle_size``: Display > Animation > IK Handle Size... (Maya's IK Handle Display Scale window):
  the drawn size of every kit IK handle (``ikHandleN`` empties), kept on the scene for new handles too.
- ``allset.uirest_c_channel_control`` (+ ``_channel_state`` / ``_channel_lock``): Windows > General Editors > Channel
  Control: each channel of the selected node keyable, nonkeyable displayed or hidden, and locked, on the same flags the
  Channel Box reads (ui/cb_keys.py).
- ``allset.uirest_c_namespace_editor`` (+ ``_namespace_action``): Windows > General Editors > Namespace Editor over the
  kit namespaces (name prefixes, command_line/cmds_edit_ops.py).
- ``allset.uirest_c_selection_constraints``: Select > Use Constraints...: Blender's select-by-property commands in
  Maya's Polygon Selection Constraints sections, with the kit's Angle selection constraint.
- ``allset.uirest_c_paint_reduce_weights`` / ``_paint_transfer_weights`` / ``_paint_soft_body_weights``: Mesh Tools >
  Paint Reduce Weights / Paint Transfer Attributes, nParticles > Paint Soft Body Weights Tool: Weight Paint on the
  vertex group the Decimate / Data Transfer modifier or the Soft Body goal reads.
- ``allset.uirest_c_ncloth_paint_texture``: nCloth > Paint Texture Properties (the properties Blender's cloth has a
  per-vertex group for): painted as vertex weights, Blender's cloth reads no texture maps.
- ``allset.uirest_c_gpu_cache_refresh``: Cache > GPU Cache > Refresh All...: reload every Alembic cache file.
"""

import bpy
from bpy.props import BoolProperty, EnumProperty, FloatProperty, StringProperty

from .. import results

IK_SIZE = "allset_ik_handle_size"      # Scene: Maya ikHandleDisplayScale (default 1)


def ik_handle_size(scene):
    try:
        return float(scene.get(IK_SIZE, 1.0))
    except (TypeError, ValueError):
        return 1.0


def _redraw(context):
    wm = context.window_manager
    for win in (wm.windows if wm is not None else ()):
        for area in win.screen.areas:
            area.tag_redraw()


# --- Display > Animation > IK Handle Size... --------------------------------------------------------------------

class ALLSET_OT_uirest_c_ik_handle_size(bpy.types.Operator):
    """Maya Display > Animation > IK Handle Size: the display scale of every IK handle in the scene"""
    bl_idname = "allset.uirest_c_ik_handle_size"
    bl_label = "IK Handle Display Scale"
    bl_options = {'REGISTER', 'UNDO'}

    size: FloatProperty(name="IK Handle Size", default=1.0, min=0.01, max=100.0, soft_max=10.0)

    def invoke(self, context, event):
        self.size = ik_handle_size(context.scene)
        return context.window_manager.invoke_props_dialog(self, width=300, confirm_text="Close")

    def draw(self, context):
        self.layout.prop(self, "size")

    def execute(self, context):
        from . import units
        from .ik_handle import NODE_TYPE
        from .spline_twist import HANDLE as SPLINE_HANDLE
        scene = context.scene
        scene[IK_SIZE] = float(self.size)
        unit = units.maya_unit(scene)
        n = 0
        for ob in scene.objects:
            if ob.type == 'EMPTY' and (ob.get(NODE_TYPE) == "ikHandle" or SPLINE_HANDLE in ob):
                ob.empty_display_size = unit * self.size
                n += 1
        results.result(self, f"IK Handle Size {self.size:g}")
        return {'FINISHED'}


# --- Windows > General Editors > Channel Control ------------------------------------------------------------------

def _cc_node(context):
    """The node whose channels the editor shows: the active pose bone in Pose mode, else the active object."""
    ob = context.active_object
    if ob is not None and ob.mode == 'POSE' and context.active_pose_bone is not None:
        return context.active_pose_bone
    return ob


def _cc_keys(node):
    from ..ui import cb_keys
    keys = [c[0] for c in cb_keys.MAIN]
    if isinstance(node, bpy.types.Object):
        keys += [cb_keys.CUSTOM_PREFIX + k for k in cb_keys.custom_keys(node)]
    return keys


def channel_state(node, key):
    """'KEYABLE', 'DISPLAYED' (nonkeyable, shown in the Channel Box) or 'HIDDEN'."""
    from ..ui import cb_keys
    if cb_keys.is_hidden(node, key):
        return 'HIDDEN'
    return 'KEYABLE' if cb_keys.is_keyable(node, key) else 'DISPLAYED'


def set_channel_state(node, key, state):
    from ..ui import cb_keys
    hidden = [k for k in cb_keys._flag_list(node, cb_keys.HIDDEN_PROP) if k != key]
    nonkey = [k for k in cb_keys._flag_list(node, cb_keys.NONKEYABLE_PROP) if k != key]
    if state == 'HIDDEN':           # Maya: keyable off, channelBox off
        hidden.append(key)
        nonkey.append(key)
    elif state == 'DISPLAYED':      # Maya: keyable off, channelBox on
        nonkey.append(key)
    cb_keys._set_flag_list(node, cb_keys.HIDDEN_PROP, hidden)
    cb_keys._set_flag_list(node, cb_keys.NONKEYABLE_PROP, nonkey)


_STATES = (('KEYABLE', "Keyable", "Keyable: shown in the Channel Box and keyed by Set Key"),
           ('DISPLAYED', "Nonkeyable Displayed", "Shown in the Channel Box, not keyed"),
           ('HIDDEN', "Nonkeyable Hidden", "Not shown in the Channel Box, not keyed"))


class ALLSET_OT_uirest_c_channel_state(bpy.types.Operator):
    """Make the channel keyable, nonkeyable displayed or nonkeyable hidden (Maya Channel Control)"""
    bl_idname = "allset.uirest_c_channel_state"
    bl_label = "Channel State"
    bl_options = {'REGISTER', 'UNDO', 'INTERNAL'}

    key: StringProperty(options={'SKIP_SAVE'})
    state: EnumProperty(items=_STATES, name="State", options={'SKIP_SAVE'})

    def execute(self, context):
        node = _cc_node(context)
        if node is None or self.key not in _cc_keys(node):
            return {'CANCELLED'}
        set_channel_state(node, self.key, self.state)
        _redraw(context)
        return {'FINISHED'}


class ALLSET_OT_uirest_c_channel_lock(bpy.types.Operator):
    """Lock or unlock the channel (Maya Channel Control: Locked)"""
    bl_idname = "allset.uirest_c_channel_lock"
    bl_label = "Lock Channel"
    bl_options = {'REGISTER', 'UNDO', 'INTERNAL'}

    key: StringProperty(options={'SKIP_SAVE'})

    def execute(self, context):
        from ..ui import cb_keys
        node = _cc_node(context)
        if node is None or self.key not in _cc_keys(node):
            return {'CANCELLED'}
        if not cb_keys.set_locked(node, self.key, not cb_keys.is_locked(node, self.key)):
            return {'CANCELLED'}
        _redraw(context)
        return {'FINISHED'}


def _channel_label(key):
    from ..ui import cb_keys
    c = cb_keys.MAIN_BY_KEY.get(key)
    if c is not None:
        return c[1]
    return cb_keys.nice_name(key[len(cb_keys.CUSTOM_PREFIX):])


class ALLSET_PT_uirest_c_channel_control(bpy.types.Panel):
    """Maya Channel Control: the channels of the selected node, keyable / nonkeyable displayed / hidden, locked"""
    bl_idname = "ALLSET_PT_uirest_c_channel_control"
    bl_label = "Channel Control"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'WINDOW'
    bl_ui_units_x = 22

    def draw(self, context):
        from ..ui import cb_keys
        lay = self.layout
        lay.label(text=self.bl_label)
        node = _cc_node(context)
        if node is None:
            lay.label(text="There is nothing selected.")
            return
        lay.label(text=node.name, icon='BONE_DATA' if isinstance(node, bpy.types.PoseBone) else 'OBJECT_DATA')
        head = lay.row()
        head.label(text="Channel")
        for _id, name, _tip in _STATES:
            head.label(text=name)
        head.label(text="Locked")
        col = lay.column(align=True)
        for key in _cc_keys(node):
            row = col.row(align=True)
            row.label(text=_channel_label(key))
            cur = channel_state(node, key)
            for ident, name, _tip in _STATES:
                op = row.operator(ALLSET_OT_uirest_c_channel_state.bl_idname, text=name, depress=cur == ident)
                op.key, op.state = key, ident
            row.operator(ALLSET_OT_uirest_c_channel_lock.bl_idname, text="",
                         icon='LOCKED' if cb_keys.is_locked(node, key) else 'UNLOCKED').key = key


class ALLSET_OT_uirest_c_channel_control(bpy.types.Operator):
    """Maya Windows > General Editors > Channel Control: which channels of the selected node are keyable, shown or
    locked"""
    bl_idname = "allset.uirest_c_channel_control"
    bl_label = "Channel Control"

    def execute(self, context):
        if bpy.app.background:
            return {'FINISHED'}
        bpy.ops.wm.call_panel(name=ALLSET_PT_uirest_c_channel_control.bl_idname, keep_open=True)
        return {'FINISHED'}


# --- Windows > General Editors > Namespace Editor -----------------------------------------------------------------

_NS = {"pick": ""}          # the namespace picked in the editor ('' = the root)


def _ns():
    from ..command_line import cmds_shim  # noqa: F401  (loads the shim first: cmds_edit_ops imports from it)
    from ..command_line import cmds_edit_ops
    return cmds_edit_ops


def ns_members(ns):
    """Objects directly in namespace ``ns`` ('' = the root)."""
    out = []
    for o in bpy.data.objects:
        space, _sep, _short = o.name.rpartition(":")
        if space == ns:
            out.append(o)
    return out


def move_to_namespace(objs, ns):
    """Put ``objs`` into namespace ``ns`` ('' = the root) by their short names (Maya numbering on a clash)."""
    from ..command_line import cmds_shim
    for o in objs:
        short = o.name.rpartition(":")[2]
        cmds_shim.set_name(o, f"{ns}:{short}" if ns else short)


_NS_ACTIONS = (('PICK', "Pick", ""), ('NEW', "New", "Add a namespace under the picked one"),
               ('DELETE', "Delete", "Remove the picked namespace"),
               ('RENAME', "Rename", "Rename the picked namespace"),
               ('SELECT', "Select Contents", "Select the nodes in the picked namespace"),
               ('ADD', "Add Selected", "Move the selected nodes into the picked namespace"),
               ('CURRENT', "Set Current", "New nodes are made in the picked namespace"))
_NS_CONTENTS = (('EMPTY', "Only if empty", "Remove the namespace only when nothing is in it"),
                ('PARENT', "Move contents to parent", "Merge the namespace with its parent"),
                ('ROOT', "Move contents to root", "Merge the namespace with the root"),
                ('DELETE', "Delete contents", "Delete the nodes in the namespace"))


class ALLSET_OT_uirest_c_namespace_action(bpy.types.Operator):
    """A Namespace Editor button on the picked namespace"""
    bl_idname = "allset.uirest_c_namespace_action"
    bl_label = "Namespace"
    bl_options = {'REGISTER', 'UNDO', 'INTERNAL'}

    action: EnumProperty(items=_NS_ACTIONS, name="Action", options={'SKIP_SAVE'})
    namespace: StringProperty(name="Namespace", options={'SKIP_SAVE'})
    name: StringProperty(name="Name", options={'SKIP_SAVE'})
    contents: EnumProperty(items=_NS_CONTENTS, name="Contents", default='EMPTY', options={'SKIP_SAVE'})

    def invoke(self, context, event):
        if self.action in ('NEW', 'RENAME'):
            if self.action == 'RENAME':
                self.name = _NS["pick"].rpartition(":")[2]
            return context.window_manager.invoke_props_dialog(self, width=280)
        if self.action == 'DELETE' and _NS["pick"] and ns_members(_NS["pick"]):
            return context.window_manager.invoke_props_dialog(self, width=280)
        return self.execute(context)

    def draw(self, context):
        self.layout.prop(self, "contents" if self.action == 'DELETE' else "name")

    def execute(self, context):
        ns = _ns()
        pick = self.namespace if self.action == 'PICK' else (_NS["pick"] if _NS["pick"] in ns.namespaces() else "")
        try:
            if self.action == 'PICK':
                _NS["pick"] = pick
            elif self.action == 'NEW':
                name = self.name.strip().strip(":") or "namespace1"
                _NS["pick"] = ns.namespace(add=name, parent=":" + pick if pick else ":")
            elif self.action == 'DELETE':
                if not pick:
                    self.report({'WARNING'}, "The root namespace can't be removed")
                    return {'CANCELLED'}
                flags = {'PARENT': {"mnp": True}, 'ROOT': {"mnr": True}, 'DELETE': {"dnc": True}}.get(self.contents, {})
                ns.namespace(rm=":" + pick, **flags)
                _NS["pick"] = pick.rpartition(":")[0]
            elif self.action == 'RENAME':
                if not pick or not self.name.strip(":"):
                    return {'CANCELLED'}
                _NS["pick"] = ns.namespace(ren=(":" + pick, self.name.strip(":")))
            elif self.action == 'SELECT':
                obs = [o for o in ns_members(pick) if o.visible_get()]
                for o in context.selected_objects:
                    o.select_set(False)
                for o in obs:
                    o.select_set(True)
                if obs:
                    context.view_layer.objects.active = obs[0]
            elif self.action == 'ADD':
                obs = list(context.selected_objects)
                if not obs:
                    self.report({'WARNING'}, "Select the nodes to move into the namespace")
                    return {'CANCELLED'}
                move_to_namespace(obs, pick)
            elif self.action == 'CURRENT':
                ns.namespace(set=":" + pick if pick else ":")
        except RuntimeError as ex:
            self.report({'ERROR'}, str(ex))
            return {'CANCELLED'}
        _redraw(context)
        return {'FINISHED'}


class ALLSET_PT_uirest_c_namespace_editor(bpy.types.Panel):
    """Maya Namespace Editor: the scene's namespaces (kit: name prefixes), the current one marked"""
    bl_idname = "ALLSET_PT_uirest_c_namespace_editor"
    bl_label = "Namespace Editor"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'WINDOW'
    bl_ui_units_x = 18

    def draw(self, context):
        ns = _ns()
        lay = self.layout
        lay.label(text=self.bl_label)
        names = sorted(ns.namespaces())
        cur = ns.current()
        pick = _NS["pick"] if _NS["pick"] in names else ""
        col = lay.column(align=True)
        for n in [""] + names:
            row = col.row(align=True)
            depth = n.count(":") + (1 if n else 0)
            if depth:
                row.separator(factor=1.5 * depth)
            label = ":" if not n else n.rpartition(":")[2]
            label += f"  ({len(ns_members(n))})"
            op = row.operator(ALLSET_OT_uirest_c_namespace_action.bl_idname, text=label, depress=n == pick,
                              icon='RADIOBUT_ON' if n == cur else 'RADIOBUT_OFF')
            op.action, op.namespace = 'PICK', n
        lay.separator()
        grid = lay.grid_flow(columns=2, even_columns=True, align=True)
        for ident, name, _tip in _NS_ACTIONS[1:]:
            sub = grid.row(align=True)
            sub.enabled = bool(pick) or ident in ('NEW', 'SELECT', 'ADD', 'CURRENT')
            sub.operator(ALLSET_OT_uirest_c_namespace_action.bl_idname, text=name).action = ident


class ALLSET_OT_uirest_c_namespace_editor(bpy.types.Operator):
    """Maya Windows > General Editors > Namespace Editor: add, remove, rename and set namespaces (kit namespaces are
    name prefixes, "ns:name")"""
    bl_idname = "allset.uirest_c_namespace_editor"
    bl_label = "Namespace Editor"

    def execute(self, context):
        if bpy.app.background:
            return {'FINISHED'}
        bpy.ops.wm.call_panel(name=ALLSET_PT_uirest_c_namespace_editor.bl_idname, keep_open=True)
        return {'FINISHED'}


# --- Select > Use Constraints... ------------------------------------------------------------------------------------

class ALLSET_PT_uirest_c_selection_constraints(bpy.types.Panel):
    """Maya Polygon Selection Constraints: Blender's select-by-property commands in Maya's sections"""
    bl_idname = "ALLSET_PT_uirest_c_selection_constraints"
    bl_label = "Polygon Selection Constraints"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'WINDOW'
    bl_ui_units_x = 16

    def draw(self, context):
        lay = self.layout
        lay.label(text=self.bl_label)
        if context.mode != 'EDIT_MESH':
            lay.label(text="Select polygon components (Edit Mode) first", icon='INFO')
        box = lay.box()
        box.label(text="Properties")
        col = box.column(align=True)
        op = col.operator("mesh.select_non_manifold", text="On Border")
        op.use_wire = op.use_multi_face = op.use_non_contiguous = op.use_verts = False
        op.use_boundary = True
        op = col.operator("mesh.select_non_manifold", text="Nonmanifold")
        op.use_boundary = False
        box = lay.box()
        box.label(text="Topology")
        col = box.column(align=True)
        for text, number, kind in (("Triangles", 3, 'EQUAL'), ("Quads", 4, 'EQUAL'), ("N-sided", 4, 'GREATER')):
            op = col.operator("mesh.select_face_by_sides", text=text)
            op.number, op.type = number, kind
        box = lay.box()
        box.label(text="Geometry")
        col = box.column(align=True)
        col.operator("mesh.edges_select_sharp", text="Hard edges (by angle)")
        col.operator("mesh.select_random", text="Random")
        box = lay.box()
        box.label(text="Angle")
        wm = context.window_manager
        row = box.row(align=True)
        if hasattr(wm, "allset_sel_constraint"):
            row.prop(wm, "allset_sel_constraint", text="Constrain")
            sub = row.row(align=True)
            sub.enabled = wm.allset_sel_constraint == 'ANGLE'
            sub.prop(wm, "allset_sel_constraint_angle", text="")


class ALLSET_OT_uirest_c_selection_constraints(bpy.types.Operator):
    """Maya Select > Use Constraints: select polygon components by property (border, nonmanifold, sides, hard edges,
    random) and the kit's Angle selection constraint"""
    bl_idname = "allset.uirest_c_selection_constraints"
    bl_label = "Polygon Selection Constraints"

    def execute(self, context):
        if bpy.app.background:
            return {'FINISHED'}
        bpy.ops.wm.call_panel(name=ALLSET_PT_uirest_c_selection_constraints.bl_idname, keep_open=True)
        return {'FINISHED'}


# --- paint the vertex group a modifier / soft body reads ---------------------------------------------------------

def paint_group(context, ob, name, fill):
    """Weight Paint on vertex group ``name`` of ``ob`` (made with weight ``fill`` on every vertex when missing)."""
    vg = ob.vertex_groups.get(name)
    if vg is None:
        if context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        vg = ob.vertex_groups.new(name=name)
        vg.add(range(len(ob.data.vertices)), fill, 'REPLACE')
    ob.vertex_groups.active_index = vg.index
    for o in context.selected_objects:
        if o is not ob:
            o.select_set(False)
    ob.select_set(True)
    context.view_layer.objects.active = ob
    if ob.mode != 'WEIGHT_PAINT':
        bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
    return vg


class _PaintModifierWeights:
    bl_options = {'REGISTER', 'UNDO'}
    # the option box: the tool and its Tool Settings, like Maya's (marking/modal._call passes option_box=True)
    option_box: BoolProperty(options={'SKIP_SAVE', 'HIDDEN'})
    MOD = ""            # modifier type
    WHAT = ""           # Maya node in the warning
    SUFFIX = "Weights"

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        return ob is not None and ob.type == 'MESH'

    def modifier(self, ob):
        return next((m for m in reversed(ob.modifiers) if m.type == self.MOD), None)

    def fill(self, md):
        return 1.0

    def slot(self, md):
        return md, "vertex_group"

    def execute(self, context):
        ob = context.active_object
        md = self.modifier(ob)
        if md is None:
            self.report({'WARNING'}, f"{ob.name} has no {self.WHAT}")
            return {'CANCELLED'}
        owner, prop = self.slot(md)
        name = getattr(owner, prop) or f"{md.name}{self.SUFFIX}"
        paint_group(context, ob, name, self.fill(md))
        setattr(owner, prop, name)
        if self.option_box and not bpy.app.background:
            bpy.ops.allset.editor_toggle(editor='TOOL_SETTINGS', show=True)
        results.result(self, f"Paint {name} on {ob.name}")
        return {'FINISHED'}


class ALLSET_OT_uirest_c_paint_reduce_weights(_PaintModifierWeights, bpy.types.Operator):
    """Maya Mesh Tools > Paint Reduce Weights: paint where the Reduce (Decimate modifier, Collapse) removes polygons:
    its vertex group, in Weight Paint mode"""
    bl_idname = "allset.uirest_c_paint_reduce_weights"
    bl_label = "Paint Reduce Weights Tool"
    MOD = 'DECIMATE'
    WHAT = "Reduce (Decimate modifier): Mesh > Reduce first"

    def execute(self, context):
        res = super().execute(context)
        md = self.modifier(context.active_object)
        if md is not None and md.decimate_type != 'COLLAPSE':
            md.decimate_type = 'COLLAPSE'        # Blender reads the vertex group in Collapse only
        return res


class ALLSET_OT_uirest_c_paint_transfer_weights(_PaintModifierWeights, bpy.types.Operator):
    """Maya Mesh Tools > Paint Transfer Attributes: paint how much of the attributes are transferred (the Data
    Transfer modifier's vertex group, in Weight Paint mode)"""
    bl_idname = "allset.uirest_c_paint_transfer_weights"
    bl_label = "Paint Attributes Tool"
    MOD = 'DATA_TRANSFER'
    WHAT = "Transfer Attributes (Data Transfer modifier): Mesh > Transfer Attributes first"


class ALLSET_OT_uirest_c_paint_soft_body_weights(_PaintModifierWeights, bpy.types.Operator):
    """Maya nParticles > Paint Soft Body Weights Tool: paint the soft body's goal weights (Blender's Soft Body Goal
    vertex group, in Weight Paint mode)"""
    bl_idname = "allset.uirest_c_paint_soft_body_weights"
    bl_label = "Paint Attributes Tool"
    MOD = 'SOFT_BODY'
    WHAT = "soft body: nParticles > Soft Body first"
    SUFFIX = "Goal"

    def slot(self, md):
        return md.settings, "vertex_group_goal"

    def fill(self, md):
        # the goal the soft body has now (Goal Default) as a weight between Goal Min and Max: nothing moves at first
        s = md.settings
        span = s.goal_max - s.goal_min
        return min(1.0, max(0.0, (s.goal_default - s.goal_min) / span)) if span > 1e-6 else 1.0

    def execute(self, context):
        res = super().execute(context)
        md = self.modifier(context.active_object)
        if md is not None:
            md.settings.use_goal = True
        return res


# --- nCloth > Paint Texture Properties ------------------------------------------------------------------------------

class ALLSET_OT_uirest_c_ncloth_paint_texture(bpy.types.Operator):
    """Maya nCloth > Paint Texture Properties: Blender's cloth reads no texture maps, so the property is painted per
    vertex (the cloth's vertex group for it, Weight Paint mode)"""
    bl_idname = "allset.uirest_c_ncloth_paint_texture"
    bl_label = "Paint Texture Property"
    bl_options = {'REGISTER', 'UNDO'}

    attr: StringProperty(options={'SKIP_SAVE', 'HIDDEN'})

    @classmethod
    def poll(cls, context):
        return bpy.ops.allset.ncloth_paint_vertex.poll()

    def execute(self, context):
        if bpy.ops.allset.ncloth_paint_vertex(attr=self.attr) != {'FINISHED'}:
            return {'CANCELLED'}
        ob = context.active_object
        group = ob.vertex_groups.active.name if ob is not None and ob.vertex_groups.active else ""
        results.result(self, f"Paint {group} on {ob.name} (Blender's cloth reads vertex weights, not textures)")
        return {'FINISHED'}


# --- Cache > GPU Cache > Refresh All... -----------------------------------------------------------------------------

class ALLSET_OT_uirest_c_gpu_cache_refresh(bpy.types.Operator):
    """Maya Cache > GPU Cache > Refresh All: read every imported Alembic cache file again from disk"""
    bl_idname = "allset.uirest_c_gpu_cache_refresh"
    bl_label = "Refresh All GPU Caches"
    bl_options = {'REGISTER'}

    def execute(self, context):
        n = 0
        for cf in bpy.data.cache_files:
            with context.temp_override(edit_cachefile=cf):
                if bpy.ops.cachefile.reload() == {'FINISHED'}:
                    n += 1
        results.result(self, f"Refreshed {n} cache file(s)")
        return {'FINISHED'}


classes = (ALLSET_OT_uirest_c_ik_handle_size, ALLSET_OT_uirest_c_channel_state, ALLSET_OT_uirest_c_channel_lock,
           ALLSET_PT_uirest_c_channel_control, ALLSET_OT_uirest_c_channel_control,
           ALLSET_OT_uirest_c_namespace_action, ALLSET_PT_uirest_c_namespace_editor,
           ALLSET_OT_uirest_c_namespace_editor, ALLSET_PT_uirest_c_selection_constraints,
           ALLSET_OT_uirest_c_selection_constraints, ALLSET_OT_uirest_c_paint_reduce_weights,
           ALLSET_OT_uirest_c_paint_transfer_weights, ALLSET_OT_uirest_c_paint_soft_body_weights,
           ALLSET_OT_uirest_c_ncloth_paint_texture, ALLSET_OT_uirest_c_gpu_cache_refresh)
