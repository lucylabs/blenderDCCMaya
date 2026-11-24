# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Mesh > Unsmooth (polyUnsmooth): one Catmull-Clark level taken back off a smoothed mesh, as Maya does it.

- The smoothed mesh's points sort into Maya's three kinds: the old corners, the edge points (every mesh edge joins an
  edge point to a corner or a face point) and the face points (across each quad from a corner). The corner kind is
  the one holding the lowest-numbered point of each shell (Maya's polySmooth numbers the old points first).
- Each face point gives back one face through the corners across its quads, in the quads' winding; the corners keep
  their smoothed positions (Maya doesn't move them back) and their numbers; each corner of a new face takes the
  loop data (UVs, colours) of that corner in its quad, so the UV layout is the one before the smooth. An edge takes the
  flags (hard, crease, seam) of the half next to its first corner.
- Faces in the order of their first quad, each starting at that quad's corner; edges as the faces make them.
- A mesh that isn't one smoothing level (a triangle, a point of two kinds) is left as it is.

``ALLSET_OT_unsmooth`` (Mesh > Unsmooth) leaves Maya's polyUnsmoothN in Channel Box INPUTS (history_note).
"""

import bmesh
import bpy
from bpy.props import IntProperty

from . import history_note


def _two_colour(starts, neighbours):
    """{vertex: 0 / 1} so that ``neighbours(v)`` always differ, each shell started at its first ``starts`` vertex
    (colour 0); None when that can't be done."""
    colour = {}
    for s in starts:
        if s in colour:
            continue
        colour[s] = 0
        stack = [s]
        while stack:
            v = stack.pop()
            for w in neighbours(v):
                if w not in colour:
                    colour[w] = 1 - colour[v]
                    stack.append(w)
                elif colour[w] == colour[v]:
                    return None
    return colour


def _kinds(bm):
    """(corners, face points) of a once-smoothed mesh, or None."""
    if not bm.faces or any(len(f.verts) != 4 for f in bm.faces):
        return None
    verts = sorted((v for v in bm.verts if v.link_faces), key=lambda v: v.index)
    side = _two_colour(verts, lambda v: [e.other_vert(v) for e in v.link_edges])
    if side is None:
        return None
    # across each quad: corner <-> face point (side 0), edge point <-> edge point (side 1)
    diag = {}
    for f in bm.faces:
        vs = [lp.vert for lp in f.loops]
        if side[vs[0]] == side[vs[1]]:
            return None
        for a, b in ((vs[0], vs[2]), (vs[1], vs[3])):
            if side[a] == 0:
                diag.setdefault(a, []).append(b)
                diag.setdefault(b, []).append(a)
    kind = _two_colour([v for v in verts if side[v] == 0], lambda v: diag.get(v, ()))
    if kind is None:
        return None
    corners = {v for v in verts if side[v] == 0 and kind[v] == 0}
    centres = [v for v in verts if side[v] == 0 and kind[v] == 1]
    return corners, centres


def _ring(centre):
    """The corner loops around face point ``centre`` in the face winding (each quad's corner across from it), the
    first quad = the lowest-numbered one; None when the quads don't close around it."""
    quads = sorted(centre.link_faces, key=lambda f: f.index)
    first = quads[0]
    out, f = [], first
    while True:
        lc = next(lp for lp in f.loops if lp.vert is centre)
        out.append(lc.link_loop_next.link_loop_next)
        # the next quad around shares this quad's edge between the centre and the edge point before it
        nxt = lc.link_loop_prev.link_loop_radial_next
        if nxt is lc.link_loop_prev or nxt.face is f:
            return None
        f = nxt.face
        if f is first:
            break
        if len(out) > len(quads):
            return None
    return out if len(out) == len(quads) else None


def unsmooth_once(bm):
    """One Unsmooth level on ``bm``; True when the mesh changed."""
    bm.verts.index_update()
    bm.faces.index_update()
    found = _kinds(bm)
    if found is None:
        return False
    corners, centres = found
    rings = []
    for c in centres:
        ring = _ring(c)
        if ring is None or len(ring) < 3:
            return False
        rings.append((min(f.index for f in c.link_faces), ring))
    rings.sort(key=lambda r: r[0])
    old_verts = {v: v.index for v in bm.verts if v in corners}
    made = []
    for _i, ring in rings:
        vs = [lp.vert for lp in ring]
        if len(set(vs)) != len(vs):
            return False
        made.append((vs, ring))
    new_faces = []
    for vs, ring in made:
        # each edge first, in the face's corner order (bmesh would make the closing edge first)
        for i, v in enumerate(vs):
            w = vs[(i + 1) % len(vs)]
            if bm.edges.get((v, w)) is None:
                e = bm.edges.new((v, w))
                half = ring[i].edge            # corner -> edge point, the first half of the old edge
                e.copy_from(half)
        nf = bm.faces.new(vs, ring[0].face)
        for lp, src in zip(nf.loops, ring):
            lp.copy_from(src)
        new_faces.append(nf)
    edge_order = {}
    for f in new_faces:
        for lp in f.loops:
            edge_order.setdefault(lp.edge, len(edge_order))
    drop = [v for v in bm.verts if v not in corners]
    bmesh.ops.delete(bm, geom=drop, context='VERTS')
    from . import maya_ids
    maya_ids.reorder(bm, old_verts, edge_order, {f: i for i, f in enumerate(new_faces)})
    return True


def unsmooth(bm, levels=1):
    """Maya polyUnsmooth -divisionLevels ``levels`` on ``bm``; returns how many levels came off."""
    done = 0
    for _ in range(max(0, int(levels))):
        if not unsmooth_once(bm):
            break
        done += 1
    if done:
        bm.normal_update()
    return done


@history_note.node("polyUnsmooth")
class ALLSET_OT_unsmooth(bpy.types.Operator):
    """Take smoothing levels back off the selected meshes (Maya Mesh > Unsmooth): the corners stay where the smooth
    put them, the faces and UVs are the ones before it"""
    bl_idname = "allset.unsmooth"
    bl_label = "Unsmooth"
    bl_options = {'REGISTER', 'UNDO'}

    division_levels: IntProperty(name="Division levels", default=1, min=1, max=4,
                                 description="How many smoothing levels to take off (Maya Division levels)")

    @classmethod
    def poll(cls, context):
        if context.mode == 'EDIT_MESH':
            return True
        return context.mode == 'OBJECT' and any(o.type == 'MESH' for o in context.selected_objects)

    def execute(self, context):
        done = 0
        if context.mode == 'EDIT_MESH':
            for ob in context.objects_in_mode_unique_data:
                if ob.type != 'MESH':
                    continue
                bm = bmesh.from_edit_mesh(ob.data)
                if unsmooth(bm, self.division_levels):
                    done += 1
                    bmesh.update_edit_mesh(ob.data)
        else:
            seen = set()
            for ob in context.selected_objects:
                if ob.type != 'MESH' or ob.data in seen:
                    continue
                seen.add(ob.data)
                bm = bmesh.new()
                bm.from_mesh(ob.data)
                if unsmooth(bm, self.division_levels):
                    done += 1
                    bm.to_mesh(ob.data)
                    ob.data.update()
                bm.free()
        if not done:
            self.report({'WARNING'}, "Unsmooth: the mesh is not a smoothed mesh")
            return {'CANCELLED'}
        return {'FINISHED'}


classes = (ALLSET_OT_unsmooth,)
