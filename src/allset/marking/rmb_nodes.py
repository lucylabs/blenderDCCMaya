# SPDX-License-Identifier: GPL-3.0-or-later
"""RMB list DG Traversal / Inputs / Outputs.

Maya fills these submenus from the dependency graph when they open (Maya
RMB marking menu). The kit's graph is what the Channel Box INPUTS and the Attribute Editor tabs already
show: the last kit extrusion (polyExtrudeFace1), the modifiers (Maya deformers / poly nodes), the primitive's creation
node (polyCube1), the constraints; the shape (mesh data) and its shading groups. ``nodes(ob)`` turns them into the
bpy-free data ``marking/menus.with_nodes`` builds the submenus from.

- An Inputs / Outputs node = Maya ``cmds.select(node, add=True)``: the object stays selected, the Channel Box opens the
  node under INPUTS and the Attribute Editor tab follows; its option box = the
  Attribute Editor on that node.
- Enable / Disable All = Maya ``nodeState`` 0 / 2 (has no effect): the modifiers' viewport + render switches, the
  constraints' enabled flag. Blender has no switch for the kit's extrusion / creation node: those are left alone.
- Outputs of an object = the nodes of other objects that use it (Maya's lattice / handle / constraint target future:
  ffd1, bend1, the constraint node). A plain cube has none, like Maya.
"""

import bpy
from bpy.props import BoolProperty, EnumProperty, StringProperty

from .. import results


def _ae():
    from ..ui import attribute_editor
    return attribute_editor


def _cb():
    from ..ui import channel_box
    return channel_box


_READING = set()        # meshes whose sources are being listed (a loop of sources stops)


def input_nodes(ob):
    """[(Maya node name, Maya node type, owner object, AE tab key, Channel Box node key, struct)] in the Channel Box
    INPUTS order (newest first): extrusion, modifiers, creation node, constraints."""
    ae, cb = _ae(), _cb()
    out = []
    from ..operators import extrude_record, prim_history
    rec = ae.history_record(ob)
    stale = extrude_record.stale_record(ob) if rec is None else None
    chained = {n for n, _t in prim_history.chain(ob)}
    if rec is not None and rec.name not in chained:
        out.append((rec.name, rec.spec.node_type, ob, "H", cb.history_node(rec.name), None))
    elif stale is not None and stale.name not in chained:
        # a record a later edit left behind: still listed, read-only (Maya keeps polyBevel1)
        out.append((stale.name, stale.spec.node_type, ob, "HC:" + stale.name, cb.history_node(stale.name), None))
    mods = list(cb._inputs(ob))
    own = [m for m in mods if m.id_data is ob]
    # newest first like Maya's history: the object's own modifiers in reverse stack order, then the deformers it
    # drives (a lattice's / handle's INPUTS)
    from ..operators import deformers_205b, wire_deformer
    for md in own[::-1] + [m for m in mods if m.id_data is not ob]:
        if wire_deformer.extra_of(md):
            continue          # Wire > Add's influence: part of its wire node (Maya: one wire1 with two wires)
        owner = md.id_data
        try:
            name, mtype = ae.modifier_node(owner, md)
        except ValueError:
            name, mtype = md.name, md.type.lower()
        out.append((name, mtype, owner, "M:" + md.name, cb.mod_node(md), md))
        tweak = (owner.get(deformers_205b.MORPH_TWEAK, {}) or {}).get(md.name) if owner is ob else None
        if tweak:
            # Maya's tweak node under the first deformer of a mesh whose points were moved (Deform > Morph)
            out.append((tweak, "tweak", ob, "A:" + tweak, None, None))
    key = cb.blend_shape_key(ob)
    if key is not None:
        # shape keys are evaluated before every modifier: below them, above the creation node (Channel Box order)
        out.append((key.name, "blendShape", ob, "BS", cb.blend_shape_node(key), None))
    _owner, node, _live = prim_history.listed_node(ob)
    if node is not None:
        # the kit nodes made after the creation node, then the creation node (polyBevel1, polyCube1: #204); the
        # kit's live record at its place among them
        for name, ntype in prim_history.chain(ob):
            if rec is not None and name == rec.name:
                out.append((rec.name, rec.spec.node_type, ob, "H", cb.history_node(rec.name), None))
            else:
                out.append((name, ntype, ob, "HC:" + name, cb.history_node(name), None))
        out.append((node["name"], node["type"], ob, "CH", cb.history_node(node["name"]), None))
        for up in node.get(prim_history.UPSTREAM, ()):
            # a node over kept inputs that reads another object and nodes of its own (bevelPlus1: the curve's
            # makeNurbCircle1, then outerStyleCurve1)
            src = bpy.data.objects.get(up.get("source", "")) if up.get("source") else None
            if src is not None and src is not ob and src.name not in _READING:
                _READING.add(ob.name)
                try:
                    out.extend(e for e in input_nodes(src) if not e[3].startswith("C:"))
                finally:
                    _READING.discard(ob.name)
            elif up.get("name"):
                out.append((up["name"], up.get("type", ""), ob, "HC:" + up["name"], cb.history_node(up["name"]),
                            None))
    for con in cb.constraints(ob):
        out.append((cb.constraint_node_name(ob, con), cb.maya_constraint_type(con, con.type.lower()), ob,
                    "C:" + con.name, cb.con_node(ob, con), con))
    from ..operators import mesh_maya
    for src in mesh_maya.bool_inputs(ob):
        # a polyCBoolOp's inputs: their own history follows the node (polyCBoolOp1, polyCube1, polyCube2)
        out.extend(e for e in input_nodes(src) if not e[3].startswith("C:"))
    for src in prim_history.chain_sources(ob):
        # a noted node that read another mesh (transferAttributes1, polyTransfer1): its history is upstream too
        if src.name in _READING:
            continue
        names = {x[0] for x in out}
        _READING.add(ob.name)
        try:
            out.extend(e for e in input_nodes(src) if not e[3].startswith("C:") and e[0] not in names)
        finally:
            _READING.discard(ob.name)
    if key is not None:
        # Maya: a blendShape reads its live target shapes, so their history is upstream too (in-betweens, then the
        # full target, in target order)
        out.extend(_target_inputs(ob, key))
    # a wrap / proximity wrap / shrink wrap reads its driver mesh live: the driver's history is upstream too
    seen = {ob.name}
    # ... and so does each extra wrap influence (Wrap > Add Influence: wrap1Influence2, not listed itself)
    extra = [m for m in getattr(ob, "modifiers", ()) if m not in own and m.type == 'NODES'
             and m.name.rstrip("0123456789").endswith("Influence")]
    for md in own + extra:
        src = getattr(md, "target", None) if md.type in ('SURFACE_DEFORM', 'SHRINKWRAP') else None
        if md.type == 'NODES':
            from ..operators import maya_deform_nodes
            src = maya_deform_nodes.target_of(md) if maya_deform_nodes.kind_of(md) in ("shrinkWrap", "wrap") \
                else None
            if src is None and deformers_205b.is_morph(md):
                src = deformers_205b.get(md, "Target")          # Deform > Morph reads its target live
        srcs = [src]
        if md.type == 'NODES' and maya_deform_nodes.kind_of(md) == "shrinkWrap":
            # one shrinkWrap node on several surfaces (Add Surfaces) reads them all, then the target and the inner
            # object (Maya: shrinkWrap1, polyPlane1, polyCube1, polySphere1)
            srcs = [o for o in bpy.context.scene.objects if o is not ob and any(
                m.name == md.name and maya_deform_nodes.kind_of(m) == "shrinkWrap"
                for m in getattr(o, "modifiers", ()))] + [src, maya_deform_nodes.inner_of(md)]
        for src in srcs:
            if src is None or src.type != 'MESH' or src.name in seen or src.name in _READING:
                continue
            seen.add(src.name)
            _READING.add(ob.name)
            try:
                out.extend(e for e in input_nodes(src) if not e[3].startswith("C:") and e[3] != "BS"
                           and e[0] not in {x[0] for x in out})
            finally:
                _READING.discard(ob.name)
    return out


def history_nodes(ob):
    """Maya ``listHistory`` of ``ob``: the Channel Box INPUTS (``input_nodes``) plus the upstream nodes the Channel
    Box doesn't list - the animCurveTU nodes keying a blendShape's weights (``faceShapes_smile``, target order) and a
    menu-made jiggle's ``time1`` / ``jiggle1Cache`` (diskCache), the animCurveTU nodes of Set Keyframe for Vertex
    Color (``color_sets_maya.key_curve_names``)."""
    out = list(input_nodes(ob))
    names = {e[0] for e in out}

    def add(name, ntype, key):
        if name not in names:
            names.add(name)
            out.append((name, ntype, ob, key, None, None))
    key = _cb().blend_shape_key(ob)
    if key is not None:
        from .. import compat
        keyed = {fc.data_path for fc in compat.id_fcurves(key)}
        for kb in _cb().blend_shape_targets(key):
            if 'key_blocks["%s"].value' % kb.name in keyed:
                add("%s_%s" % (key.name, kb.name), "animCurveTU", "A:" + kb.name)
        from ..operators import blend_shapes_227
        for k, target in enumerate(blend_shapes_227.combinations(key)):
            # Shape Editor > Set as Combination Target: Maya's combinationShape node drives the target's weight
            name = "combinationShape" if not k else f"combinationShape{k}"
            add(name, "combinationShape", "A:" + name)
    for md in getattr(ob, "modifiers", ()):
        cache = getattr(md, "bake_directory", "") or ""
        if md.type == 'NODES' and cache.startswith("//") and cache.endswith("Cache") \
                and cache[2:-5] == md.name and md.name.startswith("jiggle"):
            add("time1", "time", "A:time1")
            add(cache[2:], "diskCache", "A:" + cache[2:])
    from ..operators import sweep_mesh
    for md in sweep_mesh.sweeps(ob):
        # Maya listHistory goes on through sweepMeshCreator to the swept curve's own history (makeNurbCircle1)
        curve = sweep_mesh.get(md, "Curve")
        if curve is not None and curve is not ob:
            for e in input_nodes(curve):
                if e[0] not in names:
                    names.add(e[0])
                    out.append(tuple(e))          # owned by the curve (its AE tab / Channel Box node)
    from ..operators import wire_deformer
    for md in getattr(ob, "modifiers", ()):
        # a wire's dropoff locators feed the wire node (curveShape1->locatorShape1)
        if wire_deformer.is_wire(md):
            for loc in [o for o in bpy.data.objects if o.get(wire_deformer.LOC_PROP) == f"{ob.name}|{md.name}"]:
                add(wire_deformer.underworld_name(loc), "dropoffLocator", "A:" + loc.name)
    from ..operators import color_sets_maya
    for name in color_sets_maya.key_curve_names(ob):
        # Set Keyframe for Vertex Color: the animCurveTU nodes keying polyColorPerVertexN's vertex-face colours
        add(name, "animCurveTU", "A:" + name)
    from ..operators import maya_dynamics
    # an nCloth / nRigid / emitter / soft body's modifier is no history node of the mesh; time1 is (Maya)
    out = maya_dynamics.history(ob, out)
    # keyed deformer attributes (bend1_curvature) and point caches (cacheSwitch1, boxShapeCache1, time1)
    from ..operators import mash_nodes
    out = mash_nodes.history(ob, out)     # a MASH Repro mesh: Repro, waiter, MASH nodes (Maya's listHistory)
    from ..command_line import cmds_r15b_ops
    return cmds_r15b_ops.history_extra(ob, out)


def _target_inputs(ob, key):
    from ..operators import blend_shapes_227
    ibs = blend_shapes_227.inbetweens(key)
    out, seen = [], set()
    for kb in blend_shapes_227.target_blocks(key):
        for name in [n for _w, n in ibs.get(kb.name, ())] + [kb.name]:
            src = bpy.data.objects.get(name)
            if src is None or src is ob or src.type != 'MESH' or src.name in seen:
                continue
            seen.add(src.name)
            out.extend(e for e in input_nodes(src) if not e[3].startswith("C:") and e[3] != "BS")
    return out


def _uses(struct, ob):
    """``struct`` (a modifier / constraint) points at object ``ob``."""
    for p in struct.bl_rna.properties:
        if p.type == 'POINTER' and getattr(p.fixed_type, "identifier", "") == 'Object':
            try:
                if getattr(struct, p.identifier) == ob:
                    return True
            except AttributeError:
                pass
    return False


def output_nodes(ob):
    """Nodes of other objects that use ``ob`` (same tuple form as ``input_nodes``)."""
    ae, cb = _ae(), _cb()
    out = []
    for other in bpy.context.scene.objects:
        if other is None or other == ob:
            continue
        for md in getattr(other, "modifiers", ()):
            if _uses(md, ob):
                try:
                    name, mtype = ae.modifier_node(other, md)
                except ValueError:
                    name, mtype = md.name, md.type.lower()
                out.append((name, mtype, other, "M:" + md.name, cb.mod_node(md), md))
        for con in cb.constraints(other):
            if _uses(con, ob):
                out.append((cb.constraint_node_name(other, con), cb.maya_constraint_type(con, con.type.lower()),
                            other, "C:" + con.name, cb.con_node(other, con), con))
    return out


def nodes(ob):
    """The data ``menus.with_nodes`` builds DG Traversal / Inputs / Outputs from (None without an object)."""
    if ob is None:
        return None
    ae = _ae()
    ins, outs = input_nodes(ob), output_nodes(ob)
    shape = [(ob.data.name, ob.name, "S")] if getattr(ob, "data", None) is not None else []
    groups = []
    for i, slot in enumerate(ob.material_slots):
        if slot.material is not None:
            from ..operators import material
            groups.append((material.shading_group_name(slot.material), ob.name, f"SG:{i}"))
    named_ins = [(n, owner.name, key) for n, _t, owner, key, _c, _s in ins]
    named_outs = [(n, owner.name, key) for n, _t, owner, key, _c, _s in outs]
    cons = [e for e in named_ins if e[2].startswith("C:")]
    return {
        "object": ob.name,
        "inputs": [(ae.nice_type(t), owner.name, key) for _n, t, owner, key, _c, _s in ins],
        "outputs": [(ae.nice_type(t), owner.name, key) for _n, t, owner, key, _c, _s in outs],
        # Maya's RMB DG Traversal on the transform: History = the shape + what drives the transform; Future = the
        # shape, its shading groups, what uses the object
        "history": shape + cons,
        "future": shape + groups + named_outs,
        "inputs_named": [e for e in named_ins if not e[2].startswith("C:")],
    }


# --- operators -------------------------------------------------------------------------------------------------

def _redraw(context):
    for window in context.window_manager.windows:
        for area in window.screen.areas:
            if area.type in {'VIEW_3D', 'PROPERTIES'}:
                area.tag_redraw()


def _make_lead(context, ob, replace):
    """Maya ``cmds.select(add=True)`` (the object stays in the selection) or ``cmds.select(replace=True)``; the node's
    object becomes the lead so the Channel Box / Attribute Editor show it."""
    if context.mode != 'OBJECT' and context.active_object is not ob:
        bpy.ops.object.mode_set(mode='OBJECT')
    try:
        if replace:
            for o in list(context.selected_objects):
                o.select_set(False)
        ob.select_set(True)
    except RuntimeError:       # not in the view layer
        return False
    context.view_layer.objects.active = ob
    return True


def _find(ob, key):
    """The input / output tuple of ``ob`` with AE key ``key`` (None: shape / shading group / transform)."""
    for e in input_nodes(ob):
        if e[3] == key:
            return e
    return None


class ALLSET_OT_mm_node(bpy.types.Operator):
    """Show this node in the Channel Box and the Attribute Editor (Maya: select the node); option box = the
    Attribute Editor"""
    bl_idname = "allset.mm_node"
    bl_label = "Select Node"
    bl_options = {'REGISTER', 'UNDO'}

    object: StringProperty(options={'HIDDEN', 'SKIP_SAVE'})
    key: StringProperty(options={'HIDDEN', 'SKIP_SAVE'})
    replace: BoolProperty(options={'HIDDEN', 'SKIP_SAVE'})
    option_box: BoolProperty(options={'HIDDEN', 'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return context.view_layer is not None

    def execute(self, context):
        ob = bpy.data.objects.get(self.object)
        if ob is None:
            return {'CANCELLED'}
        node = _find(ob, self.key)
        if not _make_lead(context, ob, self.replace):
            self.report({'WARNING'}, f"{self.object} is not in the scene")
            return {'CANCELLED'}
        if node is not None:
            _cb().set_open(ob, node[4])        # Maya: the picked node's attributes open under INPUTS
            _cb().reveal(node[4])
            _cb().rebuild_rows(context)
        _ae().set_tab(context, self.key)
        if self.option_box:
            bpy.ops.allset.dock_show(dock='ATTRIBUTE_EDITOR')
        _redraw(context)
        return {'FINISHED'}


ACTIONS = (('SELECT', "Select", ""), ('ENABLE', "Enable", ""), ('DISABLE', "Disable", ""))


def set_enabled(struct, on):
    """Maya nodeState 0 (normal) / 2 (has no effect); False when the node has no switch."""
    if struct is None:
        return False
    if hasattr(struct, "show_viewport"):
        struct.show_viewport = on
        if hasattr(struct, "show_render"):
            struct.show_render = on
        return True
    if hasattr(struct, "enabled"):     # constraints (4.5: enabled = not mute)
        struct.enabled = on
        return True
    return False


class ALLSET_OT_mm_node_all(bpy.types.Operator):
    """Select, enable or disable every input / output node of the object (Maya Select / Enable / Disable All)"""
    bl_idname = "allset.mm_node_all"
    bl_label = "All Nodes"
    bl_options = {'REGISTER', 'UNDO'}

    object: StringProperty(options={'HIDDEN', 'SKIP_SAVE'})
    future: BoolProperty(options={'HIDDEN', 'SKIP_SAVE'})
    action: EnumProperty(items=ACTIONS, options={'HIDDEN', 'SKIP_SAVE'})

    def execute(self, context):
        ob = bpy.data.objects.get(self.object)
        if ob is None:
            return {'CANCELLED'}
        found = output_nodes(ob) if self.future else input_nodes(ob)
        if self.action == 'SELECT':
            if not found:
                return {'CANCELLED'}
            owners = []
            for e in found:
                if e[2] not in owners:
                    owners.append(e[2])
            _make_lead(context, owners[0], False)
            for o in owners[1:]:
                try:
                    o.select_set(True)
                except RuntimeError:
                    pass
            for e in found:
                if e[2] == owners[0]:
                    _cb().set_open(owners[0], e[4])
            _cb().rebuild_rows(context)
            _redraw(context)
            return {'FINISHED'}
        n = sum(set_enabled(e[5], self.action == 'ENABLE') for e in found)
        if not found:
            # Maya's message when there is nothing to enable / disable
            self.report({'WARNING'}, f"No nodes to {self.action.lower()}.")
            return {'CANCELLED'}
        results.result(self, f"{self.action.title()}d {n} node{'s' if n != 1 else ''}")
        _redraw(context)
        return {'FINISHED'}


class ALLSET_OT_mm_node_table(bpy.types.Operator):
    """The object's input / output nodes with their state (Maya All Inputs... / All Outputs...)"""
    bl_idname = "allset.mm_node_table"
    bl_label = "List History"
    bl_options = {'INTERNAL'}

    object: StringProperty(options={'HIDDEN', 'SKIP_SAVE'})
    future: BoolProperty(options={'HIDDEN', 'SKIP_SAVE'})

    def invoke(self, context, event):
        if bpy.data.objects.get(self.object) is None:
            return {'CANCELLED'}
        return context.window_manager.invoke_popup(self, width=round(360 * context.preferences.system.ui_scale))

    def execute(self, context):
        return {'FINISHED'}

    def draw(self, context):
        ob = bpy.data.objects.get(self.object)
        layout = self.layout
        word = "output" if self.future else "input"
        layout.label(text=f"List of {word} operations: {self.object}")
        if ob is None:
            return
        found = output_nodes(ob) if self.future else input_nodes(ob)
        if not found:
            layout.label(text="No items to show.")
            return
        col = layout.column(align=True)
        head = col.row()
        head.label(text="")
        head.label(text="Node State")
        ae = _ae()
        from ..operators import deformer_order
        order = [] if self.future else [m.name for m in deformer_order.movable(ob)]
        for name, mtype, owner, key, _cbkey, struct in found:
            row = col.row(align=True)
            if order:
                # Maya: drag a node with MMB in this list = reorderDeformers. The rows are in stack
                # order (first evaluated on top): up = one step earlier, down = one step later; shape keys,
                # extrusions and constraints don't move.
                mod_name = struct.name if isinstance(struct, bpy.types.Modifier) and struct.name in order else None
                i = order.index(mod_name) if mod_name else -1
                arrows = row.row(align=True)
                arrows.scale_x = 0.6
                up = arrows.row(align=True)
                up.enabled = i > 0
                op = up.operator("allset.reorder_deformers", text="", icon='TRIA_UP')
                op.object = ob.name
                if up.enabled:               # reorderDeformers <previous> <this>: this moves right before it
                    op.first, op.second = order[i - 1], mod_name
                down = arrows.row(align=True)
                down.enabled = 0 <= i < len(order) - 1
                op = down.operator("allset.reorder_deformers", text="", icon='TRIA_DOWN')
                op.object = ob.name
                if down.enabled:             # reorderDeformers <this> <next>: the next one moves before this
                    op.first, op.second = mod_name, order[i + 1]
            split = row.split(factor=0.5, align=True)
            op = split.operator(ALLSET_OT_mm_node.bl_idname, text=f"{name} ({ae.nice_type(mtype)})", emboss=False)
            op.object, op.key = owner.name, key
            if struct is None:
                sub = split.row()
                sub.active = False
                sub.label(text="Normal")
            elif hasattr(struct, "show_viewport"):
                split.prop(struct, "show_viewport", text="Normal" if struct.show_viewport else "Has No Effect",
                           toggle=True)
            else:
                split.prop(struct, "enabled", text="Normal" if struct.enabled else "Has No Effect", toggle=True)


class ALLSET_OT_mm_node_label(bpy.types.Operator):
    """Nodes below this line"""
    bl_idname = "allset.mm_node_label"
    bl_label = "Node List"
    bl_options = {'INTERNAL'}

    def execute(self, context):
        return {'CANCELLED'}      # Maya's "History" / "Future" rows have no command


classes = (ALLSET_OT_mm_node, ALLSET_OT_mm_node_all, ALLSET_OT_mm_node_table, ALLSET_OT_mm_node_label)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
