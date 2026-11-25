# SPDX-License-Identifier: GPL-3.0-or-later
"""Mesh menu commands with Maya's meaning.

Maya:
- Mesh > Combine = ``cmds.polyUnite(centerPivot=True, name=first)``: a new ``pCube2`` (pCube1 / pSphere1 stay behind as
  empty transforms, so the name skips 1), vertices where they were, pivot at the bounding-box centre, translate 0.
- Mesh > Separate = ``cmds.polySeparate``: ``polySurface1`` / ``polySurface2`` under the original transform (now a
  group).
- Mesh > Mirror options: Cut Geometry on, Mirror Axis Position
  World, Offset 0, Mirror Axis X, Direction -, Combine with Original on, Merge border vertices, threshold Automatic.
The kit applies the result to the mesh (Maya's state after Delete History; no empty transforms are left).
"""

import bmesh
import bpy
from bpy.props import BoolProperty, EnumProperty, FloatProperty
from mathutils import Matrix, Vector

from .. import compat, results
from . import freeze, naming, units

# Mirror Axis (scene axes, like the Channel Box) -> (axis index, sign); with the Y-up display the Channel Box axes are
# Maya's (``mirror_axis``: Y = Blender Z, Z = Blender -Y)
AXES = {"X": (0, 1.0), "Y": (1, 1.0), "Z": (2, 1.0)}


def mirror_axis(axis):
    """(Blender axis index, sign) of a Mirror Axis on the axes the Channel Box shows."""
    from .. import axis_display
    index, sign = axis_display.channel_map("LOC", AXES[axis][0])
    return index, float(sign)


def _mesh_selection(context):
    return [o for o in context.selected_objects if o.type == 'MESH']


def _first_selected(objects, active):
    """Maya's first selected object. Blender keeps no selection order: the active object is the last
    one picked, so the first is a non-active one (by name when there are several)."""
    rest = sorted((o for o in objects if o is not active), key=lambda o: o.name)
    return rest[0] if rest else active


def _maya_rename(ob, base, also_taken=()):
    """``base<N>`` / ``base Shape<N>`` with names in ``also_taken`` counted as used (Maya keeps them)."""
    naming.drop_orphans(bpy.data.objects, base)
    naming.drop_orphans(bpy.data.meshes, f"{base}Shape")
    taken = {o.name for o in bpy.data.objects if o is not ob} | set(also_taken)
    shapes = {m.name for m in bpy.data.meshes if m is not ob.data}
    n = naming.next_number(base, taken, shapes)
    ob.name = f"{base}{n}"
    if ob.data is not None and ob.data.users == 1:
        ob.data.name = f"{base}Shape{n}"
    return ob.name


def _bake_world(ob):
    """Put the object's world transform into its vertices: identity transform at the world root."""
    mw = ob.matrix_world.copy()
    if ob.data.users > 1:
        ob.data = ob.data.copy()
    ob.parent = None
    ob.matrix_parent_inverse = Matrix.Identity(4)
    ob.location = ob.delta_location = (0, 0, 0)
    from .. import axis_display
    ob.rotation_mode = axis_display.default_rotation_mode()       # Maya's rotate order xyz
    ob.rotation_euler = ob.delta_rotation_euler = (0, 0, 0)
    ob.scale = ob.delta_scale = (1, 1, 1)
    ob.data.transform(mw)
    if mw.is_negative:
        ob.data.flip_normals()


def combine(context, objects, node=None):
    """Maya Combine: one new mesh named after the first selected, pivot at the bounding-box centre. ``node``
    (Construction History on: ``polyUniteN``): the objects stay as shapeless transforms, their shapes kept hidden as
    the node's inputs (``keep_as_inputs``) until Delete History."""
    active = context.view_layer.objects.active
    if active not in objects:
        active = objects[-1]
    first = _first_selected(objects, active)
    base = naming.base_name(first.name)
    sources = [o.name for o in objects]
    # the inputs in Maya's order: the objects as given when the first leads (polyUnite a b), else the first selected
    order = list(objects) if active is objects[0] else [first] + [o for o in objects if o is not first]
    kept = [(keep_copy(context, o), o.name, o.data.name) for o in order] if node else []
    for o in context.selected_objects:
        o.select_set(o in objects)
    context.view_layer.objects.active = active
    bpy.ops.object.join()
    ob = context.view_layer.objects.active
    _bake_world(ob)
    context.view_layer.update()
    freeze.center_pivot(context, [ob])
    _maya_rename(ob, base, sources)
    if not node:                 # no history: nothing (polyCube1 & co.) carried over from the first input
        from . import history
        history.delete_history(context, [ob])
    if kept:
        from . import prim_history
        inputs = keep_as_inputs(context, *zip(*kept))
        if ob.data.users > 1:
            ob.data = ob.data.copy()
        prim_history.set_input_node(ob.data, node, "polyUnite")
        link_inputs(ob, inputs)
        for o in context.selected_objects:
            o.select_set(False)
        ob.select_set(True)
        context.view_layer.objects.active = ob
    return ob


_ORDER = ("~order_v", "~order_e", "~order_f")      # the old ids, carried through Blender's Separate


def _tag_order(me):
    for name, domain, seq in (("~order_v", 'POINT', me.vertices), ("~order_e", 'EDGE', me.edges),
                              ("~order_f", 'FACE', me.polygons)):
        if name in me.attributes:
            me.attributes.remove(me.attributes[name])
        att = me.attributes.new(name, 'INT', domain)
        att.data.foreach_set("value", list(range(len(seq))))


def _first_face(me):
    att = me.attributes.get("~order_f")
    if att is None or not len(att.data):
        return 0
    vals = [0] * len(att.data)
    att.data.foreach_get("value", vals)
    return min(vals)


def _piece_order(me):
    """Maya polySeparate ids in each piece: what it takes keeps its relative order (Blender's Separate shuffles)."""
    bm = bmesh.new()
    bm.from_mesh(me)
    lays = (bm.verts.layers.int.get("~order_v"), bm.edges.layers.int.get("~order_e"),
            bm.faces.layers.int.get("~order_f"))
    if None not in lays:
        from . import maya_ids
        maya_ids.reorder(bm, *({x: x[lay] for x in seq} for seq, lay in zip((bm.verts, bm.edges, bm.faces), lays)))
    bm.to_mesh(me)
    bm.free()
    for name in _ORDER:
        if name in me.attributes:
            me.attributes.remove(me.attributes[name])


def separate(context, ob, node=None):
    """Maya Separate on one mesh object: shells -> ``polySurfaceN`` under a group with the original name. ``node``
    (Construction History on: ``polySeparateN``): the shape before is kept hidden as ``transformN`` under the group,
    the pieces' history input."""
    for o in context.selected_objects:
        o.select_set(False)
    kept = keep_copy(context, ob) if node else None
    if kept is not None:
        kept.hide_set(True)
    ob.select_set(True)
    context.view_layer.objects.active = ob
    _tag_order(ob.data)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.separate(type='LOOSE')
    bpy.ops.object.mode_set(mode='OBJECT')
    pieces = [ob] + [o for o in context.selected_objects if o is not ob and o is not kept]
    pieces.sort(key=lambda o: _first_face(o.data))     # Maya: the shells in the order of their first face id
    for piece in pieces:
        _piece_order(piece.data)
    if len(pieces) < 2:
        if kept is not None:
            delete_bool_input(kept)
        return None, pieces
    name = ob.name
    for piece in pieces:
        piece.name = "~separate"           # frees the names for Maya numbering
    grp = bpy.data.objects.new(name, None)
    grp.empty_display_type = 'PLAIN_AXES'
    grp.empty_display_size = units.maya_unit(context.scene)
    for coll in ob.users_collection:
        coll.objects.link(grp)
    grp.parent = ob.parent
    grp.matrix_parent_inverse = ob.matrix_parent_inverse.copy()
    grp.rotation_mode = ob.rotation_mode
    for attr in ("location", "rotation_euler", "rotation_quaternion", "scale", "delta_location",
                 "delta_rotation_euler", "delta_scale"):
        setattr(grp, attr, getattr(ob, attr))
    context.view_layer.update()
    # Maya: the pieces have translate 0 and their pivot at the group's frame origin, not at its pivot
    # (polySurface1/2 rotatePivot (0, 0, 0) under pCube2). The group carries the pivot offset in delta_location: the
    # pieces' parent inverse takes it out (the group's frame, like freeze.frame_inverse) and their geometry is
    # baked into that frame, so their own transform is the identity.
    lin = Matrix.LocRotScale(None, grp.matrix_basis.to_quaternion(), grp.matrix_basis.to_scale()).to_3x3()
    frame = Matrix.Translation(-(lin.inverted_safe() @ Vector(grp.delta_location)))
    to_frame = (grp.matrix_world @ frame).inverted_safe()
    for piece in pieces:
        world = piece.matrix_world.copy()
        piece.parent = grp
        piece.matrix_parent_inverse = frame
        piece.delta_location, piece.delta_rotation_euler, piece.delta_scale = (0, 0, 0), (0, 0, 0), (1, 1, 1)
        piece.delta_rotation_quaternion = (1, 0, 0, 0)
        piece.matrix_basis = Matrix.Identity(4)
        freeze.bake_into_data(piece, to_frame @ world)
        _maya_rename(piece, "polySurface")
    if kept is not None:
        from . import prim_history
        world = kept.matrix_world.copy()
        kept.parent = grp
        kept.matrix_parent_inverse = frame
        kept.delta_location, kept.delta_rotation_euler, kept.delta_scale = (0, 0, 0), (0, 0, 0), (1, 1, 1)
        kept.delta_rotation_quaternion = (1, 0, 0, 0)
        kept.matrix_basis = Matrix.Identity(4)
        freeze.bake_into_data(kept, to_frame @ world)
        _input_names([kept])
        _hide_input(kept)
        from ..ui import outliner_order
        outliner_order.to_end([kept], context.scene)       # Maya: made after the pieces (last child)
        for piece in pieces:
            if piece.data.users > 1:
                piece.data = piece.data.copy()
            prim_history.set_input_node(piece.data, node, "polySeparate")
            link_inputs(piece, [kept])
    context.view_layer.update()
    for o in context.selected_objects:
        o.select_set(False)
    for piece in pieces:
        piece.select_set(True)
    context.view_layer.objects.active = pieces[0]
    return grp, pieces


# --- Mirror ---------------------------------------------------------------------------------------

def mirror_plane(ob, axis, position, offset, direction):
    """(point, receiving-side direction) in world space; ``offset`` in Blender units along the axis."""
    index, sign = mirror_axis(axis)
    n = Vector((0.0, 0.0, 0.0))
    n[index] = sign
    d = n if direction == 'POSITIVE' else -n
    if position == 'WORLD':
        p = n * offset
    elif position == 'OBJECT':
        p = ob.matrix_world.translation + n * offset
    else:  # BOUNDING_BOX: the box side the copy goes to
        corners = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
        far = max(corners, key=lambda c: c.dot(d))
        p = n * far.dot(n) + n * offset
    return p, d


def mirror_bmesh(bm, p, d, cut=True, combine=True, merge=True, threshold=1e-5, bridge=False):
    """Mirror ``bm`` (world space) across the plane (p, normal d), Maya Mirror semantics:
    Cut removes the receiving side first; the copy is merged at the border when ``merge``, or (``bridge``, Maya's
    Bridge border edges) each open border edge is joined to its copy by a new face.
    Returns the copy's geometry as a new bmesh when not ``combine`` (``bm`` is left as the original)."""
    if cut:
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=p, plane_no=d, clear_outer=True, dist=threshold)
    reflect = Matrix.Translation(p) @ (Matrix.Identity(4) - 2 * _outer(d)) @ Matrix.Translation(-p)
    if not combine:
        copy = bm.copy()
        bmesh.ops.transform(copy, matrix=reflect, verts=copy.verts[:])
        bmesh.ops.reverse_faces(copy, faces=copy.faces[:])
        return copy
    bm.edges.index_update()
    old_edges = list(bm.edges)
    old_faces = set(bm.faces)
    bridge = bridge and not merge
    border_edges = [e for e in bm.edges if e.is_boundary] if bridge else []
    bm.faces.index_update()
    old_order = sorted(old_faces, key=lambda f: f.index)
    old_verts = list(bm.verts)
    dup = bmesh.ops.duplicate(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:])
    verts = [g for g in dup["geom"] if isinstance(g, bmesh.types.BMVert)]
    faces = [g for g in dup["geom"] if isinstance(g, bmesh.types.BMFace)]
    bmesh.ops.transform(bm, matrix=reflect, verts=verts)
    bmesh.ops.reverse_faces(bm, faces=faces)
    if merge:
        border = [v for v in bm.verts if abs((v.co - p).dot(d)) <= threshold * 2]
        bmesh.ops.remove_doubles(bm, verts=border, dist=threshold)
    elif border_edges:
        _bridge_border(bm, border_edges, dup["vert_map"], threshold)
    # Maya polyMirror ids: the original's edges first; the copy's new edges as its faces (in order) meet them, each
    # face walked against its (mirrored) winding from its first corner
    ekey = {e: i for i, e in enumerate(e for e in old_edges if e.is_valid)}
    bm.faces.index_update()
    for f in sorted((f for f in bm.faces if f not in old_faces), key=lambda f: f.index):
        loops = list(f.loops)
        for lp in [loops[0]] + loops[:0:-1]:          # c0 - c(n-1), c(n-1) - c(n-2) ... c1 - c0
            e = lp.link_loop_prev.edge
            if e not in ekey:
                ekey[e] = len(ekey)
    from . import maya_ids
    vkey = fkey = None
    if bridge:       # Maya's Bridge border edges numbers the copy's vertices along the original faces' winding and
        vmap, fmap = dup["vert_map"], dup["face_map"]      # lists the copy's faces before the original's
        vkey = {v: i for i, v in enumerate(v for v in old_verts if v.is_valid)}
        fkey = {}
        for f in old_order:
            if not f.is_valid:
                continue
            for v in f.verts:
                c = vmap.get(v)
                if c is not None and c.is_valid and c not in vkey:
                    vkey[c] = len(vkey)
            c = fmap.get(f)
            if c is not None and c.is_valid:
                fkey[c] = len(fkey)
        for f in old_order:
            if f.is_valid:
                fkey[f] = len(fkey)
    maya_ids.reorder(bm, vkey, ekey, fkey)
    return None


def _bridge_border(bm, edges, vmap, threshold):
    """Maya Mirror's Bridge border edges: a face from each original border edge (a, b) to its mirrored copy, wound
    with the original face (b, a, a', b'); an end on the plane is shared (a triangle), both ends: no face."""
    weld = {}
    for e in edges:
        for v in e.verts:
            c = vmap.get(v)
            if c is not None and (c.co - v.co).length <= threshold:
                weld[c] = v
    for e in edges:
        lp = e.link_loops[0]
        a, b = lp.vert, lp.link_loop_next.vert
        ring = [b, a, weld.get(vmap[a], vmap[a]), weld.get(vmap[b], vmap[b])]
        ring = [v for i, v in enumerate(ring) if v not in ring[:i]]
        if len(ring) >= 3 and bm.faces.get(ring) is None:
            bm.faces.new(ring)
    if weld:
        bmesh.ops.weld_verts(bm, targetmap=weld)


def _outer(d):
    m = Matrix(((d.x * d.x, d.x * d.y, d.x * d.z, 0), (d.y * d.x, d.y * d.y, d.y * d.z, 0),
                (d.z * d.x, d.z * d.y, d.z * d.z, 0), (0, 0, 0, 0)))
    return m


class ALLSET_OT_mirror(bpy.types.Operator):
    """Maya Mirror: mirror the selected meshes across a world / object / bounding-box plane (applied to the mesh;
    press and hold the menu item for the Mirror Options)"""
    bl_idname = "allset.mirror"
    bl_label = "Mirror"
    bl_options = {'REGISTER', 'UNDO'}

    cut: BoolProperty(name="Cut Geometry", default=True)
    position: EnumProperty(name="Mirror Axis Position", default='WORLD',
                           items=(('BOUNDING_BOX', "Bounding Box", ""), ('OBJECT', "Object", ""),
                                  ('WORLD', "World", "")))
    offset: FloatProperty(name="Offset", description="Plane offset along the axis (Maya units)", default=0.0,
                          precision=4)
    axis: EnumProperty(name="Mirror Axis", default='X',
                       items=(('X', "X", "The scene's X axis"),
                              ('Y', "Y", "The scene's Y axis (up with the Up Axis preference Y)"),
                              ('Z', "Z", "The scene's Z axis (up with the Up Axis preference Z)")))
    direction: EnumProperty(name="Mirror Direction", default='NEGATIVE',
                            items=(('POSITIVE', "+", "The copy goes to the + side"),
                                   ('NEGATIVE', "-", "The copy goes to the - side")))
    combine: BoolProperty(name="Combine with Original", default=True)
    merge: BoolProperty(name="Merge border vertices", default=True)
    bridge: BoolProperty(name="Bridge border edges", description="With Merge border vertices off: join each open "
                         "border edge to its copy with a new face (Maya's Border Type Bridge)", default=False)
    auto_threshold: BoolProperty(name="Automatic", default=True)
    threshold: FloatProperty(name="Merge Threshold", description="Custom threshold (Maya units)",
                             default=0.001, min=0.0, precision=4)
    option_box: BoolProperty(options={'HIDDEN', 'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT' and bool(_mesh_selection(context))

    def invoke(self, context, event):
        if self.option_box:   # Maya option box: the Mirror Options window
            return context.window_manager.invoke_props_dialog(self, title="Mirror Options", confirm_text="Mirror",
                                                              width=360)
        return self.execute(context)

    def draw(self, context):
        lay = self.layout
        lay.use_property_split = True
        col = lay.column(heading="Mirror Settings")
        col.prop(self, "cut")
        col.prop(self, "position")
        col.prop(self, "offset")
        col.row().prop(self, "axis", expand=True)
        col.row().prop(self, "direction", expand=True)
        col = lay.column(heading="Merge Settings")
        col.prop(self, "combine")
        sub = col.column()
        sub.active = self.combine
        sub.prop(self, "merge")
        row = sub.row()
        row.active = not self.merge
        row.prop(self, "bridge")
        sub.prop(self, "auto_threshold")
        row = sub.row()
        row.active = not self.auto_threshold
        row.prop(self, "threshold")

    def execute(self, context):
        k = units.maya_unit(context.scene)
        threshold = (0.001 if self.auto_threshold else self.threshold) * k
        made = []
        for ob in _mesh_selection(context):
            mw = ob.matrix_world.copy()
            p, d = mirror_plane(ob, self.axis, self.position, self.offset * k, self.direction)
            bm = bmesh.new()
            bm.from_mesh(ob.data)
            bmesh.ops.transform(bm, matrix=mw, verts=bm.verts[:])
            copy = mirror_bmesh(bm, p, d, self.cut, self.combine, self.merge, threshold, self.bridge)
            inv = mw.inverted_safe()
            if ob.data.users > 1:
                ob.data = ob.data.copy()
            bmesh.ops.transform(bm, matrix=inv, verts=bm.verts[:])
            bm.to_mesh(ob.data)
            bm.free()
            ob.data.update()
            if copy is not None:
                bmesh.ops.transform(copy, matrix=inv, verts=copy.verts[:])
                new = ob.copy()
                new.data = ob.data.copy()
                copy.to_mesh(new.data)
                copy.free()
                for coll in ob.users_collection:
                    coll.objects.link(new)
                _maya_rename(new, naming.base_name(ob.name))
                made.append(new.name)
        results.result(self, "Mirror" + (f": new {', '.join(made)}" if made else ""))
        return {'FINISHED'}


# --- Combine / Separate / Boolean ------------------------------------------------------------------

class ALLSET_OT_combine(bpy.types.Operator):
    """Maya Combine: the selected meshes become one new mesh (pivot at its centre)"""
    bl_idname = "allset.combine"
    bl_label = "Combine"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT' and len(_mesh_selection(context)) >= 2

    def execute(self, context):
        from . import prim_history
        node = prim_history.any_node_name("polyUnite") if prim_history.history_on(context) else None
        ob = combine(context, _mesh_selection(context), node)
        results.result(self, f"Combine: {ob.name}")
        return {'FINISHED'}


class ALLSET_OT_separate(bpy.types.Operator):
    """Maya Separate: each piece of the selected meshes becomes its own object (under a group)"""
    bl_idname = "allset.separate"
    bl_label = "Separate"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        if context.mode == 'EDIT_MESH':
            return True
        return context.mode == 'OBJECT' and bool(_mesh_selection(context))

    def execute(self, context):
        if context.mode == 'EDIT_MESH':      # components selected: Blender's separate by loose parts
            return bpy.ops.mesh.separate(type='LOOSE')
        from . import prim_history
        made, single = [], []
        node = prim_history.any_node_name("polySeparate") if prim_history.history_on(context) else None
        for ob in _mesh_selection(context):
            grp, pieces = separate(context, ob, node)
            (made if grp else single).append(ob.name if grp is None else grp.name)
        if not made:
            self.report({'WARNING'}, "Separate: the mesh has only one piece")
            return {'CANCELLED'}
        results.result(self, f"Separate: {', '.join(made)}")
        return {'FINISHED'}


# A Boolean input kept as history. Maya's polyCBoolOp makes a new ``polySurface1`` (transform + shape) from the
# inputs' shapes: pCube1 / pCube2 become shapeless transforms and their shapes live on, hidden, as the node's inputs
# (under ``transform2`` / ``transform1``) until Delete History. The kit: pCube1 / pCube2 become empties, the meshes
# (renamed transformN, parented under them) are the hidden inputs, and polySurface1's empty mesh gets the result
# from a Geometry Nodes part reading the first input (``BOOL_BASE``) and a live Boolean modifier (polyCBoolOpN) with
# the other one.
BOOL_INPUT = "allset_bool_input"
BOOL_BASE = "allset_bool_base"        # the Geometry Nodes part (not an INPUTS node of its own)
BOOL_PART = "allset_bool_"            # name prefix of the parts: the base, the union of the other inputs
BOOL_GROUP = "allset_bool_base"       # its node group: Object Info (relative) of the input
OPS = {'UNION': 1, 'DIFFERENCE': 2, 'INTERSECT': 3}      # Maya polyCBoolOp -operation


def is_bool_part(md):
    """A part of a kit polyCBoolOp node (its input reader / the union of its other inputs)."""
    return md.name.startswith(BOOL_PART)


def _base_group():
    ng = bpy.data.node_groups.get(BOOL_GROUP)
    if ng is not None and ng.bl_idname == 'GeometryNodeTree':
        return ng
    ng = bpy.data.node_groups.new(BOOL_GROUP, 'GeometryNodeTree')
    ng.interface.new_socket("Object", in_out='INPUT', socket_type='NodeSocketObject')
    ng.interface.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    gin = ng.nodes.new('NodeGroupInput')
    gout = ng.nodes.new('NodeGroupOutput')
    info = ng.nodes.new('GeometryNodeObjectInfo')
    info.transform_space = 'RELATIVE'
    gin.location, info.location, gout.location = (-300, 0), (0, 0), (300, 0)
    ng.links.new(gin.outputs["Object"], info.inputs["Object"])
    ng.links.new(info.outputs["Geometry"], gout.inputs["Geometry"])
    return ng


def _socket(ng):
    return next(i.identifier for i in ng.interface.items_tree
                if getattr(i, "in_out", "") == 'INPUT' and i.name == "Object")


def base_input(md):
    """The input object a ``BOOL_BASE`` part reads, or None."""
    if md.type != 'NODES' or md.name != BOOL_BASE or md.node_group is None:
        return None
    try:
        return compat.gn_input_get(md, _socket(md.node_group))
    except (KeyError, StopIteration, AttributeError):
        return None


def _hide_input(operand):
    operand[BOOL_INPUT] = True
    operand.display_type = 'WIRE'                # drawn as a wireframe when shown again (Show / Outliner)
    operand.hide_render = True
    operand.select_set(False)
    operand.hide_set(True)
    operand.hide_viewport = True                 # Maya: visibility off (Show / Outliner give it back)


def _apply_boolean(context, base, operand, op, history=True, name="Boolean"):
    """``base`` ``op`` ``operand`` (exact solver) on ``base``. ``history`` (Maya's Construction History on): a live
    Boolean modifier with ``operand`` kept as a hidden, editable input; off: the modifier is applied and ``operand``
    deleted."""
    if base.data.users > 1:
        base.data = base.data.copy()
    mod = base.modifiers.new(name, 'BOOLEAN')     # Channel Box INPUTS / Attribute Editor: polyCBoolOpN
    mod.operation, mod.object, mod.solver = op, operand, 'EXACT'
    if history:
        _hide_input(operand)
        return
    with context.temp_override(object=base, active_object=base):
        bpy.ops.object.modifier_apply(modifier=mod.name)
    delete_bool_input(operand)


SHELL = "allset_input_shell"          # an empty left by a command that took the object's shape as its input
INPUT_LINK = "allset_input_"          # result object ID properties: the hidden inputs it keeps (polyUnite ...)


def history_inputs(ob):
    """The kept inputs of a baked command's result (polyUnite / polySeparate: no modifier reads them)."""
    keys = sorted((k for k in ob.keys() if k.startswith(INPUT_LINK) and k[len(INPUT_LINK):].isdigit()),
                  key=lambda k: int(k[len(INPUT_LINK):]))
    return [o for o in (ob[k] for k in keys) if isinstance(o, bpy.types.Object)]


def link_inputs(ob, inputs):
    for k in [k for k in ob.keys() if k.startswith(INPUT_LINK) and k[len(INPUT_LINK):].isdigit()]:
        del ob[k]
    for i, o in enumerate(inputs):
        ob[f"{INPUT_LINK}{i}"] = o


def keep_copy(context, ob):
    """A hidden copy of ``ob`` (its shape and history) to keep as a command's input; returns it."""
    dup = ob.copy()
    dup.data = ob.data.copy()
    dup.animation_data_clear()
    for coll in ob.users_collection or [context.scene.collection]:
        coll.objects.link(dup)
    return dup                         # with ``ob``'s own kept inputs: the copy carries its history on


def keep_as_inputs(context, dups, names, shape_names):
    """Maya: each input object stays as a shapeless transform (an empty named ``names``) with its shape hidden under
    it as ``transformN``. ``dups``: the copies kept (``keep_copy``). Returns the input objects."""
    for d, name, shape in zip(dups, names, shape_names):
        d.name = name
        if d.data is not None and shape not in bpy.data.meshes:
            d.data.name = shape
    inputs = [_shapeless(context, d) for d in dups]
    _input_names(inputs)
    for o in inputs:
        _hide_input(o)
    return inputs


def drop_history_inputs(ob):
    """Delete History on a result: its kept inputs go, and so do the shapeless transforms they leave (Maya)."""
    inputs = history_inputs(ob)
    link_inputs(ob, [])
    for o in inputs:
        try:
            if o.name in bpy.data.objects and not bool_users(o):
                delete_bool_input(o, shells=True)
        except ReferenceError:
            pass


def _shapeless(context, ob):
    """Maya: the input's transform stays without a shape; its shape becomes the hidden input under ``transformN``.
    The kit: a new empty takes ``ob``'s name, place and children; ``ob`` (renamed) goes under it. Returns ``ob``."""
    name = ob.name
    emp = bpy.data.objects.new("~bool", None)
    emp[SHELL] = True
    emp.empty_display_type = 'PLAIN_AXES'
    emp.empty_display_size = units.maya_unit(context.scene)
    for coll in ob.users_collection:
        coll.objects.link(emp)
    emp.parent, emp.parent_type = ob.parent, ob.parent_type
    if ob.parent_type == 'BONE':
        emp.parent_bone = ob.parent_bone
    emp.matrix_parent_inverse = ob.matrix_parent_inverse.copy()
    emp.rotation_mode = ob.rotation_mode
    for attr in ("location", "rotation_euler", "rotation_quaternion", "rotation_axis_angle", "scale",
                 "delta_location", "delta_rotation_euler", "delta_rotation_quaternion", "delta_scale"):
        setattr(emp, attr, getattr(ob, attr))
    for key in list(ob.keys()):
        if key != BOOL_INPUT and not key.startswith(INPUT_LINK):
            try:
                emp[key] = ob[key]
            except (TypeError, ValueError):
                pass
    emp.hide_viewport = ob.hide_viewport
    for ch in list(ob.children):
        mw = ch.matrix_world.copy()
        ch.parent = emp
        ch.matrix_world = mw
    if ob.animation_data is not None and ob.animation_data.action is not None:
        emp.animation_data_create().action = ob.animation_data.action
        ob.animation_data.action = None
    ob.name = "~bool_input"
    emp.name = name
    ob.parent = emp                    # Maya: transformN at identity under the old transform
    ob.parent_type = 'OBJECT'
    ob.matrix_parent_inverse = Matrix.Identity(4)
    ob.location = ob.delta_location = (0, 0, 0)
    ob.rotation_euler = ob.delta_rotation_euler = (0, 0, 0)
    ob.rotation_quaternion = ob.delta_rotation_quaternion = (1, 0, 0, 0)
    ob.scale = ob.delta_scale = (1, 1, 1)
    return ob


def _input_names(inputs):
    """Maya names the inputs' transforms transform1, transform2 ... from the last input back."""
    taken = {o.name for o in bpy.data.objects}
    for ob in reversed(inputs):
        n = naming.next_number("transform", taken)
        ob.name = f"transform{n}"
        taken.add(ob.name)


def boolean_node(context, first, rest, operation, history=True):
    """Maya polyCBoolOp: a new ``polySurfaceN`` holding ``first`` ``operation`` (the union of) ``rest``; returns it.
    History on: live (see ``BOOL_INPUT``); off: baked, the inputs deleted and their transforms left empty."""
    inputs = [_shapeless(context, ob) for ob in [first] + list(rest)]
    _input_names(inputs)
    a, others = inputs[0], inputs[1:]
    for ob in inputs:
        _hide_input(ob)
    operand = others[0]
    for ob in others[1:]:                 # Maya: the first object against the union of the others
        _apply_boolean(context, operand, ob, 'UNION', True, name=BOOL_PART + "union")
    if operation == 'DIFFERENCE_BA':
        a, operand, op = operand, a, 'DIFFERENCE'
    else:
        op = CUT_BOOLEAN.get(operation, operation)
    me = bpy.data.meshes.new("polySurfaceShape")
    res = bpy.data.objects.new("polySurface", me)
    for coll in first.users_collection or [context.scene.collection]:
        coll.objects.link(res)
    from .. import axis_display
    res.rotation_mode = axis_display.default_rotation_mode()      # Maya's rotate order xyz
    base = res.modifiers.new(BOOL_BASE, 'NODES')
    base.node_group = _base_group()
    compat.gn_input_set(base, _socket(base.node_group), a)
    from . import prim_history
    taken = {m.name for o in bpy.data.objects for m in o.modifiers}
    taken.update(e[0] for o in bpy.data.objects for e in prim_history.chain(o))
    name = f"polyCBoolOp{naming.next_number('polyCBoolOp', taken)}"
    mod = res.modifiers.new(name, 'BOOLEAN')
    mod.operation, mod.object, mod.solver = op, operand, 'EXACT'
    if operation in CUT_BOOLEAN:
        set_cut(res, operation)
    set_order(res)
    _maya_rename(res, "polySurface")
    context.view_layer.update()
    freeze.center_pivot(context, [res])
    if not history:
        from . import history as history_ops
        history_ops.bake_bool(context, res)
    for o in context.selected_objects:
        o.select_set(False)
    res.select_set(True)
    context.view_layer.objects.active = res
    return res


def modifier_input(md):
    """The object a Boolean modifier / a polyCBoolOp reader takes, or None."""
    return base_input(md) if md.type == 'NODES' else md.object if md.type == 'BOOLEAN' else None


def bool_inputs(ob):
    """Objects ``ob``'s Boolean modifiers (and its polyCBoolOp reader) keep as kit Boolean inputs (history)."""
    out = []
    for md in getattr(ob, "modifiers", ()):
        o = modifier_input(md)
        if o is not None and o.get(BOOL_INPUT) and o not in out:
            out.append(o)
    if len(out) > 1 and ob.modifiers.get(CUT_PART) is not None and cut_kind(ob) == 'DIFFERENCE_BA':
        out[:2] = out[1::-1]          # Maya order: the first input (here the Boolean's operand), then the others
    out += [o for o in history_inputs(ob) if o.get(BOOL_INPUT) and o not in out]
    return out


def delete_bool_input(ob, shells=False):
    """Delete a Boolean input and, like Maya's history, the inputs it keeps itself; an input another object's
    modifier still uses stays. ``shells`` (Delete History): the shapeless transform it leaves empty goes too."""
    inner = bool_inputs(ob)
    data = ob.data
    shell = ob.parent if ob.parent is not None and ob.parent.get(SHELL) else None
    bpy.data.objects.remove(ob)
    if data is not None and data.users == 0 and isinstance(data, bpy.types.Mesh):
        bpy.data.meshes.remove(data)
    if shells and shell is not None and not shell.children:
        bpy.data.objects.remove(shell)
    for o in inner:
        if not bool_users(o):
            delete_bool_input(o, shells)


def release_bool_input(ob):
    """A Boolean input whose node was deleted becomes an ordinary visible object again."""
    if ob.get(BOOL_INPUT) is None or bool_users(ob):
        return
    del ob[BOOL_INPUT]
    ob.display_type = 'TEXTURED'
    ob.hide_render = False
    ob.hide_viewport = False
    ob.hide_set(False)


def bool_users(ob):
    return [o for o in bpy.data.objects if o is not ob and (ob in bool_inputs(o) or any(
        md.type == 'BOOLEAN' and md.object is ob for md in getattr(o, "modifiers", ())))]


def _boolean_order(context, objs):
    """(first selected, the rest) as far as Blender knows the selection order: the active object is the last
    one picked, the others go by name."""
    active = context.view_layer.objects.active
    lead = active if active in objs else objs[-1]
    rest = sorted((o for o in objs if o is not lead), key=lambda o: o.name)
    order = rest + [lead]
    return order[0], order[1:]


# Maya 2026 Booleans that keep or drop parts of the first mesh's own surface: Slice = the Difference and the
# Intersection as two closed shells; Hole Punch = the first mesh outside the others, left open; Cut Out = the first
# mesh inside them, open; Split Edges = the first mesh cut along the intersection, nothing removed. Live like the
# others: the reader of the first input tags its faces (``BOOL_TAG``), the Boolean modifier (polyCBoolOpN) does the
# Difference / Intersection and a Geometry Nodes part (``CUT_PART``) keeps the tagged faces / adds the other shell.
CUTS = {'SLICE', 'HOLE_PUNCH', 'CUT_OUT', 'SPLIT_EDGES'}
CUT_BOOLEAN = {'SLICE': 'DIFFERENCE', 'HOLE_PUNCH': 'DIFFERENCE', 'CUT_OUT': 'INTERSECT', 'SPLIT_EDGES': 'DIFFERENCE',
               'DIFFERENCE_BA': 'DIFFERENCE'}      # Difference (B - A): the inputs swapped, the part only welds
CUT_PART = BOOL_PART + "cut"
BOOL_TAG = "allset_bool_first"
# Maya polyCBoolOp -operation of every kit Boolean (the menu's Difference (B - A) and the cuts too)
MAYA_OPS = {1: 'UNION', 2: 'DIFFERENCE', 3: 'INTERSECT', 4: 'DIFFERENCE_BA', 5: 'SLICE', 6: 'HOLE_PUNCH',
            7: 'CUT_OUT', 8: 'SPLIT_EDGES'}


def _tag_group():
    """The reader of the first input for a cut: its faces carry ``BOOL_TAG``."""
    name = BOOL_GROUP + "_tagged"
    ng = bpy.data.node_groups.get(name)
    if ng is not None and ng.bl_idname == 'GeometryNodeTree':
        return ng
    ng = bpy.data.node_groups.new(name, 'GeometryNodeTree')
    ng.interface.new_socket("Object", in_out='INPUT', socket_type='NodeSocketObject')
    ng.interface.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    gin = ng.nodes.new('NodeGroupInput')
    gout = ng.nodes.new('NodeGroupOutput')
    info = ng.nodes.new('GeometryNodeObjectInfo')
    info.transform_space = 'RELATIVE'
    tag = _store_tag(ng)
    ng.links.new(gin.outputs["Object"], info.inputs["Object"])
    ng.links.new(info.outputs["Geometry"], tag.inputs["Geometry"])
    ng.links.new(tag.outputs["Geometry"], gout.inputs["Geometry"])
    return ng


def _store_tag(ng):
    tag = ng.nodes.new('GeometryNodeStoreNamedAttribute')
    tag.data_type, tag.domain = 'BOOLEAN', 'FACE'
    tag.inputs["Name"].default_value = BOOL_TAG
    tag.inputs["Value"].default_value = True
    return tag


def _cut_group(kind):
    """The part after the Boolean modifier of a ``kind`` cut (Geometry, the first input, the cutter)."""
    name = f"{BOOL_PART}{kind.lower()}"
    ng = bpy.data.node_groups.get(name)
    if ng is not None and ng.bl_idname == 'GeometryNodeTree':
        return ng
    ng = bpy.data.node_groups.new(name, 'GeometryNodeTree')
    ng.interface.new_socket("Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket("Object", in_out='INPUT', socket_type='NodeSocketObject')
    ng.interface.new_socket("Cutter", in_out='INPUT', socket_type='NodeSocketObject')
    ng.interface.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    gin = ng.nodes.new('NodeGroupInput')
    gout = ng.nodes.new('NodeGroupOutput')
    geo = gin.outputs[0]
    if kind in {'SLICE', 'SPLIT_EDGES'}:     # the Intersection as the second shell
        first = ng.nodes.new('GeometryNodeObjectInfo')
        cutter = ng.nodes.new('GeometryNodeObjectInfo')
        first.transform_space = cutter.transform_space = 'RELATIVE'
        tag = _store_tag(ng)
        both = ng.nodes.new('GeometryNodeMeshBoolean')
        both.operation, both.solver = 'INTERSECT', 'EXACT'
        join = ng.nodes.new('GeometryNodeJoinGeometry')
        ng.links.new(gin.outputs[1], first.inputs["Object"])
        ng.links.new(gin.outputs[2], cutter.inputs["Object"])
        ng.links.new(first.outputs["Geometry"], tag.inputs["Geometry"])
        ng.links.new(tag.outputs["Geometry"], both.inputs["Mesh 2"])
        ng.links.new(cutter.outputs["Geometry"], both.inputs["Mesh 2"])
        ng.links.new(geo, join.inputs["Geometry"])
        ng.links.new(both.outputs["Mesh"], join.inputs["Geometry"])
        geo = join.outputs["Geometry"]
    if kind in {'HOLE_PUNCH', 'CUT_OUT', 'SPLIT_EDGES'}:     # only the first mesh's own surface
        read = ng.nodes.new('GeometryNodeInputNamedAttribute')
        read.data_type = 'BOOLEAN'
        read.inputs["Name"].default_value = BOOL_TAG
        other = ng.nodes.new('FunctionNodeBooleanMath')
        other.operation = 'NOT'
        drop = ng.nodes.new('GeometryNodeDeleteGeometry')
        drop.domain = 'FACE'
        ng.links.new(read.outputs["Attribute"], other.inputs[0])
        ng.links.new(geo, drop.inputs["Geometry"])
        ng.links.new(other.outputs[0], drop.inputs["Selection"])
        geo = drop.outputs["Geometry"]
    # Split Edges: weld the two halves along the cut; the others: the coincident corners the exact solver leaves
    # where an input's vertex lies on the other's edge (Maya has one vertex there)
    weld = ng.nodes.new('GeometryNodeMergeByDistance')
    weld.inputs["Mode"].default_value = 'All' if kind == 'SPLIT_EDGES' else 'Connected'
    weld.inputs["Distance"].default_value = 1e-5
    ng.links.new(geo, weld.inputs["Geometry"])
    geo = weld.outputs["Geometry"]
    ng.links.new(geo, gout.inputs["Geometry"])      # the tag stays for ``ORDER_PART``, which clears it
    return ng


def _cut_sockets(ng):
    return [i.identifier for i in ng.interface.items_tree
            if getattr(i, "in_out", "") == 'INPUT' and i.socket_type == 'NodeSocketObject']


def cut_kind(ob):
    """The cut (``CUT_BOOLEAN``) a polyCBoolOp result does, or None."""
    md = ob.modifiers.get(CUT_PART)
    if md is None or md.type != 'NODES' or md.node_group is None:
        return None
    kind = md.node_group.name[len(BOOL_PART):].upper()
    return kind if kind in CUT_BOOLEAN else None


def set_cut(res, kind):
    """Make polyCBoolOp result ``res`` do cut ``kind`` (None: none, a plain Boolean) with its first input and
    cutter as they are."""
    base = res.modifiers.get(BOOL_BASE)
    mod = next((m for m in res.modifiers if m.type == 'BOOLEAN' and not is_bool_part(m)), None)
    if base is None or mod is None:
        return
    first = base_input(base)
    part = res.modifiers.get(CUT_PART)
    base.node_group = _tag_group() if kind else _base_group()
    compat.gn_input_set(base, _socket(base.node_group), first)
    if not kind:
        if part is not None:
            res.modifiers.remove(part)
        return
    mod.operation = CUT_BOOLEAN[kind]
    if part is None:
        part = res.modifiers.new(CUT_PART, 'NODES')
        index = list(res.modifiers).index(mod) + 1
        if list(res.modifiers).index(part) != index:
            with bpy.context.temp_override(object=res):
                bpy.ops.object.modifier_move_to_index(modifier=part.name, index=index)
    part.node_group = _cut_group(kind)
    for key, value in zip(_cut_sockets(part.node_group), (first, mod.object)):
        compat.gn_input_set(part, key, value)
    if res.modifiers.get(ORDER_PART) is not None:
        set_order(res)


# Maya's polyCBoolOp lists its result in its own order (parity/probes p29-p39, a49-a52):
# - faces sorted by key = (sum of x + y + z over the face's vertices) * vertex count / 16 in Maya's axes, compared as
#   the raw bits of the float (positive keys ascending, then the negative ones by size); equal keys keep the input
#   order: the first input's faces before the others', each input's faces by (smallest vertex index, that corner's
#   place in the face), the other input's reversed for Difference / Intersection;
# - each face starts at its lexicographically smallest (x, y, z) vertex;
# - vertices and edges numbered as the faces first reach them.
# ``ORDER_PART`` (the last part of the node) puts the evaluated result in that order: it sorts the faces, rotates
# each face's corners (split, move each vertex to the next one's place, weld again by the original vertex ids) and
# sorts the vertices and edges.
ORDER_PART = BOOL_PART + "order"
_ORDER_TMP = ("allset_bool_vid", "allset_bool_rot", "allset_bool_pos")


def _order_group():
    """The Geometry Nodes group of ``ORDER_PART`` (Geometry, First, Cutter, Reverse Cutter, Y Up, UV Map)."""
    name = ORDER_PART
    ng = bpy.data.node_groups.get(name)
    if ng is not None and ng.bl_idname == 'GeometryNodeTree':
        return ng
    ng = bpy.data.node_groups.new(name, 'GeometryNodeTree')
    for sock, kind in (("Geometry", 'NodeSocketGeometry'), ("First", 'NodeSocketObject'),
                       ("Cutter", 'NodeSocketObject'), ("Reverse Cutter", 'NodeSocketBool'),
                       ("Y Up", 'NodeSocketBool'), ("UV Map", 'NodeSocketString')):
        ng.interface.new_socket(sock, in_out='INPUT', socket_type=kind)
    ng.interface.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    nodes, links = ng.nodes, ng.links

    def node(kind, inputs=(), **props):
        n = nodes.new(kind)
        for k, v in props.items():
            setattr(n, k, v)
        for key, value in inputs:
            sock = n.inputs[key]
            if isinstance(value, bpy.types.NodeSocket):
                links.new(value, sock)
            else:
                sock.default_value = value
        return n

    def math(op, a, b=0.0, c=0.0):
        return node('ShaderNodeMath', ((0, a), (1, b), (2, c)), operation=op).outputs[0]

    def compare(op, a, b, data='FLOAT'):
        n = node('FunctionNodeCompare', data_type=data, operation=op)
        sockets = [s for s in n.inputs if s.enabled]
        for sock, value in zip(sockets, (a, b)):
            if isinstance(value, bpy.types.NodeSocket):
                links.new(value, sock)
            else:
                sock.default_value = value
        if op == 'EQUAL':
            n.inputs["Epsilon"].default_value = 0.0
        return n.outputs[0]

    def switch(kind, cond, off, on):
        return node('GeometryNodeSwitch', (("Switch", cond), ("False", off), ("True", on)), input_type=kind).outputs[0]

    def on_domain(value, domain, data='FLOAT'):
        return node('GeometryNodeFieldOnDomain', ((0, value),), domain=domain, data_type=data).outputs[0]

    def at_index(value, index, domain, data='FLOAT'):
        return node('GeometryNodeFieldAtIndex', (("Value", value), ("Index", index)), domain=domain,
                    data_type=data).outputs[0]

    def face_min(value, data='FLOAT'):
        """The smallest corner value of each corner's face (a corner field)."""
        face = node('GeometryNodeFaceOfCorner').outputs["Face Index"]
        return node('GeometryNodeFieldMinAndMax', (("Value", value), ("Group Index", face)), domain='CORNER',
                    data_type=data).outputs["Min"]

    def store(geo, attr, value, domain, data):
        return node('GeometryNodeStoreNamedAttribute', (("Geometry", geo), ("Name", attr), ("Value", value)),
                    data_type=data, domain=domain).outputs[0]

    def named(attr, data):
        return node('GeometryNodeInputNamedAttribute', (("Name", attr),), data_type=data).outputs["Attribute"]

    def sort(geo, domain, weight, group=None):
        n = node('GeometryNodeSortElements', ((0, geo), (3, weight)), domain=domain)
        if group is not None:
            links.new(group, n.inputs[2])
        return n.outputs[0]

    gin = nodes.new('NodeGroupInput')
    gout = nodes.new('NodeGroupOutput')
    geo, first, cutter, reverse, yup, uv = (gin.outputs[i] for i in range(6))
    index = node('GeometryNodeInputIndex').outputs[0]
    position = node('GeometryNodeInputPosition').outputs[0]

    # Maya's axes: the world position, (x, z, -y) when the scene shows Y up
    me = node('GeometryNodeObjectInfo', (("Object", node('GeometryNodeSelfObject').outputs[0]),),
              transform_space='ORIGINAL').outputs["Transform"]
    world = node('ShaderNodeSeparateXYZ', ((0, node('FunctionNodeTransformPoint', (("Vector", position),
                                                                                    ("Transform", me))).outputs[0]),))
    mx = world.outputs[0]
    my = switch('FLOAT', yup, world.outputs[1], world.outputs[2])
    mz = switch('FLOAT', yup, world.outputs[2], math('MULTIPLY', world.outputs[1], -1.0))

    # 1. the faces: (sign, size of the key), then (input, input order)
    count = node('GeometryNodeCornersOfFace', (("Face Index", index),)).outputs["Total"]
    total = math('MULTIPLY', on_domain(math('ADD', math('ADD', mx, my), mz), 'FACE'), count)
    key = math('MULTIPLY', total, count)              # the sum * n (/ 16: a power of two, the order is the same)
    centre = on_domain(position, 'FACE', 'FLOAT_VECTOR')

    def rank(obj):
        """The input order, in input ``obj``, of the face each face's centre lies on."""
        info = node('GeometryNodeObjectInfo', (("Object", obj),), transform_space='RELATIVE').outputs["Geometry"]
        corner = node('GeometryNodeFaceOfCorner').outputs["Index in Face"]
        vert = node('GeometryNodeVertexOfCorner', (("Corner Index", index),)).outputs[0]
        own = on_domain(face_min(math('ADD', math('MULTIPLY', vert, 1024.0), corner)), 'FACE')
        near = node('GeometryNodeSampleNearest', (("Geometry", info), ("Sample Position", centre)),
                    domain='FACE').outputs[0]
        return node('GeometryNodeSampleIndex', (("Geometry", info), ("Value", own), ("Index", near)),
                    domain='FACE', data_type='FLOAT').outputs[0]

    order_a, order_b = rank(first), rank(cutter)
    # the first input's faces carry ``BOOL_TAG`` (its reader, ``set_order``), the others' not
    from_b = node('FunctionNodeBooleanMath', ((0, named(BOOL_TAG, 'BOOLEAN')),), operation='NOT').outputs[0]
    order_b = switch('FLOAT', reverse, order_b, math('MULTIPLY', order_b, -1.0))
    geo = sort(geo, 'FACE', switch('FLOAT', from_b, order_a, order_b), from_b)
    negative = compare('LESS_THAN', key, 0.0)
    geo = sort(geo, 'FACE', math('ABSOLUTE', key), negative)

    # 2. each face from its lexicographically smallest vertex
    c1 = compare('EQUAL', mx, face_min(mx))
    c2 = node('FunctionNodeBooleanMath', ((0, c1), (1, compare('EQUAL', my, face_min(switch('FLOAT', c1, 1e30, my))))),
              operation='AND').outputs[0]
    c3 = node('FunctionNodeBooleanMath', ((0, c2), (1, compare('EQUAL', mz, face_min(switch('FLOAT', c2, 1e30, mz))))),
              operation='AND').outputs[0]
    in_face = node('GeometryNodeFaceOfCorner').outputs["Index in Face"]
    start = face_min(switch('INT', c3, 1 << 30, in_face), 'INT')
    geo = store(geo, _ORDER_TMP[1], on_domain(start, 'FACE', 'INT'), 'FACE', 'INT')
    geo = store(geo, _ORDER_TMP[0], index, 'POINT', 'INT')
    geo = node('GeometryNodeSplitEdges', (("Mesh", geo),)).outputs[0]
    # every vertex now has one corner: it takes the place (and the id) of the vertex ``start`` corners on
    rot = named(_ORDER_TMP[1], 'INT')
    src = node('GeometryNodeOffsetCornerInFace', (("Corner Index", index), ("Offset", rot))).outputs[0]
    geo = store(geo, uv, at_index(named(uv, 'FLOAT_VECTOR'), src, 'CORNER', 'FLOAT_VECTOR'), 'CORNER', 'FLOAT2')
    own = node('GeometryNodeCornersOfVertex', (("Vertex Index", index),)).outputs["Corner Index"]
    src = node('GeometryNodeOffsetCornerInFace', (("Corner Index", own), ("Offset", rot))).outputs[0]
    src = node('GeometryNodeVertexOfCorner', (("Corner Index", src),)).outputs[0]
    geo = store(geo, _ORDER_TMP[0], at_index(named(_ORDER_TMP[0], 'INT'), src, 'POINT', 'INT'), 'POINT', 'INT')
    geo = store(geo, _ORDER_TMP[2], at_index(position, src, 'POINT', 'FLOAT_VECTOR'), 'POINT', 'FLOAT_VECTOR')
    # weld the copies of each original vertex: moved apart to (id, 0, 0) for it, then put back
    vid = node('ShaderNodeCombineXYZ', ((0, named(_ORDER_TMP[0], 'INT')),)).outputs[0]
    geo = node('GeometryNodeSetPosition', (("Geometry", geo), ("Position", vid))).outputs[0]
    geo = node('GeometryNodeMergeByDistance', (("Geometry", geo), ("Mode", 'All'), ("Distance", 0.25))).outputs[0]
    geo = node('GeometryNodeSetPosition', (("Geometry", geo),
                                           ("Position", named(_ORDER_TMP[2], 'FLOAT_VECTOR')))).outputs[0]

    # 3. vertices and edges as the faces first reach them
    geo = sort(geo, 'POINT', node('GeometryNodeCornersOfVertex', (("Vertex Index", index),)).outputs["Corner Index"])
    geo = sort(geo, 'EDGE', node('GeometryNodeCornersOfEdge', (("Edge Index", index),)).outputs["Corner Index"])
    for attr in _ORDER_TMP + (BOOL_TAG,):
        geo = node('GeometryNodeRemoveAttribute', (("Geometry", geo), ("Name", attr))).outputs[0]
    links.new(geo, gout.inputs[0])
    return ng


def set_order(res):
    """Give polyCBoolOp result ``res`` Maya's element order (``ORDER_PART``, its last part), with its inputs as they
    are now; returns the part or None."""
    base = res.modifiers.get(BOOL_BASE)
    mod = next((m for m in res.modifiers if m.type == 'BOOLEAN' and not is_bool_part(m)), None)
    if base is None or mod is None:
        return None
    part = res.modifiers.get(ORDER_PART)
    if part is None:
        part = res.modifiers.new(ORDER_PART, 'NODES')
        part.show_in_editmode = False
    part.node_group = _order_group()
    first, cutter = base_input(base), mod.object
    kind = cut_kind(res)
    if kind is None and base.node_group is not _tag_group():   # the first input's faces tagged (see _order_group)
        base.node_group = _tag_group()
        compat.gn_input_set(base, _socket(base.node_group), first)
    if kind == 'DIFFERENCE_BA':
        first, cutter = cutter, first
    from .. import axis_display
    uv = res.data.uv_layers.active.name if res.data.uv_layers.active is not None else ""
    if not uv and first is not None and first.type == 'MESH' and first.data.uv_layers.active is not None:
        uv = first.data.uv_layers.active.name
    keys = [i.identifier for i in part.node_group.interface.items_tree if getattr(i, "in_out", "") == 'INPUT'
            and i.socket_type != 'NodeSocketGeometry']
    values = (first, cutter, OPS.get(mod.operation, 1) != 1, axis_display.on(), uv)     # no UVs: "" stores nothing
    for key, value in zip(keys, values):
        compat.gn_input_set(part, key, value)
    return part


def drop_order(ob):
    md = ob.modifiers.get(ORDER_PART)
    if md is not None:
        ob.modifiers.remove(md)


def maya_operation(md):
    """Maya polyCBoolOp -operation of the kit Boolean modifier ``md`` (its result's cut included)."""
    kind = cut_kind(md.id_data)
    if kind is not None:
        return next(n for n, k in MAYA_OPS.items() if k == kind)
    return OPS.get(md.operation, 1)


def set_maya_operation(md, value):
    """Set the Maya -operation of a kit Boolean modifier (1-3, and 5-8 on a polyCBoolOp result)."""
    kind = MAYA_OPS.get(int(round(value)))
    ob = md.id_data
    if 'DIFFERENCE_BA' in (kind, cut_kind(ob)):      # swapping the inputs is not a live edit
        return
    if kind in CUTS:
        if ob.modifiers.get(BOOL_BASE) is not None:
            set_cut(ob, kind)
        return
    if kind in OPS:
        set_cut(ob, None)
        md.operation = kind
        if ob.modifiers.get(ORDER_PART) is not None:
            set_order(ob)


class ALLSET_OT_boolean(bpy.types.Operator):
    """Maya Booleans: select the first object, then the others; the first meets all the others together"""
    # Difference (A - B) = first minus the rest, Difference (B - A) = the rest minus the first,
    # Intersection = the part of the first inside any of the rest.
    bl_idname = "allset.boolean"
    bl_label = "Boolean"
    bl_options = {'REGISTER', 'UNDO'}

    operation: EnumProperty(items=(('UNION', "Union", ""), ('DIFFERENCE', "Difference (A - B)", ""),
                                   ('DIFFERENCE_BA', "Difference (B - A)", "Maya 2026: the others minus the first"),
                                   ('INTERSECT', "Intersection", ""),
                                   ('SLICE', "Slice", "Maya 2026: the first split into its parts outside and inside"),
                                   ('HOLE_PUNCH', "Hole Punch", "Maya 2026: the first minus the others, left open"),
                                   ('CUT_OUT', "Cut Out", "Maya 2026: the first's surface inside the others"),
                                   ('SPLIT_EDGES', "Split Edges", "Maya 2026: edges where the others cross the first")),
                          name="Operation", default='UNION')

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT' and len(_mesh_selection(context)) >= 2

    def execute(self, context):
        from . import prim_history
        history = prim_history.history_on(context)
        first, rest = _boolean_order(context, _mesh_selection(context))
        res = boolean_node(context, first, rest, self.operation, history)
        results.result(self, f"Boolean {self.operation.replace('_', ' ').title()}: {res.name}")
        return {'FINISHED'}


# --- Transfer Shading Sets ------------------------------------------------------------------------------------------
# Maya Mesh > Transfer Shading Sets (transferShadingSets, default Sample Space World, Search Method Closest Point):
# each face of the other selected meshes takes the shading group of the first mesh's face nearest its centre. Maya
# assigns them per face (the shading group then lists ``dst.f[0:399]``): ``SG_FACES`` marks such a mesh.
SG_FACES = "allset_sg_faces"


def transfer_shading_sets(context, source, targets, world=True):
    """Give each face of ``targets`` the material of ``source``'s nearest face (world space, or the objects' local
    spaces when not ``world``); returns the meshes changed."""
    from mathutils.bvhtree import BVHTree
    dg = context.evaluated_depsgraph_get()
    ev = source.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        tree = BVHTree.FromPolygons([source.matrix_world @ v.co if world else v.co.copy() for v in me.vertices],
                                    [tuple(p.vertices) for p in me.polygons])
        mats = [source.material_slots[p.material_index].material if p.material_index < len(source.material_slots)
                else None for p in me.polygons]
    finally:
        ev.to_mesh_clear()
    done = []
    for ob in targets:
        if ob.type != 'MESH' or ob is source:
            continue
        picked = []
        for p in ob.data.polygons:
            c = ob.matrix_world @ p.center if world else p.center
            _loc, _n, i, _d = tree.find_nearest(c)
            picked.append(mats[i] if i is not None else None)
        if ob.data.users > 1:
            ob.data = ob.data.copy()
        slots = list(dict.fromkeys(picked))
        ob.data.materials.clear()
        for m in slots:
            ob.data.materials.append(m)
        ob.data.polygons.foreach_set("material_index", [slots.index(m) for m in picked])
        ob.data.update()
        ob[SG_FACES] = True
        done.append(ob)
    return done


class ALLSET_OT_transfer_shading_sets(bpy.types.Operator):
    """Maya Transfer Shading Sets: select the source mesh first, then the meshes that take its shading per face"""
    bl_idname = "allset.transfer_shading_sets"
    bl_label = "Transfer Shading Sets"
    bl_options = {'REGISTER', 'UNDO'}

    sample_space: EnumProperty(name="Sample space", items=(('WORLD', "World", "Match faces where they are"),
                                                           ('LOCAL', "Local", "Match faces in each object's space")),
                               default='WORLD')

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT' and len(_mesh_selection(context)) >= 2

    def execute(self, context):
        obs = _mesh_selection(context)
        source = _first_selected(obs, context.view_layer.objects.active)
        done = transfer_shading_sets(context, source, [o for o in obs if o is not source],
                                     self.sample_space == 'WORLD')
        results.result(self, f"Transfer Shading Sets: {source.name} -> {', '.join(o.name for o in done)}")
        return {'FINISHED'}


classes = (ALLSET_OT_mirror, ALLSET_OT_combine, ALLSET_OT_separate, ALLSET_OT_boolean,
           ALLSET_OT_transfer_shading_sets)
