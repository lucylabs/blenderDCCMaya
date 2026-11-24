# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Mesh > Triangulate (polyTriangulate): real triangles in the mesh, with a polyTriangulate history node.

The kit's Triangulate was a Triangulate modifier: the mesh kept its quads, so Flip Triangle Edge and Quadrangulate
saw no triangles. Like Maya the faces are split now and the node is a kit record (operators/extrude_record.py: the
last kit node, Channel Box INPUTS, no attributes; the creation node stays listed below it).

Maya's order (cube, plane): each face becomes its triangles in place, the triangles of face i right after those of
face i - 1; a quad [a, b, c, d] splits along b-d into [a, b, d], [d, b, c]; the new diagonal edges come after the
old edges, in face order. A convex n-gon [v0 .. vn-1] is a fan from its last corner: [v0, v1, vn-1], [v1, v2, vn-1], ...
(Maya's Fill Hole cap then Triangulate; the quad rule is the same fan). Other polygons: Blender's Beauty triangulation, their triangles kept
together in face order (Maya's own split of a concave n-gon is not matched).
"""

import bmesh
import bpy

from . import extrude

_SRC = ".allset_tri_src"


def _targets(bm):
    faces = [f for f in bm.faces if f.select]
    return faces or list(bm.faces)


def _convex(f):
    """``f`` is a convex polygon (every corner turns the same way about its normal)."""
    n = f.normal
    vs = [lp.vert.co for lp in f.loops]
    k = len(vs)
    return all((vs[i] - vs[i - 1]).cross(vs[(i + 1) % k] - vs[i]).dot(n) > 1e-9 for i in range(k))


def _split_quad(bm, f):
    """[a, b, d], [d, b, c] in place of quad ``f`` (face data and corner data such as UVs kept); an n-gon: the fan
    [v0, v1, vn-1], [v1, v2, vn-1], ..."""
    vs = [lp.vert for lp in f.loops]
    n = len(vs)
    tris = ((0, 1, 3), (3, 1, 2)) if n == 4 else [(k, k + 1, n - 1) for k in range(n - 2)]
    ret = bmesh.ops.duplicate(bm, geom=[f])
    dup = next(g for g in ret["geom"] if isinstance(g, bmesh.types.BMFace))
    vmap = ret["vert_map"]
    flags = (f.smooth, f.material_index, f.select, f.hide)
    bm.faces.remove(f)
    src = {lp.vert: lp for lp in dup.loops}
    made = []
    for tri in tris:
        g = bm.faces.new([vs[i] for i in tri], dup)
        g.smooth, g.material_index, g.select, g.hide = flags
        for lp in g.loops:
            lp.copy_from(src[vmap[lp.vert]])
        made.append(g)
    bmesh.ops.delete(bm, geom=list(dup.verts), context='VERTS')
    return made


def triangulate(bm, faces):
    """Split ``faces`` into triangles in Maya's order (see the module doc). Returns the vertices of the new
    triangles."""
    bm.faces.index_update()
    bm.edges.index_update()
    targets = sorted({f.index for f in faces if f.is_valid and len(f.verts) > 3})
    # adding a layer invalidates element references: collect them after it
    lay = bm.faces.layers.int.new(_SRC)
    old_edges = {e: e.index for e in bm.edges}
    for f in bm.faces:
        f[lay] = f.index + 1
    bm.faces.ensure_lookup_table()
    targets = [bm.faces[i] for i in targets]
    quads = [f for f in targets if len(f.verts) == 4 or _convex(f)]
    others = [f for f in targets if f not in quads]
    rank = {}
    count = 0
    for f in quads:
        key = f[lay]
        for k, g in enumerate(_split_quad(bm, f)):
            rank[g] = (key, k)
        count += 1
    if others:
        ret = bmesh.ops.triangulate(bm, faces=others, quad_method='BEAUTY', ngon_method='BEAUTY')
        per = {}
        for g in ret["faces"]:
            key = g[lay]
            per[key] = per.get(key, 0) + 1
            rank[g] = (key, per[key])
        count += len(others)
    made = {v for g in rank if g.is_valid for v in g.verts}       # before the sort moves faces under the references
    if count:
        order = sorted(bm.faces, key=lambda g: rank.get(g, (g[lay], 0)))     # (source face, triangle)
        frank = {g: i for i, g in enumerate(order)}
        bm.faces.sort(key=lambda g: frank[g])
        bm.faces.index_update()
        bm.faces.ensure_lookup_table()
        erank = {e: n for n, e in enumerate(sorted((e for e in bm.edges if e in old_edges),
                                                   key=lambda e: old_edges[e]))}
        for f in bm.faces:
            for lp in f.loops:
                if lp.edge not in erank:
                    erank[lp.edge] = len(erank)
        if len(erank) == len(bm.edges):
            bm.edges.sort(key=lambda e: erank[e])
            bm.edges.index_update()
    bm.verts.index_update()
    tracked = [v.index for v in made]
    bm.faces.layers.int.remove(bm.faces.layers.int[_SRC])
    bm.verts.ensure_lookup_table()
    return [bm.verts[i] for i in tracked]


def _build(bm, params, unit):
    faces = _targets(bm)
    if not any(len(f.verts) > 3 for f in faces):
        return []
    made = triangulate(bm, faces)
    bm.normal_update()
    return made


TRIANGULATE = extrude.add_spec(extrude.Spec(
    'TRIANGULATE', "polyTriangulate", (), {}, {}, {}, None, "triangulate", _build, in_view=False))


class ALLSET_OT_triangulate(bpy.types.Operator):
    """Split the selected faces (component mode) or the selected meshes into triangles (Maya Mesh > Triangulate,
    a polyTriangulate node in Channel Box INPUTS)"""
    bl_idname = "allset.triangulate"
    bl_label = "Triangulate"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        if context.mode == 'EDIT_MESH':
            return True
        return context.mode == 'OBJECT' and any(o.type == 'MESH' for o in context.selected_objects)

    def execute(self, context):
        from . import units
        unit = units.maya_unit(context.scene)
        done = 0
        if context.mode == 'EDIT_MESH':
            for ob in context.objects_in_mode_unique_data:
                if ob.type != 'MESH':
                    continue
                bm = bmesh.from_edit_mesh(ob.data)
                if extrude.record_new(context, ob, bm, TRIANGULATE, {}, unit) is not None:
                    done += 1
            return {'FINISHED'} if done else {'CANCELLED'}
        seen = set()
        for ob in context.selected_objects:
            if ob.type != 'MESH' or ob.data in seen:
                continue
            seen.add(ob.data)
            if extrude.record_object(context, ob, TRIANGULATE, {}, unit) is not None:
                done += 1
        return {'FINISHED'} if done else {'CANCELLED'}


classes = (ALLSET_OT_triangulate,)
