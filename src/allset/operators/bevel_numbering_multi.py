# SPDX-License-Identifier: GPL-3.0-or-later
"""Edit Mesh > Bevel with Segments > 1: Maya's numbering of the result (``plan_multi`` before the bevel,
``renumber_multi`` after it). Read from Maya 2027 results of one edge (Segments 2 and 3, Chamfer on and off), the
three edges at a corner (Mitering Patch / Uniform) and every edge of a cube.

- Vertices: kept vertices in their old order, then the new vertices of each bevelled vertex, the bevelled vertices in
  the Segments 1 order (``bevel_numbering._plan``). Around a bevelled vertex v Maya walks its edges in vertex -> edge
  order (``vertex_edges``, E(v)): an edge that isn't bevelled gives the new vertex on it, a bevelled edge the points
  inside its profile (walking from the side of the edge before it to the side of the edge after it), and between two
  bevelled edges the new vertex in the face between them. One bevelled edge at v: the walk starts at E(v)'s first
  edge. Two or more: at the first bevelled edge. Chamfer off: the miter chain two bevelled edges share belongs to the
  later of them in E(v) order.
- Faces: old faces that are neither at a vertex ending two or more bevelled edges nor the end face of a chain end,
  the strips (each bevelled edge when the Segments 1 walk first meets it), old faces at a vertex ending two or more
  bevelled edges, then per bevelled vertex (in their order) the polygon it alone makes (a corner, or the end polygon
  of a chain end with four or more edges) or, at a chain end with three edges, its end face (the old face without
  the bevelled edge). In each group in old order. A strip of edge (s, t) (s met first) runs from s's new vertex in
  the old face going s -> t across s's profile, each quad starting at its s-side corner nearer that vertex. An end
  face starts after the end's highest-numbered new vertex, a polygon at its lowest-numbered vertex; other old faces
  start where they did (one corner earlier where Segments 1 does; at an end polygon's vertex: at the first of its
  new vertices).
- Edges: as Segments 1 (``bevel_numbering._sort_edges`` / ``_sort_edges_ends``) without the corner-cutting edges at
  chain ends: old edges whose first vertex is a chain end come after the other old edges, per end ordered by their new
  vertex; a bevelled edge with a chain end at both ends then gives its long edge in the old face going s -> t; every
  other edge as the faces meet it.
- Chamfer off at a vertex with two or more bevelled edges: vertices as above (Maya 2027: 455 / 695 match); Maya's
  face order there is not found yet (the four top edges of a cube: the strip of the edge whose miter chains it owns
  at both ends comes before the old faces, the others after them, and a strip owning only its far end's chain runs
  each half from its outer end to the corner), so faces and edges there follow the rules above.
- Not renumbered (Blender's order kept): corners whose new vertices don't form one ring or path, border vertices.
"""

from .bevel_numbering import _face_between, restart_face, vertex_edges


def plan_multi(bm, edges, ids, chamfer=True):
    """What Maya's Segments > 1 numbering needs from the mesh before the bevel; None where it isn't known."""
    sel = set(edges)
    bm.verts.index_update()
    bm.faces.index_update()
    order, seen = [], set()
    for e in sorted(edges, key=lambda e: ids[e]):
        for v in sorted(e.verts, key=lambda v: v.index):
            if v not in seen:
                seen.add(v)
                order.append(v)
    around, edge_faces, met = {}, [], set()
    for v in order:
        E = vertex_edges(v, ids)
        if E is None or any(e.is_wire or e.is_boundary for e in E):
            return None
        n = len(E)
        marks = [2 * k for k in range(n) if E[k] in sel]
        anchors = {}            # old face set of an anchor vertex -> its place in the walk (edge 2k, face 2k + 1)
        for k, e in enumerate(E):
            if e not in sel:
                anchors[frozenset(f.index for f in e.link_faces)] = 2 * k
            elif n > 1 and E[(k + 1) % n] in sel:
                f = _face_between(v, e, E[(k + 1) % n])
                if f is None:
                    return None
                anchors[frozenset((f.index,))] = 2 * k + 1
        around[v.index] = {"n": n, "marks": marks, "anchors": anchors}
        for e in E:
            if e in sel and e not in met:
                met.add(e)
                s, t = sorted(e.verts, key=order.index)
                f_st = next((lp.face.index for lp in s.link_loops if lp.edge is e), None)
                if f_st is None:
                    return None
                edge_faces.append((s.index, t.index, f_st))
    deg = {v.index: len(around[v.index]["marks"]) for v in order}
    ends = [v for v in order if deg[v.index] == 1]
    end_set = set(ends)
    along = sorted({f.index for v in order if deg[v.index] >= 2 for f in v.link_faces})
    end_faces, taken = [], set(along)
    for v in (v for v in ends if len(v.link_edges) == 3):
        e = next(x for x in v.link_edges if x in sel)
        for f in sorted(v.link_faces, key=lambda f: f.index):
            if e not in f.edges:
                if f.index in taken:
                    continue
                taken.add(f.index)
                end_faces.append((v.index, f.index))
    return {"kept": [v.index for v in bm.verts if v not in seen], "order": [v.index for v in order],
            "co": {v.index: v.co.copy() for v in order}, "around": around, "edge_faces": edge_faces,
            "along": along, "end_faces": end_faces,
            "faces": len(bm.faces), "end_verts": [v.index for v in ends],
            "isolated": [(s, t, f) for s, t, f in edge_faces if deg[s] == 1 and deg[t] == 1],
            "old_edges": [(ids[e], e.verts[0].index, e.verts[1].index)
                          for e in sorted((e for e in bm.edges if e not in sel), key=lambda e: ids[e])],
            "first": {f.index: (f.loops[0].vert.index,
                                f.loops[0].vert in end_set and f.loops[0].link_loop_prev.edge in sel)
                      for f in bm.faces}}


def _ring(v, members, owner):
    """The new vertices of bevelled vertex ``v`` as a path or ring: (vertex list in walk order, is_ring); None when
    they form neither."""
    nb = {x: [y for e in x.link_edges for y in (e.other_vert(x),) if y in members] for x in members}
    if any(len(set(ys)) != len(ys) or len(ys) > 2 for ys in nb.values()) or len(members) < 2:
        return None
    ends = [x for x, ys in nb.items() if len(ys) == 1]
    if len(ends) not in (0, 2):
        return None
    start = ends[0] if ends else next(iter(members))
    out, prev = [start], None
    while True:
        nxt = [y for y in nb[out[-1]] if y is not prev and y is not out[0]]
        if not nxt:
            break
        prev = out[-1]
        out.append(nxt[0])
    if len(out) != len(members):
        return None
    return out, not ends


def _walk(info, chain, ring, key):
    """Order one bevelled vertex's new vertices the way Maya numbers them (module docstring); None if unknown."""
    n2 = 2 * info["n"]
    marks = info["marks"]
    pos = {x: info["anchors"].get(key(x)) for x in chain}
    if ring:
        at = [i for i, x in enumerate(chain) if pos[x] is not None]
        if len(at) < 3:
            return None
        for seq in (chain, chain[::-1]):
            ps = [pos[x] for x in seq if pos[x] is not None]
            if sum((ps[(i + 1) % len(ps)] - ps[i]) % n2 for i in range(len(ps))) == n2:
                break
        else:
            return None
        seq = list(seq)
        k0 = next(i for i, x in enumerate(seq) if pos[x] is not None)
        seq = seq[k0:] + seq[:k0]
        places, last = {}, None
        for i, x in enumerate(seq):
            if pos[x] is not None:
                last = pos[x]
                places[x] = last
                continue
            nxt = next(pos[y] for y in seq[i + 1:] + seq[:1] if pos[y] is not None)
            inside = [m for m in marks if 0 < (m - last) % n2 < (nxt - last) % n2]
            if len(inside) != 1:
                return None
            places[x] = inside[0]
    else:
        a, b = chain[0], chain[-1]
        if pos[a] is None or pos[b] is None or any(pos[x] is not None for x in chain[1:-1]):
            return None
        own = marks[-1]
        if not (own - pos[a]) % n2 < (pos[b] - pos[a]) % n2:
            chain = chain[::-1]
        seq = list(chain)
        places = {x: (pos[x] if pos[x] is not None else own) for x in seq}
    start = marks[0] if len(marks) > 1 else 0
    keys = [(places[x] - start) % n2 for x in seq]
    low = min(keys)
    firsts = [i for i in range(len(seq)) if keys[i] == low and keys[i - 1] != low]
    if len(firsts) != 1:
        return None
    return seq[firsts[0]:] + seq[:firsts[0]]


def renumber_multi(bm, plan, old_verts, flay, made, new_verts):
    """Sort a Segments > 1 bevel into Maya's order (module docstring). Nothing changes unless every vertex, face and
    edge is placed."""
    co = plan["co"]
    owner = {}
    for v in bm.verts:
        if v in new_verts:
            owner[v] = min(co, key=lambda i: (co[i] - v.co).length_squared)
        else:
            src = old_verts.get(v)
            if src is None or src in co:
                return False
            owner[v] = src

    def key(x):
        return frozenset(f[flay] - 1 for f in x.link_faces if f not in made)
    kept = {i: n for n, i in enumerate(plan["kept"])}
    rank = {v: kept[owner[v]] for v in bm.verts if v not in new_verts}
    if len(rank) != len(kept):
        return False
    seqs = {}
    for vi in plan["order"]:
        members = {x for x in new_verts if owner[x] == vi}
        got = _ring(vi, members, owner)
        seq = got and _walk(plan["around"][vi], got[0], got[1], key)
        if not seq:
            return False
        seqs[vi] = seq
        for x in seq:
            rank[x] = len(rank)
    if sorted(rank.values()) != list(range(len(bm.verts))):
        return False
    # faces
    strip_rank = {frozenset((s, t)): n for n, (s, t, _f) in enumerate(plan["edge_faces"])}
    strip_info = {frozenset((s, t)): (s, f) for s, t, f in plan["edge_faces"]}
    vpos = {v: n for n, v in enumerate(plan["order"])}
    along = {i: n for n, i in enumerate(plan["along"])}
    end_rank = {i: (vpos[v], n) for n, (v, i) in enumerate(plan["end_faces"])}
    plain = {i: n for n, i in enumerate(i for i in range(plan["faces"]) if i not in along and i not in end_rank)}
    strips = {}
    frank, starts = {}, {}
    for f in bm.faces:
        if f in made:
            srcs = frozenset(owner[v] for v in f.verts)
            if srcs in strip_rank:
                strips.setdefault(srcs, []).append(f)
            elif len(srcs) == 1 and next(iter(srcs)) in vpos:
                frank[f] = (3, vpos[next(iter(srcs))], -1)
                loops = list(f.loops)
                starts[f] = min(range(len(loops)), key=lambda k: rank[loops[k].vert])
            else:
                return False
            continue
        i = f[flay] - 1
        loops = list(f.loops)
        if i in end_rank:
            frank[f] = (3,) + end_rank[i]
            mine = [k for k, lp in enumerate(loops) if lp.vert in new_verts]
            if not mine:
                return False
            top = max(mine, key=lambda k: rank[loops[k].vert])
            starts[f] = (top + 1) % len(loops)
            continue
        frank[f] = (2, along[i]) if i in along else (0, plain[i])
        first, shift = plan["first"][i]
        hit = [k for k, lp in enumerate(loops) if owner[lp.vert] == first]
        if len(hit) > 1:        # a chain end with an end polygon: the face starts at the first of its new vertices
            hit = [k for k in hit if owner[loops[k - 1].vert] != first]
            shift = False
        if len(hit) != 1:
            return False
        starts[f] = (hit[0] - 1) % len(loops) if shift else hit[0]
    for srcs, faces in strips.items():
        s, f_st = strip_info[srcs]
        side = {x for f in faces for x in f.verts if owner[x] == s}
        s_a = [x for x in side if f_st in key(x)]
        if len(s_a) != 1:
            return False
        dist, todo = {s_a[0]: 0}, [s_a[0]]
        while todo:
            x = todo.pop(0)
            for e in x.link_edges:
                y = e.other_vert(x)
                if y in side and y not in dist:
                    dist[y] = dist[x] + 1
                    todo.append(y)
        for f in faces:
            loops = list(f.loops)
            mine = [k for k, lp in enumerate(loops) if owner[lp.vert] == s]
            if len(mine) != 2 or any(loops[k].vert not in dist for k in mine):
                return False
            near = min(mine, key=lambda k: dist[loops[k].vert])
            if owner[loops[(near + 1) % len(loops)].vert] != s:
                return False
            frank[f] = (1, strip_rank[srcs], dist[loops[near].vert])
            starts[f] = near
    if len(set(frank.values())) != len(frank) or len(frank) != len(bm.faces):
        return False
    # edges, chosen before anything moves (by owner pairs)
    by_owner = {}
    for e in bm.edges:
        a, b = owner[e.verts[0]], owner[e.verts[1]]
        by_owner.setdefault(frozenset((a, b)), []).append(e)
    erank = {}

    def put(e):
        if e not in erank:
            erank[e] = len(erank)
    ends = set(plan["end_verts"])
    if not ends:
        for e in bm.edges:
            if e.verts[0] not in new_verts and e.verts[1] not in new_verts:
                put(e)
        isolated = []
    else:
        late = {}
        for _i, a, b in plan["old_edges"]:
            got = by_owner.get(frozenset((a, b)), [])
            if len(got) != 1:
                return False
            if a in ends:
                late.setdefault(a, []).append(got[0])
            else:
                put(got[0])
        for v in plan["end_verts"]:
            for e in sorted(late.get(v, ()), key=lambda e: max(rank[e.verts[0]], rank[e.verts[1]])):
                put(e)
        isolated = []
        for s, t, f_st in plan["isolated"]:
            hit = [e for e in by_owner.get(frozenset((s, t)), ())
                   if all(x in new_verts and f_st in key(x) for x in e.verts)]
            if len(hit) != 1:
                return False
            isolated.append(hit[0])
    for e in isolated:
        put(e)
    # apply: vertices, face starts, faces, edges
    bm.verts.sort(key=lambda v: rank[v])
    bm.verts.index_update()
    for f, k in list(starts.items()):
        if k:
            g = restart_face(bm, f, k)
            frank[g] = frank.pop(f)
    order = {f: n for n, f in enumerate(sorted(frank, key=lambda f: frank[f]))}
    bm.faces.sort(key=lambda f: order[f])
    bm.faces.index_update()
    for f in bm.faces:
        for lp in f.loops:
            put(lp.edge)
    if len(erank) != len(bm.edges):
        return True
    bm.edges.sort(key=lambda e: erank[e])
    bm.edges.index_update()
    return True
