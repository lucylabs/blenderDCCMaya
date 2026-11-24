# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Edit Mesh > Detach, Edit Edge Flow and Wedge as bmesh edits in Edit Mode.

``detach`` splits vertices per face or edges open, ``edit_edge_flow`` moves each vertex of the selected edges to the
middle of the curve through its ring neighbours, ``edge_flow`` places each vertex on such a curve at its own position
between them (edge_loops), ``ALLSET_OT_wedge`` spins the selected faces around an edge. menu_items
re-exports them.
"""

import math

import bmesh
import bpy
from bpy.props import FloatProperty, IntProperty

from . import history_note


# --- Edit Mesh > Detach / Edit Edge Flow / Wedge ----------------------------------------------

def _edit_bm(context):
    ob = context.edit_object
    return ob, bmesh.from_edit_mesh(ob.data)


def detach(bm, mode):
    """Maya Detach of vertices (each face around a selected vertex gets its own vertex) or edges (split
    open). Returns how many elements were detached."""
    if mode == 'VERT':
        verts = [v for v in bm.verts if v.select and len(v.link_faces) > 1]
        bm.verts.index_update()
        bm.edges.index_update()
        old = {v: v.index for v in bm.verts}
        old_edges = {e: e.index for e in bm.edges}
        fans = [_fan(bm, v) for v in verts]
        for v in verts:
            bmesh.utils.vert_separate(v, list(v.link_edges))
        _split_numbering(bm, old, old_edges, verts, fans)
        return len(verts)
    if mode == 'EDGE':
        edges = [e for e in bm.edges if e.select and not e.is_boundary]
        if edges:
            bmesh.ops.split_edges(bm, edges=edges)
        return len(edges)
    return 0


def _fan(bm, v):
    """[(face, corner index)] around ``v`` in Maya's vertex -> edge order (``vertex_edges``: each edge's face where it
    leaves ``v``); None when ``v`` is no single fan."""
    from .bevel_numbering import maya_edge_ids, vertex_edges
    edges = vertex_edges(v, maya_edge_ids(bm))
    if edges is None or len(edges) != len(v.link_faces):
        return None             # an open fan (border): Blender's numbering
    leave = {lp.edge: lp for lp in v.link_loops}
    out = []
    for e in edges:
        lp = leave.get(e)
        if lp is not None:
            out.append((lp.face, list(lp.face.loops).index(lp)))
    return out


def _split_numbering(bm, old, old_edges, verts, fans):
    """Maya's polySplitVert numbering (parity 834), as if the faces left the vertex one by one: the face where the
    highest-id edge leaves a vertex keeps it; the others get the new vertices (after the old ones) in the order they
    leave: first the face that edge enters, then on around the fan (``_fan``). An edge between two faces stays with
    the face that leaves later; the earlier one gets a new edge (after the old ones, in Maya's vertex -> edge order).
    Vertices taken in index order. ``old`` / ``old_edges``: {element: index} before the split."""
    from . import maya_ids
    vkey, ekey = dict(old), dict(old_edges)
    nv, ne = len(old), len(old_edges)
    for v, fan in zip(verts, fans):
        if not fan or len(fan) < 2 or not all(f.is_valid for f, _k in fan):
            continue
        at = [f.loops[k].vert for f, k in fan]
        vkey[at[0]] = old[v]
        order = [len(fan) - 1] + list(range(1, len(fan) - 1))
        rank = {i: r for r, i in enumerate(order)}
        rank[0] = len(fan)
        for i in order:
            if at[i] is not at[0]:
                vkey[at[i]] = nv
                nv += 1
        for i in range(len(fan)):
            # edge i leaves the vertex in face i and enters it in face i - 1
            f, k = fan[i]
            g, j = fan[i - 1]
            mine, theirs = f.loops[k].edge, g.loops[j].link_loop_prev.edge
            if mine is theirs:
                continue
            first, later = (mine, theirs) if rank[i] < rank[(i - 1) % len(fan)] else (theirs, mine)
            idx = old_edges.get(first, old_edges.get(later))
            ekey[later] = idx
            ekey[first] = ne
            ne += 1
    maya_ids.reorder(bm, vkey, ekey, None)


class ALLSET_OT_detach(bpy.types.Operator):
    """Detach the selected components: vertices split per face, edges split open, faces become their own
    shell (Maya Edit Mesh > Detach)"""
    bl_idname = "allset.detach"
    bl_label = "Detach"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.mode == 'EDIT_MESH'

    def execute(self, context):
        ob, bm = _edit_bm(context)
        mode = context.tool_settings.mesh_select_mode
        if mode[2]:
            if not any(f.select for f in bm.faces):
                self.report({'WARNING'}, "No vertices or edges selected to detach.")
                return {'CANCELLED'}
            bpy.ops.mesh.split()
            return {'FINISHED'}
        n = detach(bm, 'VERT' if mode[0] else 'EDGE')
        if not n:
            self.report({'WARNING'}, "No vertices or edges selected to detach.")   # Maya's warning
            return {'CANCELLED'}
        bmesh.update_edit_mesh(ob.data)
        return {'FINISHED'}


def _across(v, e, border=False):
    """The edge of ``v`` opposite ``e`` in a 4-edge vertex (the next edge of the ring), or None. With ``border``, a
    border edge ``e`` at a 3-edge border vertex continues along the other border edge."""
    if border and len(v.link_edges) == 3 and e.is_boundary:
        others = [x for x in v.link_edges if x is not e and x.is_boundary]
        return others[0] if len(others) == 1 else None
    if len(v.link_edges) != 4:
        return None
    faces = set(e.link_faces)
    others = [x for x in v.link_edges if x is not e and not (set(x.link_faces) & faces)]
    return others[0] if len(others) == 1 else None


def _ring_ends(v, selected):
    """((a, a2), (b, b2)) for vertex ``v`` of the selected edges: its two ring neighbours (along the edges not
    selected) and the vertex beyond each one along the ring (None at a pole or a border corner), or None when ``v``
    has not exactly two ring edges."""
    ring = [x for x in v.link_edges if x not in selected]
    if len(ring) != 2:
        return None
    ends = []
    for x in ring:
        a = x.other_vert(v)
        nxt = _across(a, x, border=True)
        ends.append((a.co.copy(), nxt.other_vert(a).co.copy() if nxt else None))
    return ends


def _flow_offset(a, a2, b, b2):
    """How far the middle of the flow curve between ``a`` and ``b`` lies from the middle of the straight edge: a
    cubic Hermite curve whose tangent at a runs along the ring edge coming into a from beyond (a2 -> a), at b along
    the edge going on from b (b -> b2), both 0.7 x |ab| long; a side with no edge beyond runs along ab itself."""
    chord = b - a
    if chord.length_squared < 1e-18:
        return None
    u = chord.normalized()
    ta = (a - a2).normalized() if a2 is not None and (a - a2).length_squared > 1e-18 else u
    tb = (b2 - b).normalized() if b2 is not None and (b2 - b).length_squared > 1e-18 else u
    return (ta - tb) * (0.7 * chord.length / 8.0)       # Hermite at t = 0.5: (a + b) / 2 + (ma - mb) / 8


def edge_flow(bm, edges, flow=1.0):
    """Insert / Offset Edge Loop with edge flow: each vertex of the new edges, at fraction t from ring neighbour a to
    b, moves off the straight edge by 4 t (1 - t) x ``flow`` x the flow curve's offset at the middle
    (``_flow_offset``): the full offset halfway, none at the ends. Returns the number of moved vertices."""
    selected = set(edges)
    moves = {}
    for v in {v for e in edges for v in e.verts}:
        ends = _ring_ends(v, selected)
        if ends is None:
            continue
        (a, a2), (b, b2) = ends
        da, db = (v.co - a).length, (v.co - b).length
        off = _flow_offset(a, a2, b, b2)
        if da + db < 1e-9 or off is None:
            continue
        t = da / (da + db)
        moves[v] = a.lerp(b, t) + off * (4.0 * t * (1.0 - t) * flow)
    for v, co in moves.items():
        v.co = co
    return len(moves)


def edit_edge_flow(bm, edges, flow=1.0):
    """Maya Edit Edge Flow: each vertex of the selected edges moves to the middle of the flow curve between its two
    ring neighbours (``_flow_offset``; a border edge continues along the border), the offset scaled by ``flow``
    (0 = the middle of the straight edge). Returns the number of moved vertices."""
    selected = set(edges)
    moves = {}
    for v in {v for e in edges for v in e.verts}:
        ends = _ring_ends(v, selected)
        if ends is None:
            continue
        (a, a2), (b, b2) = ends
        off = _flow_offset(a, a2, b, b2)
        if off is not None:
            moves[v] = (a + b) * 0.5 + off * flow
    for v, co in moves.items():
        v.co = co
    return len(moves)


class ALLSET_OT_edge_flow(bpy.types.Operator):
    """Move the selected edges so they follow the curvature of the surrounding surface
    (Maya Edit Mesh > Edit Edge Flow)"""
    bl_idname = "allset.edge_flow"
    bl_label = "Edit Edge Flow"
    bl_options = {'REGISTER', 'UNDO'}

    flow: FloatProperty(name="Edge Flow", default=1.0, soft_min=-1.0, soft_max=2.0,
                        description="Maya adjustEdgeFlow: 1 follows the curvature, 0 is straight")

    @classmethod
    def poll(cls, context):
        return context.mode == 'EDIT_MESH'

    def execute(self, context):
        for ob in context.objects_in_mode:
            bm = bmesh.from_edit_mesh(ob.data)
            edit_edge_flow(bm, [e for e in bm.edges if e.select], self.flow)
            bmesh.update_edit_mesh(ob.data)
        return {'FINISHED'}


def wedge_face(bm, f, hinge, angle, divisions):
    """Maya polyWedgeFace of face ``f`` about its edge ``hinge``: the face turns by ``angle`` towards its normal, its
    other corners leave arcs of ``divisions`` steps; the sides between two arcs are quad strips, those at the hinge
    triangle fans (the hinge's corners stay single). Maya ids: the face keeps its id (and its corner order); new
    points arc by arc (corner order), new edges: the arcs, the strips' rungs, the fans' spokes; new faces: strips and
    fans in corner order. Returns 1 when done."""
    from mathutils import Matrix
    from . import maya_ids
    corners = [lp.vert for lp in f.loops]
    a, b = hinge.verts
    if a not in corners or b not in corners or len(corners) < 3:
        return 0
    k = max(1, int(divisions))
    axis = (b.co - a.co).normalized()
    side = f.calc_center_median() - a.co
    if axis.cross(side).dot(f.normal) < 0:          # the face turns towards its normal (away from the mesh)
        axis = -axis
    for seq in (bm.verts, bm.edges, bm.faces):
        seq.index_update()
    fid = f.index
    n_v, n_e, n_f = len(bm.verts), len(bm.edges), len(bm.faces)
    old_v = {v: v.index for v in bm.verts}
    old_e = {e: e.index for e in bm.edges}
    old_f = {g: g.index for g in bm.faces}
    arcs = {}
    for v in corners:
        if v is a or v is b:
            continue
        col = [v]
        for j in range(1, k + 1):
            rot = Matrix.Translation(a.co) @ Matrix.Rotation(angle * j / k, 4, axis) @ Matrix.Translation(-a.co)
            col.append(bm.verts.new(rot @ v.co))
        arcs[v] = col
    new_e = []

    def edge(x, y):
        e = bm.edges.get((x, y))
        if e is None:
            e = bm.edges.new((x, y))
            new_e.append(e)
        return e
    for v in corners:
        if v in arcs:
            for j in range(k):
                edge(arcs[v][j], arcs[v][j + 1])
    n = len(corners)
    sides = [(corners[i], corners[(i + 1) % n]) for i in range(n)]
    hinge_ends = {a, b}
    for u, w in sides:
        if u in arcs and w in arcs:
            for j in range(1, k + 1):
                edge(arcs[u][j], arcs[w][j])
    for u, w in sides:
        if {u, w} == hinge_ends:
            continue
        if w in hinge_ends:
            for j in range(1, k + 1):
                edge(arcs[u][j], w)
        elif u in hinge_ends:
            for j in range(1, k + 1):
                edge(arcs[w][j], u)
    flags = (f.material_index, f.smooth)
    made = []
    for u, w in sides:
        if {u, w} == hinge_ends:
            continue
        for j in range(k):
            if u in arcs and w in arcs:
                made.append(bm.faces.new((arcs[u][j], arcs[w][j], arcs[w][j + 1], arcs[u][j + 1]), f))
            elif w in hinge_ends:
                made.append(bm.faces.new((arcs[u][j], w, arcs[u][j + 1]), f))
            else:
                made.append(bm.faces.new((u, arcs[w][j], arcs[w][j + 1]), f))
    top = bm.faces.new([arcs[v][k] if v in arcs else v for v in corners], f)
    for new, old in zip(top.loops, f.loops):
        new.copy_from(old)
    top.select = f.select
    bm.faces.remove(f)
    for g in made + [top]:
        g.material_index, g.smooth = flags
    vkey = dict(old_v)
    for i, v in enumerate(x for col in arcs.values() for x in col[1:]):
        vkey[v] = n_v + i
    ekey = dict(old_e)
    ekey.update({e: n_e + i for i, e in enumerate(new_e)})
    fkey = {g: i for g, i in old_f.items() if g.is_valid}
    fkey[top] = fid
    fkey.update({g: n_f + i for i, g in enumerate(made)})
    maya_ids.reorder(bm, vkey, ekey, fkey)
    bm.normal_update()
    return 1


@history_note.node("polyWedgeFace")
class ALLSET_OT_wedge(bpy.types.Operator):
    """Sweep the selected faces around one of their edges (the active edge) (Maya Edit Mesh > Wedge)"""
    bl_idname = "allset.wedge"
    bl_label = "Wedge"
    bl_options = {'REGISTER', 'UNDO'}

    angle: FloatProperty(name="Wedge Angle", default=90.0, min=-360.0, max=360.0)
    divisions: IntProperty(name="Divisions", default=4, min=1, max=256)

    @classmethod
    def poll(cls, context):
        return context.mode == 'EDIT_MESH'

    def execute(self, context):
        ob, bm = _edit_bm(context)
        faces = [f for f in bm.faces if f.select]
        edge = bm.select_history.active
        if not isinstance(edge, bmesh.types.BMEdge):
            edge = next((e for e in bm.edges if e.select and e.is_boundary is False
                         and sum(f.select for f in e.link_faces) == 1), None)
        if not faces or edge is None:
            self.report({'WARNING'}, "No faces selected to wedge. Select faces and one or more edges from the "
                                     "selected faces to wedge about.")   # Maya's warning
            return {'CANCELLED'}
        done = 0
        for f in faces:
            hinge = edge if edge in f.edges else next((e for e in f.edges if e.select and e is not edge
                                                       and sum(x.select for x in e.link_faces) == 1), None)
            if hinge is not None and f.is_valid:
                done += wedge_face(bm, f, hinge, math.radians(self.angle), self.divisions)
        if not done:
            self.report({'WARNING'}, "No faces selected to wedge. Select faces and one or more edges from the "
                                     "selected faces to wedge about.")
            return {'CANCELLED'}
        bmesh.update_edit_mesh(ob.data)
        return {'FINISHED'}
