# SPDX-License-Identifier: GPL-3.0-or-later
"""Edit Mesh > Spin Edge Forward / Backward (Maya's polySpinEdge) with Maya's numbering.

An inner edge between two faces turns one step around the hole the two faces make: Forward moves each of its ends to
the next corner of the face on its other side (the face winding), Backward to the previous one. Like Maya the edge
keeps its id with its ends in that order, the face in which the edge ran from its first to its second vertex keeps
its id and starts at the new edge's first end, the other face keeps its id and starts at the second end (parity
680 / 681, Maya 2027). Blender's own Rotate Edge turns the other way round and renumbers the faces.
"""

import bmesh
import bpy
from bpy.props import BoolProperty, IntProperty

from . import history_note


def _rotated(face, start):
    vs = [lp.vert for lp in face.loops]
    i = vs.index(start)
    return vs[i:] + vs[:i]


def spin_one(bm, e, reverse=False):
    """Spin edge ``e`` of ``bm`` once (indices must be up to date); returns the new edge or None (a border or
    non-manifold edge, or a spin onto an edge that already exists)."""
    if len(e.link_faces) != 2:
        return None
    a, b = e.verts
    fa = fb = None
    for lp in e.link_loops:
        if lp.vert is a:
            fa = lp.face
        else:
            fb = lp.face
    if fa is None or fb is None:
        return None
    sa = _rotated(fa, b)            # b ... a
    sb = _rotated(fb, a)            # a ... b
    if len(set(sa) | set(sb)) != len(sa) + len(sb) - 2:
        return None
    ring = sa + sb[1:-1]            # the hole's corners: fa from b round to a, then fb on to before b
    if reverse:
        p, q = sa[-2], sb[-2]
    else:
        p, q = sb[1], sa[1]
    if p is q or any(x.other_vert(p) is q for x in p.link_edges):
        return None
    n = len(ring)

    def from_(start, stop):
        i = ring.index(start)
        out = []
        while ring[i % n] is not stop:
            out.append(ring[i % n])
            i += 1
        return out
    new_a = [p] + from_(q, p)
    new_b = [q] + from_(p, q)
    corners = {}
    for f in (fb, fa):              # fa wins for a corner in both
        for lp in f.loops:
            corners[(f is fa, lp.vert)] = lp
            corners.setdefault((f is not fa, lp.vert), lp)
    ids = (fa.index, fb.index, e.index)
    made = []
    for verts, old, is_a in ((new_a, fa, True), (new_b, fb, False)):
        nf = bm.faces.new(verts, old)
        for lp in nf.loops:
            src = corners.get((is_a, lp.vert))
            if src is not None:
                lp.copy_from(src)
        nf.select = old.select
        made.append(nf)
    sel = e.select
    bm.faces.remove(fa)
    bm.faces.remove(fb)
    bm.edges.remove(e)
    ne = next(x for x in p.link_edges if x.other_vert(p) is q)
    ne.select = sel
    from . import maya_ids
    ekey = {x: x.index for x in bm.edges if x is not ne}
    ekey[ne] = ids[2]
    fkey = {f: f.index for f in bm.faces if f not in made}
    fkey[made[0]], fkey[made[1]] = ids[0], ids[1]
    maya_ids.reorder(bm, None, ekey, fkey)
    for f in made:
        f.normal_update()
    return ne


def spin(bm, edge_ids, reverse=False, times=1):
    """Spin the edges ``edge_ids`` (in order) ``times`` times each (negative: the other way); returns how many
    turned."""
    if times < 0:
        reverse, times = not reverse, -times
    done = 0
    for k in edge_ids:
        for _ in range(times):
            for seq in (bm.verts, bm.edges, bm.faces):
                seq.index_update()
                seq.ensure_lookup_table()
            if not 0 <= k < len(bm.edges) or spin_one(bm, bm.edges[k], reverse) is None:
                break
            done += 1
    bm.edges.index_update()
    return done


@history_note.node("polySpinEdge")
class ALLSET_OT_spin_edge(bpy.types.Operator):
    """Turn the selected inner edges one step around their two faces (Maya Edit Mesh > Spin Edge Forward /
    Backward, polySpinEdge)"""
    bl_idname = "allset.spin_edge"
    bl_label = "Spin Edge"
    bl_options = {'REGISTER', 'UNDO'}

    # hidden: a key / menu command opens no Adjust Last Operation panel (tests/test_step147_undo.py)
    reverse: BoolProperty(name="Reverse", default=False, options={'HIDDEN'},
                          description="Spin backward, against the face winding (Maya Spin Edge Backward)")
    offset: IntProperty(name="Offset", default=1, options={'HIDDEN'},
                        description="How many steps each edge turns (Maya -offset)")

    @classmethod
    def poll(cls, context):
        return context.mode == 'EDIT_MESH'

    def execute(self, context):
        done = 0
        for ob in context.objects_in_mode_unique_data:
            if ob.type != 'MESH':
                continue
            bm = bmesh.from_edit_mesh(ob.data)
            bm.edges.index_update()
            ids = [e.index for e in bm.edges if e.select]
            if ids and spin(bm, ids, self.reverse, self.offset):
                done += 1
                bmesh.update_edit_mesh(ob.data)
        if not done:
            self.report({'WARNING'}, "Select inner edges to spin.")
            return {'CANCELLED'}
        return {'FINISHED'}


classes = (ALLSET_OT_spin_edge,)
