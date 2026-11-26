# SPDX-License-Identifier: GPL-3.0-or-later
"""polyExtrudeFace on a bmesh: per-vertex move vectors (Thickness, Local Translate, Offset, Local Scale), the
zero-length extrusion with Divisions / Keep Faces Together (``extrude_topology``), placing the moved vertices
(``place``) and Maya's vertex / edge / face order (``maya_plan``, ``renumber``). Entry point ``extrude``;
``face_axes`` / ``mesh_axes`` give a face's local X / Y. Related: extrude_spec.py, extrude.py.
"""

import math

import bmesh
from mathutils import Vector

from .extrude_spec import MAYA_Z, WORLD_X


# --- geometry (bmesh only) -------------------------------------------------------------------------

def _thickness_dir(normals):
    """Displacement that moves every face plane in ``normals`` by 1 (Maya Thickness, a shell)."""
    if len(normals) == 1:
        return normals[0].copy()
    if len(normals) == 2:
        n1, n2 = normals
        return (n1 + n2) / max(1.0 + n1.dot(n2), 1e-3)
    m = sum(normals, Vector()).normalized()
    return m / max(sum(m.dot(n) for n in normals) / len(normals), 0.1)


def _inward(face, edge):
    """Unit vector in ``face``'s plane, perpendicular to ``edge``, pointing into the face."""
    for loop in face.loops:
        if loop.edge is edge:
            t = (loop.link_loop_next.vert.co - loop.vert.co).normalized()
            return face.normal.cross(t).normalized()
    return Vector()


def _offset_dir(perps):
    """Offset of a boundary vertex: each of its two boundary edges moves 1 into the face."""
    if len(perps) == 2:
        a, b = perps
        return (a + b) / max(1.0 + a.dot(b), 1e-3)
    if perps:
        return sum(perps, Vector()) / len(perps)
    return Vector()


def face_axes(normal, direction=WORLD_X, fallback=MAYA_Z):
    """Maya's local X / Y of an extruded face (polyExtrudeFace ``localDirection`` 1 0 0): the
    direction projected into the face plane, ``fallback`` (Maya world Z) when the face looks along it; Y = Z x X."""
    n = normal.normalized() if normal.length > 1e-12 else Vector((0.0, 0.0, 1.0))
    for d in (direction, fallback, Vector((0.0, 1.0, 0.0))):
        x = d - n * d.dot(n)
        if x.length > 1e-6:
            x = x.normalized()
            return x, n.cross(x).normalized()
    return Vector((1.0, 0.0, 0.0)), Vector((0.0, 1.0, 0.0))


def _face_parts(f, v, direction, fallback):
    """(X, Y, SX, SY, SZ) of vertex ``v`` in face ``f``: the face's local X / Y and the move of ``v`` per unit of
    Local Scale - 1 along X / Y / Z about the face's centre: its edges' midpoints weighted by edge length (Maya's;
    a sphere's trapezoid face scales about a point 0.01 below its vertex mean, golden 458)."""
    n = f.normal.normalized()
    x, y = face_axes(n, direction, fallback)
    r = v.co - perimeter_centre(f)
    return x, y, x * r.dot(x), y * r.dot(y), n * r.dot(n)


def perimeter_centre(f):
    """``f``'s edge midpoints weighted by edge length (the vertex mean for a degenerate face)."""
    total, acc = 0.0, Vector()
    for lp in f.loops:
        a, b = lp.vert.co, lp.link_loop_next.vert.co
        w = (b - a).length
        total += w
        acc += (a + b) * (0.5 * w)
    return acc / total if total > 1e-12 else f.calc_center_median()


def _translate_dir(v, faces, normals, perps):
    """Local Translate Z of vertex ``v`` per unit (Maya): on the border of the extruded region the mean of its faces'
    normals; inside it (no border edge) the unit normal with each face weighted by its corner angle at ``v``."""
    if perps:
        return sum(normals, Vector()) / len(normals)
    n = Vector()
    for g, gn in zip(faces, normals):
        loop = next((lp for lp in g.loops if lp.vert is v), None)
        if loop is not None:
            n += gn * loop.calc_angle()
    return n.normalized() if n.length > 1e-12 else sum(normals, Vector()) / len(normals)


def _mean(vectors):
    return sum(vectors, Vector()) / len(vectors)


def _vectors(faces, together, direction=WORLD_X, fallback=MAYA_Z):
    """{key: (base co, T, L, O, X, Y, SX, SY, SZ)} per extruded vertex (key = vertex index, or (face index, vertex
    index) for faces extruded one by one), from the faces before the extrusion."""
    sel = set(faces)
    out = {}
    if together:
        for f in faces:
            for v in f.verts:
                if v.index in out:
                    continue
                vf = [g for g in v.link_faces if g in sel]
                normals = [g.normal.copy() for g in vf]
                perps = []
                for e in v.link_edges:
                    ef = [g for g in e.link_faces if g in sel]
                    if len(ef) == 1:              # a border edge of the extruded region
                        perps.append(_inward(ef[0], e))
                parts = [_face_parts(g, v, direction, fallback) for g in vf]
                out[v.index] = (v.co.copy(), _thickness_dir(normals), _translate_dir(v, vf, normals, perps),
                                _offset_dir(perps), *(_mean([p[i] for p in parts]) for i in range(5)))
    else:
        for f in faces:
            n = f.normal.copy()
            for v in f.verts:
                perps = [_inward(f, e) for e in v.link_edges if f in e.link_faces]
                out[(f.index, v.index)] = (v.co.copy(), n.copy(), n.copy(), _offset_dir(perps),
                                           *_face_parts(f, v, direction, fallback))
    return out


def _key(co):
    return tuple(round(c, 6) for c in co)


def _caps(ret_geom):
    verts = {g for g in ret_geom if isinstance(g, bmesh.types.BMVert)}
    return [g for g in ret_geom if isinstance(g, bmesh.types.BMFace) and all(v in verts for v in g.verts)]


def _closed(faces):
    """No edge of ``faces`` borders an unextruded face or the mesh border: the faces are whole closed shells."""
    sel = set(faces)
    return bool(faces) and all(sum(1 for g in e.link_faces if g in sel) == 2 for f in faces for e in f.edges)


def _whole(bm, faces):
    """``faces`` are every face of the mesh: like Maya, their extrusion keeps the old faces, turned inside out, as
    the bottom (a plane becomes a closed slab, an open shell gets its thickness on both sides)."""
    return bool(faces) and len(set(faces)) == len(bm.faces)


def _region(bm, faces, keep=False):
    edges = {e for f in faces for e in f.edges}
    ret = bmesh.ops.extrude_face_region(bm, geom=list(faces) + list(edges))
    caps = _caps(ret["geom"])
    # bmesh keeps (and turns inside out) the old faces of a region with no other face around it
    gone = [f for f in faces if f.is_valid]
    if gone and not keep:
        # Maya moves them: delete them with the inner edges and vertices nothing else uses
        bmesh.ops.delete(bm, geom=gone, context='FACES')
    return caps


def extrude_topology(bm, faces, divisions=1, together=True, direction=WORLD_X, fallback=MAYA_Z, keep_bottom=False):
    """Zero-length extrusion of ``faces``, ``divisions`` times. Returns (caps, levels, vectors) where
    levels[k-1] maps a vertex key to the level-k vertex (level ``divisions`` = the caps). The extrusion of the whole
    mesh keeps the old faces as its bottom; ``keep_bottom``: so do faces with no neighbours (Maya's extrusion along
    a curve)."""
    bm.verts.index_update()
    bm.faces.index_update()
    faces = [f for f in faces if f.is_valid]
    # Faces apart: each face is its own extrusion, the whole mesh only when it has one face
    whole = _whole(bm, faces) and (together or len(faces) == 1)
    vectors = _vectors(faces, together, direction, fallback)
    if together:
        by_co = {_key(co): k for k, (co, *_r) in vectors.items()}
    else:
        by_co = {}
        for (fi, vi), (co, *_r) in vectors.items():
            by_co.setdefault(fi, {})[_key(co)] = (fi, vi)
    order = [f.index for f in faces]
    levels = []
    caps = faces
    if together and _closed(faces):
        divisions = 1        # Maya extrudes closed shells once whatever Divisions says
    for level in range(max(1, divisions)):
        if level == 0 and not together and not whole:
            caps = bmesh.ops.extrude_discrete_faces(bm, faces=caps)["faces"]
            gone = [f for f in faces if f.is_valid]
            if gone and not keep_bottom:
                bmesh.ops.delete(bm, geom=gone, context='FACES_ONLY')
        else:
            caps = _region(bm, caps, (keep_bottom or whole) and level == 0)
        found = {}
        if together:
            for f in caps:
                for v in f.verts:
                    k = by_co.get(_key(v.co))
                    if k is not None:
                        found[k] = v
        else:
            # extrude_discrete_faces / later regions keep the face order; match vertices by position per face
            if level == 0:
                caps_by_face = dict(zip(order, caps))
            else:      # the next caps sit where the previous ones were
                caps_by_face = {fi: _match_face(caps, by_co[fi]) for fi in order}
            for fi, cap in caps_by_face.items():
                if cap is None:
                    continue
                for v in cap.verts:
                    k = by_co[fi].get(_key(v.co))
                    if k is not None:
                        found[k] = v
        levels.append(found)
    return caps, levels, vectors


def _match_face(caps, keys):
    want = set(keys)
    return next((c for c in caps if {_key(v.co) for v in c.verts} == want), None)


def moved_vertices(levels, vectors, unit=1.0):
    """[(vertex, P0, T, L, O, X, Y, SX, SY, SZ)] with the level fraction folded into every vector and the Maya unit
    into the length ones (T, L, O, X, Y; the scale moves SX / SY / SZ are already mesh lengths)."""
    n = len(levels)
    out = []
    for k, found in enumerate(levels, 1):
        frac = k / n
        f = frac * unit
        for key, v in found.items():
            co, t, l, o, x, y, sx, sy, sz = vectors[key]
            out.append((v, co.copy(), t * f, l * f, o * f, x * f, y * f, sx * frac, sy * frac, sz * frac))
    return out


def position(p0, vecs, params):
    """Where a moved vertex goes for ``params`` (vecs = T, L, O, X, Y, SX, SY, SZ of ``moved_vertices``)."""
    t, l, o, x, y, sx, sy, sz = vecs
    g = params.get
    return (p0 + t * g("thickness", 0.0) + l * g("local_translate_z", 0.0) + o * g("offset", 0.0)
            + x * g("local_translate_x", 0.0) + y * g("local_translate_y", 0.0)
            + sx * (g("local_scale_x", 1.0) - 1.0) + sy * (g("local_scale_y", 1.0) - 1.0)
            + sz * (g("local_scale_z", 1.0) - 1.0))


def place(moved, thickness=0.0, ltz=0.0, offset=0.0, **manip):
    params = dict(manip, thickness=thickness, local_translate_z=ltz, offset=offset)
    for v, p0, *vecs in moved:
        v.co = position(p0, vecs, params)


def _scaled(matrix):
    """``matrix`` (3x3) scales or shears (not a pure rotation) and keeps handedness: the extrusion is then measured
    in world space."""
    if matrix is None or matrix.determinant() <= 0.0:
        return False
    d = matrix @ matrix.transposed()
    return any(abs(d[i][j] - (1.0 if i == j else 0.0)) > 1e-6 for i in range(3) for j in range(3))


def _edge_components(faces):
    """``faces`` split into groups joined by shared edges (a shared corner alone doesn't join), in face order."""
    sel = set(faces)
    seen, out = set(), []
    for f in sorted(sel, key=lambda g: g.index):
        if f in seen:
            continue
        part, todo = [], [f]
        seen.add(f)
        while todo:
            g = todo.pop()
            part.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h in sel and h not in seen:
                        seen.add(h)
                        todo.append(h)
        out.append(sorted(part, key=lambda g: g.index))
    return out


def extrude(bm, faces, thickness=0.0, local_translate_z=0.0, offset=0.0, divisions=1, keep_faces_together=True,
            unit=1.0, direction=WORLD_X, fallback=MAYA_Z, history_id=None, matrix=None, **manip):
    """Maya polyExtrudeFace on ``faces`` (bmesh). Returns (caps, moved); the caps end up selected. ``manip`` =
    Local Translate X / Y and Local Scale X / Y / Z (MANIP_FIELDS); ``direction`` / ``fallback`` = world X / Z
    in mesh space (the faces' local X). ``matrix`` (the object's 3x3, ``extrude_axes``): on a scaled object
    Maya's lengths (Local Translate, Thickness, Offset) are world lengths (a cube scaled 0.3 in Y extruded with
    localTranslateZ 2.5 gets 2.5 cm legs), so the extrusion is built in world space and mapped back."""
    if keep_faces_together:
        parts = _edge_components([f for f in faces if f.is_valid])
        owners = {}
        for k, part in enumerate(parts):
            for v in {v for f in part for v in f.verts}:
                owners.setdefault(v, set()).add(k)
        if len(parts) > 1 and any(len(o) > 1 for o in owners.values()):
            # faces touching only at a corner (two diagonal faces of a plane): Maya extrudes each edge-connected
            # group on its own, so the shared corner gets one new vertex per group (golden 305_io_extrude_uvs);
            # groups apart (no shared vertex) extrude together as before (a whole mesh keeps its bottoms)
            ids = [[f.index for f in part] for part in parts]
            vmark, fmark = ".allset_extrude_part_v", ".allset_extrude_part_f"
            bm.verts.layers.int.new(vmark)
            bm.faces.layers.int.new(fmark)
            rests, n_caps = {}, 0
            for part in ids:        # a sort or a layer change moves elements under old references: marks instead
                bm.faces.ensure_lookup_table()
                c, m = extrude(bm, [bm.faces[i] for i in part], thickness, local_translate_z, offset, divisions,
                               True, unit, direction, fallback, history_id, matrix, **manip)
                vl, fl = bm.verts.layers.int[vmark], bm.faces.layers.int[fmark]
                for v, *rest in m:
                    rests[len(rests) + 1] = rest
                    v[vl] = len(rests)
                for f in c:
                    n_caps += 1
                    f[fl] = n_caps
            vl, fl = bm.verts.layers.int[vmark], bm.faces.layers.int[fmark]
            marked_v = {v[vl]: v.index for v in bm.verts if v[vl]}
            marked_f = sorted((f[fl], f.index) for f in bm.faces if f[fl])
            bm.verts.layers.int.remove(vl)
            bm.faces.layers.int.remove(bm.faces.layers.int[fmark])
            bm.verts.ensure_lookup_table()
            bm.faces.ensure_lookup_table()
            caps = [bm.faces[i] for _k, i in marked_f]
            moved = [(bm.verts[marked_v[k]], *rest) for k, rest in rests.items() if k in marked_v]
            for f in caps:
                f.select_set(True)
            return caps, moved
    world = _scaled(matrix)
    if world:
        bmesh.ops.transform(bm, matrix=matrix.to_4x4(), verts=bm.verts)
        bm.normal_update()
        direction, fallback = matrix @ direction, matrix @ fallback
    lineage = None
    if history_id:
        from . import history_references as references
        handles = references.layers(bm)
        bm.verts.index_update()
        bm.faces.index_update()
        # Refresh after adding custom data layers, which invalidates BMesh element wrappers.
        faces = [face for face in bm.faces if face.select]
        parents = {v.index: references.identity(v, handles) for face in faces for v in face.verts}
        face_keys = {face.index: sorted(references.identity(v, handles) for v in face.verts) for face in faces}
        lineage = (history_id, parents, face_keys, handles)
    bm.faces.index_update()
    picked = sorted({f.index for f in faces if f.is_valid})
    plan = maya_plan(bm, picked, divisions, keep_faces_together)
    src = bm.verts.layers.int.new(".allset_extrude_src")     # added before elements are collected again
    for v in bm.verts:
        v[src] = v.index + 1
    bm.faces.ensure_lookup_table()
    faces = [bm.faces[i] for i in picked]
    walls = _wall_uv_plan(bm, faces, src, keep_faces_together)
    old_faces = set(bm.faces)
    caps, levels, vectors = extrude_topology(bm, faces, divisions, keep_faces_together, direction, fallback)
    _wall_uvs(bm, old_faces, caps, src, walls)
    # an inner vertex of a middle level is gone once the next level is extruded (Maya has only the cap's)
    levels = [{key: v for key, v in found.items() if v.is_valid} for found in levels]
    moved = moved_vertices(levels, vectors, unit)
    place(moved, thickness, local_translate_z, offset, **manip)
    if world:       # back to mesh space; the move vectors too (``position`` is linear in them)
        inv = matrix.inverted_safe()
        bmesh.ops.transform(bm, matrix=inv.to_4x4(), verts=bm.verts)
        moved = [(v, inv @ p0, *(inv @ vec for vec in vecs)) for v, p0, *vecs in moved]
    for f in bm.faces:
        f.select = False
    for e in bm.edges:
        e.select = False
    for v in bm.verts:
        v.select = False
    for f in caps:
        f.select_set(True)
    caps, moved = renumber(bm, plan, levels, src, caps, moved, lineage)
    bm.verts.index_update()
    bm.faces.index_update()
    cap_ids = [f.index for f in caps]
    moved_ids = [(v.index, rest) for v, *rest in moved]
    bm.verts.layers.int.remove(src)     # removing a layer invalidates element references too
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    caps = [bm.faces[i] for i in cap_ids]
    moved = [(bm.verts[i], *rest) for i, rest in moved_ids]
    bm.select_flush_mode()
    bm.normal_update()
    harden_sides(caps, moved)
    return caps, moved


def _wall_uv_plan(bm, faces, src, together):
    """Per border edge of the extruded faces (keyed by its two source vertex ids): the extruded face's UVs at its
    two ends. Maya's side walls take the extruded face's UVs, never the outer neighbour's (bmesh copies the
    neighbour's corners, which differs on a UV seam: the cube's side edges; parity 3550_ma_history_chain)."""
    layers = list(bm.loops.layers.uv)
    if not layers:
        return None
    sel = set(faces)
    plan = {}
    for f in faces:
        for lp in f.loops:
            if together and sum(1 for g in lp.edge.link_faces if g in sel) != 1:
                continue
            nx = lp.link_loop_next
            a, b = lp.vert[src], nx.vert[src]
            uv = {a: [lp[l].uv.copy() for l in layers], b: [nx[l].uv.copy() for l in layers]}
            plan.setdefault(frozenset((a, b)), []).append(uv)
    return layers, plan


def _wall_uvs(bm, old_faces, caps, src, walls):
    """Give the new side walls the extruded face's UVs (``_wall_uv_plan``); a wall two extruded faces could own
    (faces extruded apart along a shared edge) keeps bmesh's."""
    if not walls:
        return
    layers, plan = walls
    capset = set(caps)
    for f in bm.faces:
        if f in old_faces or f in capset:
            continue
        keys = {v[src] for v in f.verts}
        got = plan.get(frozenset(keys)) if len(keys) == 2 else None
        if not got or len(got) != 1:
            continue
        uv = got[0]
        for lp in f.loops:
            for k, layer in enumerate(layers):
                lp[layer].uv = uv[lp.vert[src]][k]


SMOOTHING_ANGLE = 30.0     # polyExtrudeFace smoothingAngle default


def harden_sides(caps, moved, angle=SMOOTHING_ANGLE):
    """Maya's hardness of the extrusion's side faces: each of their edges is hard when its faces meet at
    ``angle`` degrees or more, else soft (a plane's extruded faces get hard walls; golden 305_io_extrude_uvs).
    Edges inside the caps keep theirs."""
    cap_set = set(caps)
    sides = {f for v, *_r in moved if v.is_valid for f in v.link_faces if f not in cap_set}
    if not any(f.smooth for f in sides):
        return
    limit = math.radians(angle) - 1e-5
    for e in {e for f in sides for e in f.edges}:
        if len(e.link_faces) == 2:
            f0, f1 = e.link_faces
            e.smooth = f0.normal.angle(f1.normal, 0.0) < limit


# --- Maya's numbering of the result (#149) ---------------------------------------------------------------
# polyExtrudeFacet (Maya 2026): vertices, edges and faces by index, with a border, for closed shells and
# for the whole mesh. The mesh's edge index is taken as Maya's edge id: kit
# primitives (polyCube / polyCylinder) and kit extrusions keep it so (bevel_numbering.maya_edge_ids).

def maya_plan(bm, picked, divisions=1, together=True):
    """What Maya's polyExtrudeFacet of faces ``picked`` (indices) leaves, in Maya's order, as descriptors:
    ("o", i) = old vertex i, ("n", key, j) = the new vertex of ``key`` at level j (key = old vertex index, or
    (face index, vertex index) for faces apart; j = 0 for the one new vertex of an inner vertex).
    Returns {"verts", "edges", "faces", "div"} or None (no faces)."""
    bm.verts.index_update()
    bm.edges.index_update()
    bm.faces.index_update()
    sel = sorted(set(picked))
    if not sel:
        return None
    F = [[v.index for v in f.verts] for f in bm.faces]
    E = [(e.verts[0].index, e.verts[1].index) for e in bm.edges]
    eid = {frozenset(p): i for i, p in enumerate(E)}
    efaces = {}
    for fi, f in enumerate(F):
        for k in range(len(f)):
            efaces.setdefault(frozenset((f[k], f[(k + 1) % len(f)])), []).append(fi)

    def corner_edges(fi):
        f = F[fi]
        return [(f[k], f[(k + 1) % len(f)]) for k in range(len(f))]
    div = max(1, int(divisions))
    picked_set = set(sel)
    closed = together and all(len([x for x in efaces[frozenset(c)] if x in picked_set]) == 2
                              for fi in sel for c in corner_edges(fi))
    if closed:
        div = 1
    # the whole mesh extruded as one: the old faces stay (turned inside out), no old vertex or edge goes
    keep = len(sel) == len(F) and (together or len(sel) == 1)
    groups = [sel] if together else [[fi] for fi in sel]
    new_verts, new_edges, side_faces, removed, gone = [], [], [], set(), set()
    out_faces = [[("o", v) for v in f] for f in F]
    for grp in groups:
        g = set(grp)

        def border(key):
            return len([x for x in efaces[key] if x in g]) == 1
        bverts = set()
        for fi in grp:
            for c in corner_edges(fi):
                if border(frozenset(c)):
                    bverts |= set(c)
        chain, done = {}, set()

        def tag(x):
            return x if together else (grp[0], x)

        def lev(x, j):
            if j == 0:
                return ("o", x)
            c = chain[x]
            return c[j - 1] if len(c) > 1 else c[0]
        for fi in grp:
            for a, b in corner_edges(fi):
                key = frozenset((a, b))
                v0, v1 = E[eid[key]]
                for x in (v0, v1):          # new vertices in the order the walk meets them, edge ends in edge order
                    if x in chain:
                        continue
                    if x in bverts:         # a chain of Divisions vertices up from x
                        chain[x] = [("n", tag(x), j) for j in range(1, div + 1)]
                        new_verts += chain[x]
                        new_edges += list(zip([("o", x)] + chain[x][:-1], chain[x]))
                    else:                   # an inner (or closed-shell) vertex: one new vertex, the old one goes
                        chain[x] = [("n", tag(x), 0)]
                        new_verts.append(chain[x][0])
                        if not keep:
                            gone.add(x)
                if key not in done:
                    done.add(key)
                    if border(key):
                        new_edges += [(lev(v0, j), lev(v1, j)) for j in range(1, div + 1)]
                    else:
                        if not keep:
                            removed.add(eid[key])
                        new_edges.append((lev(v0, div), lev(v1, div)))
                if border(key):
                    side_faces += [[lev(a, j), lev(b, j), lev(b, j + 1), lev(a, j + 1)] for j in range(div)]
        for fi in grp:
            out_faces[fi] = [lev(v, div) for v in F[fi]]
    if keep:      # the old faces, turned inside out, come before the side faces
        side_faces = [[("o", F[fi][0])] + [("o", v) for v in reversed(F[fi][1:])] for fi in sel] + side_faces
    return {"verts": [("o", v) for v in range(len(bm.verts)) if v not in gone] + new_verts,
            "edges": [(("o", p[0]), ("o", p[1])) for i, p in enumerate(E) if i not in removed] + new_edges,
            "faces": out_faces + side_faces, "div": div, "sides": len(out_faces), "together": together}


def renumber(bm, plan, levels, src, caps, moved, lineage=None):
    """Sort the extruded mesh's vertices, edges and faces into ``plan``'s (Maya's) order; caps / moved come back as
    fresh references (a bmesh sort moves the data under existing ones). Left as it is when the kit's result doesn't
    match the plan element for element."""
    if plan is None:
        return caps, moved
    elem, newer = {}, set()
    for j, found in enumerate(levels, 1):
        for key, v in found.items():
            if v.is_valid:
                elem[("n", key, j)] = v
                newer.add(v)
    if len(levels) == plan["div"]:
        for key, v in levels[-1].items():      # inner vertices: the cap level's
            if v.is_valid:
                elem.setdefault(("n", key, 0), v)
    for v in bm.verts:
        if v not in newer:
            elem[("o", v[src] - 1)] = v
    try:
        vrank = {elem[d]: i for i, d in enumerate(plan["verts"])}
        edge_of = {frozenset(e.verts): e for e in bm.edges}
        face_of = {frozenset(f.verts): f for f in bm.faces}
        erank = {edge_of[frozenset((elem[a], elem[b]))]: i for i, (a, b) in enumerate(plan["edges"])}
        frank = {face_of[frozenset(elem[d] for d in f)]: i for i, f in enumerate(plan["faces"])}
    except KeyError:
        return caps, moved
    if not (len(vrank) == len(bm.verts) == len(plan["verts"]) and len(erank) == len(bm.edges) == len(plan["edges"])
            and len(frank) == len(bm.faces) == len(plan["faces"])):
        return caps, moved
    if lineage is not None:
        from . import history_references as references
        node_id, parents, face_keys, handles = lineage
        for descriptor in plan['verts']:
            if descriptor[0] != 'n':
                continue
            _kind, source, level = descriptor
            if isinstance(source, tuple):
                face_index, vertex_index = source
                parent = (face_keys[face_index], parents[vertex_index])
            else:
                parent = parents[source]
            part = references.fraction(level/plan['div']) if level else (1, 1)
            references.assign(elem[descriptor], handles,
                              references.generated(node_id, ('FACE', parent, part)))
    # Maya's edges run as the plan has them: a side edge from the old vertex up to the new one, a ring edge like the
    # old edge it copies (polySmooth and others number by edge direction)
    flips = [(e, elem[plan["edges"][i][0]]) for e, i in erank.items() if e.verts[0] is not elem[plan["edges"][i][0]]]
    faces_new = orient_edges(bm, flips, erank, frank)
    caps = [faces_new.get(f, f) for f in caps]
    cap_ids = [frank[f] for f in caps]
    moved_ids = [(vrank[v], rest) for v, *rest in moved]
    bm.verts.sort(key=lambda v: vrank[v])
    bm.edges.sort(key=lambda e: erank[e])
    bm.faces.sort(key=lambda f: frank[f])
    bm.verts.index_update()
    bm.edges.index_update()
    bm.faces.index_update()
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    if not plan.get("together", True):      # faces apart: the side faces start at their lower first corner
        _start_corners(bm, [None] * plan["sides"] + [elem[f[0]] for f in plan["faces"][plan["sides"]:]])
    return [bm.faces[i] for i in cap_ids], [(bm.verts[i], *rest) for i, rest in moved_ids]


def orient_edges(bm, flips, erank=None, frank=None):
    """Make each edge of ``flips`` ((BMEdge, vertex it must start at)) start at that vertex: BMesh fixes an edge's
    vertex order when it is made, so the edge and its faces are made again (edge, face and corner data kept through a
    loose copy). ``erank`` / ``frank`` ({element: rank}) follow the new elements. Returns {old face: new face}."""
    faces_new = {}
    for e, first in flips:
        if not e.is_valid or first not in e.verts or e.verts[0] is first:
            continue
        other = e.other_vert(first)
        faces = list(e.link_faces)
        ret = bmesh.ops.duplicate(bm, geom=faces)
        fmap, vmap, emap = ret["face_map"], ret["vert_map"], ret["edge_map"]
        kept = [([lp.vert for lp in f.loops], fmap[f], (f.smooth, f.material_index, f.select, f.hide),
                 frank.pop(f, None) if frank is not None else None, f) for f in faces]
        er = erank.pop(e, None) if erank is not None else None
        dup_edge = emap[e]
        bm.edges.remove(e)
        ne = bm.edges.new((first, other), dup_edge)
        if er is not None:
            erank[ne] = er
        for verts, dup, flags, fr, f in kept:
            g = bm.faces.new(verts, dup)
            g.smooth, g.material_index, g.select, g.hide = flags
            src = {lp.vert: lp for lp in dup.loops}
            for lp in g.loops:
                lp.copy_from(src[vmap[lp.vert]])
            if fr is not None:
                frank[g] = fr
            for old, new in list(faces_new.items()):
                if new is f:
                    faces_new[old] = g
            faces_new[f] = g
        bmesh.ops.delete(bm, geom=list({v for d in (x[1] for x in kept) for v in d.verts}), context='VERTS')
        for g in set(faces_new.values()):
            if g.is_valid:
                g.normal_update()
    return faces_new


def _start_corners(bm, firsts):
    """Face i starts at vertex ``firsts[i]`` (None: as it is; Maya's first corner; a side face of Keep Faces Together off came
    out of ``extrude_discrete_faces`` one corner on). A face that doesn't is made again from that corner (face and
    corner data kept, through a loose copy) and put back at its index."""
    faces = list(bm.faces)
    redo = [i for i, v in enumerate(firsts) if v is not None and faces[i].loops[0].vert is not v]
    if not redo:
        return
    rank = {f: i for i, f in enumerate(faces)}
    for i in redo:
        f = faces[i]
        vs = [lp.vert for lp in f.loops]
        if firsts[i] not in vs:
            continue
        k = vs.index(firsts[i])
        vs = vs[k:] + vs[:k]
        ret = bmesh.ops.duplicate(bm, geom=[f])
        dup = next(g for g in ret["geom"] if isinstance(g, bmesh.types.BMFace))
        vmap = ret["vert_map"]
        src = {vmap[lp.vert]: lp for lp in dup.loops}
        flags = (f.select, f.hide)
        del rank[f]
        bm.faces.remove(f)
        g = bm.faces.new(vs, dup)
        for lp in g.loops:
            lp.copy_from(src[lp.vert])
        g.select, g.hide = flags
        rank[g] = i
        bmesh.ops.delete(bm, geom=list(dup.verts), context='VERTS')
    bm.faces.sort(key=lambda f: rank[f])
    for seq in (bm.verts, bm.edges, bm.faces):     # the copies' vertices went last and are gone again
        seq.index_update()
        seq.ensure_lookup_table()


def mesh_axes(ob):
    """Maya world X / Z in ``ob``'s mesh space (Maya takes ``localDirection`` in world space)."""
    m = ob.matrix_world.to_3x3().inverted_safe()
    return {"direction": m @ WORLD_X, "fallback": m @ MAYA_Z}


def extrude_axes(ob):
    """``mesh_axes`` plus the object's 3x3 matrix for ``extrude`` (world-space lengths on a scaled object)."""
    return dict(mesh_axes(ob), matrix=ob.matrix_world.to_3x3())
