# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Mesh > Smooth as real Catmull-Clark geometry on the selected faces or meshes (``smooth``, ``smooth_targets``),
kept as an editable ``polySmoothFace`` history node: ``SMOOTH`` is its extrude_spec.Spec (made once, at import),
``allset.smooth`` records it, ``allset.smooth_edit`` changes its Divisions from Channel Box INPUTS. The Smooth option
window runs ``allset.smooth`` (option_windows_basic.py). Imported through poly_maya.py.
"""

import bmesh
import bpy

from .. import undo_steps


# --- Smooth ------------------------------------------------------------------------------------
# Smooth with the menu's default options (divisions 1, continuity 1, keep border / selection border,
# OpenSubdiv "sharp edges and corners"): Catmull-Clark on the chosen faces. A vertex moves
# only when all its faces are smoothed (mesh-border vertices along the border curve, corners stay); edges between two
# smoothed faces get the Catmull-Clark edge point, other edges their midpoint. Unsmoothed neighbours keep the new
# midpoints as extra vertices (Maya's n-gons).

def _smooth_once(bm, faces, continuity=1.0, linear=False, keep_hard=False):
    from mathutils import Vector
    bm.faces.index_update()
    bm.edges.index_update()
    bm.verts.index_update()
    whole = len(faces) == len(bm.faces)
    counts = (len(bm.verts), len(bm.edges), len(bm.faces))
    S = set(faces)
    fp = {f: f.calc_center_median() for f in S}
    edges = {e for f in S for e in f.edges}
    crease = bm.edges.layers.float.get("crease_edge")
    vcrease = bm.verts.layers.float.get("crease_vert")
    # Maya creases (OpenSubdiv semi-sharp rules): sharpness = 10 c^2 of Blender's crease c (polyCrease -v 2 stays
    # sharp for 2 levels); each level the halves of a creased edge keep sharpness - 1
    sharp = {e: 10.0 * e[crease] ** 2 for e in edges} if crease is not None else {}
    # Keep Hard Edges (Maya: "vertices on hard edges are not modified"): a hard edge stays a sharp line (its
    # midpoint), its vertices stay put
    hard = {e for e in edges if not e.smooth} if keep_hard else set()
    for e in hard:
        sharp[e] = float("inf")
    ep = {}
    for e in edges:
        a, b = e.verts[0].co, e.verts[1].co
        lf = e.link_faces
        if len(lf) == 2 and lf[0] in S and lf[1] in S:
            ep[e] = (a + b + fp[lf[0]] + fp[lf[1]]) / 4.0
            w = min(1.0, sharp.get(e, 0.0))
            if w > 0.0:
                ep[e] = ep[e].lerp((a + b) / 2.0, w)
        else:
            ep[e] = (a + b) / 2.0
    vp = {}
    for v in {v for f in S for v in f.verts}:
        lf = v.link_faces
        if not all(f in S for f in lf):
            continue
        if v.is_boundary:
            border = [e for e in v.link_edges if e.is_boundary]
            if len(border) == 2 and len(lf) > 1:
                o = [e.other_vert(v).co for e in border]
                vp[v] = v.co * 0.75 + (o[0] + o[1]) * 0.125
            continue
        n = len(v.link_edges)
        q = sum((fp[f] for f in lf), Vector()) / len(lf)
        r = sum(((e.verts[0].co + e.verts[1].co) / 2.0 for e in v.link_edges), Vector()) / n
        vp[v] = (q + 2.0 * r + (n - 3) * v.co) / n
        creased = [e for e in v.link_edges if sharp.get(e, 0.0) > 0.0]
        corner = 10.0 * v[vcrease] ** 2 if vcrease is not None else 0.0
        if hard and any(e in hard for e in v.link_edges):
            corner = float("inf")
        if corner > 0.0 or len(creased) > 2:          # a corner: stays (blended below sharpness 1)
            w = min(1.0, corner if corner > 0.0 else sum(sharp[e] for e in creased) / len(creased))
            vp[v] = vp[v].lerp(v.co.copy(), w)
        elif len(creased) == 2:                        # a crease: along its two edges
            o = [e.other_vert(v).co for e in creased]
            w = min(1.0, (sharp[creased[0]] + sharp[creased[1]]) / 2.0)
            vp[v] = vp[v].lerp(v.co * 0.75 + (o[0] + o[1]) * 0.125, w)
    uv_layers = list(bm.loops.layers.uv)
    plan = []
    for f in sorted(S, key=lambda f: f.index):       # Maya: face points in the old face order
        loops = list(f.loops)
        uvs = [[lp[layer].uv.copy() for layer in uv_layers] for lp in loops]
        plan.append((f, [lp.vert for lp in loops], [lp.edge for lp in loops], uvs))
    # Maya's polySmooth numbering: old edge k becomes edges 2k (first vertex - edge point) and 2k + 1 (edge point -
    # second vertex); the edges inside each old face follow, face by face, centre to edge point in the face's
    # loop order. The faces of one old face start at its second corner: (edge point i, corner i + 1, edge point
    # i + 1, centre).
    edge_key = {e: 2 * e.index for e in bm.edges if e not in edges}
    ends = {e: (e.index, e.verts[0], e.verts[1]) for e in edges}
    mid = {}
    for e in sorted(edges, key=lambda e: e.index):
        _ne, nv = bmesh.utils.edge_split(e, e.verts[0], 0.5)
        mid[e] = nv
    for e, (k, a, b) in ends.items():
        m = mid[e]
        left = 0.0 if e in hard else max(0.0, sharp.get(e, 0.0) - 1.0)
        for half, v in ((0, a), (1, b)):
            got = bm.edges.get((v, m))
            if got is not None:
                edge_key[got] = 2 * k + half
                if crease is not None:
                    got[crease] = (left / 10.0) ** 0.5
    inner = 2 * len(bm.edges) + 2           # bmesh sorts by a number: face p, edge i -> inner + p * span + i
    span = max((len(f.verts) for f in S), default=0) + 1
    new_faces = []
    built = []                  # per old face: (old id, centre, {corner i: quad}, {edge i: inner edge})
    for p, (f, corners, f_edges, uvs) in enumerate(plan):
        n = len(corners)
        c = bm.verts.new(fp[f])
        built.append((f.index, c, {}, {}))
        if linear and whole:        # Maya's linear numbering runs the inner edges edge point -> centre for the
            for i, e in enumerate(f_edges):     # first edge, centre -> edge point for the others
                bm.edges.new((mid[e], c) if i == 0 else (c, mid[e]))
        else:                       # exponential: centre -> edge point (a second level splits them from the centre)
            for e in f_edges:
                if bm.edges.get((c, mid[e])) is None:
                    bm.edges.new((c, mid[e]))
        cuv = [sum((u[k] for u in uvs), uvs[0][k] * 0) / n for k in range(len(uv_layers))]
        for j in range(n):
            i = (j + 1) % n
            prev = (i - 1) % n
            quad = (mid[f_edges[prev]], corners[i], mid[f_edges[i]], c)
            nf = bm.faces.new(quad, f)
            nf.select = True
            new_faces.append(nf)
            built[-1][2][i] = nf
            for k, layer in enumerate(uv_layers):
                ls = list(nf.loops)
                ls[0][layer].uv = (uvs[i][k] + uvs[prev][k]) / 2.0
                ls[1][layer].uv = uvs[i][k]
                ls[2][layer].uv = (uvs[i][k] + uvs[(i + 1) % n][k]) / 2.0
                ls[3][layer].uv = cuv[k]
        for i, e in enumerate(f_edges):
            got = bm.edges.get((c, mid[e]))
            if got is not None:
                edge_key[got] = inner + p * span + i
                built[-1][3][i] = got
    bmesh.ops.delete(bm, geom=[p[0] for p in plan], context='FACES_ONLY')
    c = min(max(float(continuity), 0.0), 1.0)
    if linear and whole:
        # sort once, by Maya's linear numbering (a sort moves the elements: the wrappers kept above go stale)
        for v, co in vp.items():
            v.co = v.co.lerp(co, c)
        for e, v in mid.items():
            v.co = v.co.lerp(ep[e], c)
        return _linear_order(bm, counts, ends, mid, built)
    last = float(inner + (len(plan) + 1) * span)
    bm.edges.sort(key=lambda e: edge_key.get(e, last))
    # the faces left in their order, then the new ones as made: bmesh reuses the slots of deleted faces (last freed
    # first), which reversed the first faces of a second level (polySmooth -dv 2: faces 0-5)
    made = {f: i for i, f in enumerate(new_faces)}
    kept = {f: i for i, f in enumerate(f for f in bm.faces if f not in made)}
    bm.faces.sort(key=lambda f: len(kept) + made[f] if f in made else kept[f])
    bm.faces.index_update()
    # Maya Continuity: 0 only subdivides (edge midpoints, the corners stay), 1 smooths fully, between = a blend
    for v, co in vp.items():
        v.co = v.co.lerp(co, c)
    for e, v in mid.items():
        v.co = v.co.lerp(ep[e], c)
    return new_faces


def _linear_order(bm, counts, ends, mid, built):
    """Maya's numbering of a linear-method polySmooth (-mth 1) level of a whole mesh (parity 741 / 742): the old
    vertices, then the edge points in reverse edge order, then the face points in reverse face order. Edges: the
    old edges' halves at their first vertex (old ids), the other halves in reverse edge order, then the edges inside
    each old face, faces in reverse order (its edges 0, 2, 1, 3 ...). Faces: each old face's quad at its first
    corner (old id, starting at that corner), then the other quads, faces in reverse order (corners 2, 1, 3 ...),
    each starting at its next edge point."""
    from . import maya_ids
    nv, ne, nf = counts
    mids = set(mid.values())
    vkey = {v: v.index for v in bm.verts if v.index < nv and v not in mids}
    ekey, fkey, starts = {}, {}, {}
    for e, (k, a, b) in ends.items():
        m = mid[e]
        vkey[m] = nv + (ne - 1 - k)
        first, second = bm.edges.get((a, m)), bm.edges.get((m, b))
        if first is not None:
            ekey[first] = k
        if second is not None:
            ekey[second] = ne + (ne - 1 - k)
    span = max((len(q) for _i, _c, q, _e in built), default=0) + 1

    def rank(i, n):
        order = [0] + [x for x in (2, 1) if x < n] + list(range(3, n))
        return order.index(i)
    for fid, centre, quads, inner in built:
        vkey[centre] = nv + ne + (nf - 1 - fid)
        n = len(quads)
        back = nf - 1 - fid
        for i, e in inner.items():
            if e.is_valid:
                ekey[e] = 2 * ne + back * span + rank(i, n)
        for i, q in quads.items():
            if not q.is_valid:
                continue
            loops = list(q.loops)
            if i == 0:
                fkey[q], starts[q] = fid, loops[1].vert
            else:
                fkey[q], starts[q] = nf + back * span + rank(i, n), loops[2].vert
    for q, v in list(starts.items()):
        g = maya_ids.start_at(bm, q, v)
        if g is not q:
            fkey[g] = fkey.pop(q)
    maya_ids.reorder(bm, vkey, ekey, fkey)
    return [f for f in bm.faces if f.select]


def smooth(bm, faces, divisions=1, continuity=1.0, method=0, keep_hard=False):
    """Maya Smooth on ``faces`` (``divisions`` levels, ``continuity`` 0-1; ``method`` 1 = linear: Maya's other
    numbering; ``keep_hard``: Keep Hard Edges). Returns the new faces (selected)."""
    faces = list(faces)
    for _ in range(max(0, divisions)):
        if not faces:
            break
        faces = _smooth_once(bm, faces, continuity, method == 1, keep_hard)
    bm.normal_update()
    return faces


def smooth_targets(bm):
    """The faces Maya smooths for the component selection: selected faces, else the faces of the selected edges,
    else of the selected vertices, else the whole mesh."""
    faces = [f for f in bm.faces if f.select]
    if faces:
        return faces
    edges = [e for e in bm.edges if e.select]
    if edges:
        return list({f for e in edges for f in e.link_faces})
    verts = [v for v in bm.verts if v.select]
    if verts:
        return list({f for v in verts for f in v.link_faces})
    return list(bm.faces)


# polySmoothFace history node (#204): Maya's Mesh > Smooth leaves polySmoothFace1 in Channel Box INPUTS with its
# Divisions editable. Like the kit's extrude / bevel nodes it is the last kit operation on the mesh (operators/extrude_record.py
# records), editable while the mesh is still its result, in component and object mode. Rows: Divisions and Continuity
# (the kit's Catmull-Clark; Method 1 = Maya's linear numbering).

def _build_smooth(bm, params, unit):
    targets = smooth_targets(bm)
    for el in (*bm.verts, *bm.edges, *bm.faces):
        el.select = False
    # Smooth Mesh Preview to Polygons (``osd``): OpenSubdiv's numbering (smooth_osd)
    osd = (params.get("osd") and len(targets) == len(bm.faces) and int(params.get("method", 0)) == 0
           and float(params.get("continuity", 1.0)) == 1.0)
    level0 = None
    if osd:
        from . import smooth_osd
        level0 = smooth_osd.capture(bm)
    faces = smooth(bm, targets, int(params["divisions"]), params.get("continuity", 1.0), int(params.get("method", 0)),
                   bool(params.get("keep_hard", False)))
    if level0 is not None:
        target = smooth_osd.order(level0, int(params["divisions"]))
        if target is not None and smooth_osd.renumber(bm, target):
            faces = list(bm.faces)
    bm.select_flush_mode()
    return list({v for f in faces if f.is_valid for v in f.verts})


def _smooth_spec():
    from . import extrude
    return extrude.add_spec(extrude.Spec(
        'SMOOTH', "polySmoothFace", ("method", "divisions", "continuity"),
        {"method": "Method", "divisions": "Divisions", "continuity": "Continuity"},
        {"method": 0, "divisions": 1, "continuity": 1.0, "keep_hard": False},
        {"method": "INT", "divisions": "INT", "continuity": "NONE", "keep_hard": "BOOL"},
        None, "smooth_edit", _build_smooth, in_view=False, manip=("keep_hard",), hidden=("keep_hard",)))


SMOOTH = _smooth_spec()


class ALLSET_OT_smooth(bpy.types.Operator):
    """Smooth the selected faces (component mode) or the selected meshes with real Catmull-Clark geometry
    (Maya Mesh > Smooth): change its Divisions in Channel Box INPUTS (polySmoothFace)"""
    bl_idname = "allset.smooth"
    bl_label = "Smooth"
    bl_options = {'REGISTER', 'UNDO'}

    divisions: bpy.props.IntProperty(name="Division levels", default=1, min=0, soft_max=4, max=6)
    continuity: bpy.props.FloatProperty(name="Continuity", default=1.0, min=0.0, max=1.0,
                                        description="0 only subdivides, 1 smooths fully (Maya Continuity)")
    method: bpy.props.IntProperty(name="Method", default=0, min=0, max=1,
                                  description="0 exponential, 1 linear (Maya Method: the same faces, other numbering)")
    keep_hard: bpy.props.BoolProperty(name="Keep Hard Edges", default=False,
                                      description="Hard edges stay sharp lines (Maya Keep Hard Edges)")

    @classmethod
    def poll(cls, context):
        if context.mode == 'EDIT_MESH':
            return True
        return context.mode == 'OBJECT' and any(o.type == 'MESH' for o in context.selected_objects)

    def execute(self, context):
        from . import extrude, units
        unit = units.maya_unit(context.scene)
        params = {"method": self.method, "divisions": self.divisions, "continuity": self.continuity,
                  "keep_hard": self.keep_hard}
        if context.mode == 'EDIT_MESH':
            for ob in context.objects_in_mode_unique_data:
                if ob.type != 'MESH':
                    continue
                bm = bmesh.from_edit_mesh(ob.data)
                if extrude.record_new(context, ob, bm, SMOOTH, params, unit) is None:
                    bmesh.update_edit_mesh(ob.data)
            return {'FINISHED'}
        done = set()
        for ob in context.selected_objects:
            if ob.type != 'MESH' or ob.data in done:
                continue
            done.add(ob.data)
            extrude.record_object(context, ob, SMOOTH, params, unit)
        return {'FINISHED'}


@undo_steps.no_redo_panel      # no Adjust Last Operation (Maya has none)
class ALLSET_OT_smooth_edit(bpy.types.Operator):
    """Change the last Smooth (Maya: edit the polySmoothFace node). Blender keeps no history, so only the last one
    can be changed"""
    bl_idname = "allset.smooth_edit"
    bl_label = "polySmoothFace"
    bl_options = {'REGISTER', 'UNDO'}

    divisions: bpy.props.IntProperty(name="Divisions", default=1, min=0, max=6, options={'SKIP_SAVE'})
    continuity: bpy.props.FloatProperty(name="Continuity", default=1.0, min=0.0, max=1.0, options={'SKIP_SAVE'})
    method: bpy.props.IntProperty(name="Method", default=0, min=0, max=1, options={'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return context.mode in {'EDIT_MESH', 'OBJECT'}

    def execute(self, context):
        from . import extrude, units
        params = {"method": self.method, "divisions": self.divisions, "continuity": self.continuity}
        if context.mode == 'OBJECT':
            ok = extrude.edit_from_object_mode(context, "smooth_edit", lambda _spec: params)
            return {'FINISHED'} if ok else {'CANCELLED'}
        unit = units.maya_unit(context.scene)
        done = 0
        for ob in context.objects_in_mode_unique_data:
            rec = extrude.RECORDS.get(ob.name)
            if rec is not None and rec.spec is SMOOTH and rec.pre is not None and (
                    rec.live or extrude.current(ob) is not None):
                done += bool(extrude.run(ob, rec, params, unit))
        return {'FINISHED'} if done else {'CANCELLED'}
