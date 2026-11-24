# SPDX-License-Identifier: GPL-3.0-or-later
"""Modify > Convert > Smooth Mesh Preview to Polygons: Maya's numbering of the polySmoothFace it makes (OpenSubdiv
Catmull-Clark, the preview's level 2). The geometry is the kit's Mesh > Smooth (poly_smooth); this module only sorts
it. Rules read from Maya 2027 (parity 467_mn_smooth_preview_to_poly, a cube):

- OpenSubdiv's refinement order per level: the vertices' children, then the faces' (face points), then the edges'
  (edge points); level 0 edges in the order the faces meet them (face by face, corner by corner, the direction of
  that first face); a level's edges: the edges inside each face (face by face, edge point -> face point in the
  face's edge order), then both halves of each edge (edge order, from its first vertex). Child faces face by face,
  corner by corner; a quad's child at corner j lists that corner's child at position j (OpenSubdiv's orientation).
- The last level's first block (the children of level 1's vertices) runs: the old vertices, the second half of the
  level 0 edge points, the first half, then the face points (only checked on the cube, 12 edges).
- Edges: the old edges first, each as its 4 pieces from its first vertex (old edge k -> 4k .. 4k + 3, like
  polySmooth), then the rest as the faces meet them (face by face, corner by corner, in the face's direction).
Only for 2 levels on a whole mesh without creases at full continuity; otherwise the kit's polySmooth order stays.
"""


def capture(bm):
    """Level 0 as Maya numbers it: (positions, face corner lists, Maya edges [(first, second)]), or None."""
    for seq in (bm.verts, bm.edges, bm.faces):
        seq.index_update()
    for name in ("crease_edge", "crease_vert"):
        layer = (bm.edges if name == "crease_edge" else bm.verts).layers.float.get(name)
        if layer is not None and any(el[layer] > 0.0 for el in (bm.edges if name == "crease_edge" else bm.verts)):
            return None
    if any(e.is_wire for e in bm.edges) or any(not v.link_faces for v in bm.verts):
        return None
    return ([v.co.copy() for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces],
            [(e.verts[0].index, e.verts[1].index) for e in bm.edges])


def _face_walk_edges(faces):
    out, seen = [], {}
    for f in faces:
        n = len(f)
        for j in range(n):
            a, b = f[j], f[(j + 1) % n]
            if frozenset((a, b)) not in seen:
                seen[frozenset((a, b))] = len(out)
                out.append((a, b))
    return out


def _refine(P, F, E):
    """One Catmull-Clark level in OpenSubdiv's order (the kit's border rules). Returns (P, F, E)."""
    from mathutils import Vector
    nv, nf = len(P), len(F)
    eidx = {frozenset(e): k for k, e in enumerate(E)}
    efaces = [[] for _ in E]
    vfaces = [[] for _ in P]
    vedges = [[] for _ in P]
    for i, f in enumerate(F):
        for j in range(len(f)):
            efaces[eidx[frozenset((f[j], f[(j + 1) % len(f)]))]].append(i)
            vfaces[f[j]].append(i)
    for k, (a, b) in enumerate(E):
        vedges[a].append(k)
        vedges[b].append(k)
    fp = [sum((P[c] for c in f), Vector()) / len(f) for f in F]
    ep = []
    for k, (a, b) in enumerate(E):
        lf = efaces[k]
        ep.append((P[a] + P[b] + fp[lf[0]] + fp[lf[1]]) / 4.0 if len(lf) == 2 else (P[a] + P[b]) / 2.0)
    vp = []
    for v in range(nv):
        border = [k for k in vedges[v] if len(efaces[k]) < 2]
        if border:
            if len(border) == 2 and len(vfaces[v]) > 1:
                o = [E[k][0] if E[k][1] == v else E[k][1] for k in border]
                vp.append(P[v] * 0.75 + (P[o[0]] + P[o[1]]) * 0.125)
            else:
                vp.append(P[v].copy())
            continue
        n = len(vedges[v])
        q = sum((fp[i] for i in vfaces[v]), Vector()) / len(vfaces[v])
        r = sum(((P[E[k][0]] + P[E[k][1]]) / 2.0 for k in vedges[v]), Vector()) / n
        vp.append((q + 2.0 * r + (n - 3) * P[v]) / n)
    P2 = vp + fp + ep
    F2, E2 = [], []
    for i, f in enumerate(F):
        n = len(f)
        ek = [eidx[frozenset((f[j], f[(j + 1) % n]))] for j in range(n)]
        for j in range(n):
            quad = [f[j], nv + nf + ek[j], nv + i, nv + nf + ek[j - 1]]
            if n == 4:
                quad = [quad[(m - j) % 4] for m in range(4)]
            F2.append(quad)
        for j in range(n):
            E2.append((nv + nf + ek[j], nv + i))
    for k, (a, b) in enumerate(E):
        E2.append((a, nv + nf + k))
        E2.append((nv + nf + k, b))
    return P2, F2, E2


def order(level0, levels=2):
    """Maya's final mesh as (positions, face corner lists, edges in id order), or None (an order not known)."""
    if levels != 2:
        return None
    P0, F0, maya_edges = level0
    E0 = _face_walk_edges(F0)
    P1, F1, E1 = _refine(P0, F0, E0)
    P2, F2, E2 = _refine(P1, F1, E1)
    nv0, nf0, ne0 = len(P0), len(F0), len(E0)
    nv1 = len(P1)
    # the children of level 1's vertices: old vertices, second half of the edge points, first half, face points
    edge_pts = list(range(nv0 + nf0, nv1))
    half = ne0 // 2
    first = list(range(nv0)) + edge_pts[half:] + edge_pts[:half] + list(range(nv0, nv0 + nf0))
    label = {old: new for new, old in enumerate(first)}
    for i in range(nv1, len(P2)):
        label[i] = i
    P = [None] * len(P2)
    for old, new in label.items():
        P[new] = P2[old]
    F = [[label[c] for c in f] for f in F2]
    # edges: the old edges' 4 pieces (old id order, from the first vertex), then as the faces meet them
    e0 = {frozenset(e): k for k, e in enumerate(E0)}
    e1 = {frozenset(e): k for k, e in enumerate(E1)}
    edges, seen = [], set()

    def add(a, b):
        key = frozenset((a, b))
        if key not in seen:
            seen.add(key)
            edges.append((a, b))
    for a, b in maya_edges:
        k = e0.get(frozenset((a, b)))
        if k is None:
            return None
        m = nv0 + nf0 + k
        chain = [a]
        for x, y in ((a, m), (m, b)):
            chain.append(nv1 + len(F1) + e1[frozenset((x, y))])
            chain.append(y)
        chain = [label[c] for c in chain]
        for x, y in zip(chain, chain[1:]):
            add(x, y)
    for f in F:
        for j in range(len(f)):
            add(f[j], f[(j + 1) % len(f)])
    return P, F, edges


def renumber(bm, target):
    """Sort the smoothed mesh ``bm`` into ``target`` (``order``'s result), matching vertices by position. Leaves the
    mesh alone when anything doesn't match one to one."""
    from mathutils import kdtree
    from .maya_ids import reorder, start_at
    P, F, edges = target
    if len(P) != len(bm.verts) or len(F) != len(bm.faces) or len(edges) != len(bm.edges):
        return False
    bm.verts.ensure_lookup_table()
    tree = kdtree.KDTree(len(bm.verts))
    for v in bm.verts:
        tree.insert(v.co, v.index)
    tree.balance()
    size = max((max(abs(c) for c in p) for p in P), default=1.0) or 1.0
    real = []
    for p in P:
        co, idx, dist = tree.find(p)
        if idx is None or dist > 1e-5 * size:
            return False
        real.append(bm.verts[idx])
    if len(set(real)) != len(real):
        return False
    vkey = {v: i for i, v in enumerate(real)}
    by_set = {frozenset(f.verts): f for f in bm.faces}
    fkey, starts = {}, {}
    for i, f in enumerate(F):
        g = by_set.get(frozenset(real[c] for c in f))
        if g is None or g in fkey:
            return False
        fkey[g] = i
        starts[g] = real[f[0]]
    ekey = {}
    for i, (a, b) in enumerate(edges):
        e = bm.edges.get((real[a], real[b]))
        if e is None:
            return False
        ekey[e] = i
    for g, v in list(starts.items()):
        ng = start_at(bm, g, v)
        if ng is not g:
            fkey[ng] = fkey.pop(g)
    reorder(bm, vkey, ekey, fkey)
    return True
