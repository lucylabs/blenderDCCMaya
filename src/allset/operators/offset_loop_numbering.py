# SPDX-License-Identifier: GPL-3.0-or-later
"""Offset Edge Loop (polyDuplicateEdge): Maya's numbering of the result (parity 699 / 700, Maya 2027).

- The walk W along the chain: from the chain edge with the lowest id, in the direction its lowest-id face runs it;
  a closed chain starts at that edge's first vertex, an open one at its end where that direction starts. Side A =
  that face's side.
- Vertices: old ones keep their ids; then the side-A copies in W order, then the side-B copies in reverse W order.
- Edges: old edges keep their order (a dissolved path continuation drops out); a split side edge keeps its id for
  the piece at its first vertex. New edges: side A then side B, walking each side's points (side A: W order, ending
  at the far vertex of a path end inside the mesh; side B: the reverse, starting there): per point its side edge's
  other piece, then the edge from the point before; a closed chain closes last.
- Faces: an old face keeps its id for the piece away from the chain (its chain corners replaced by the copies, same
  first corner). New faces: side A's strip pieces in W order, the merged quad at the path end, side B's pieces in
  reverse order; a strip piece is its old face with the corners off the chain replaced by the copies next to them.
"""

from .maya_ids import reorder, start_at


def snapshot(bm):
    """The ids before the command: {vertex: id}, [(edge id, first, second)], [(face id, corners, face)]."""
    for seq in (bm.verts, bm.edges, bm.faces):
        seq.index_update()
    return ({v: v.index for v in bm.verts}, [(e.index, e.verts[0], e.verts[1]) for e in bm.edges],
            [(f.index, [lp.vert for lp in f.loops], f) for f in bm.faces])


def _between(a, b):
    for e in a.link_edges:
        if e.other_vert(a) is b:
            return e
    return None


def _face_with(verts):
    common = set(verts[0].link_faces)
    for v in verts[1:]:
        common &= set(v.link_faces)
    want = set(verts)
    return next((f for f in common if set(f.verts) == want), None)


def renumber(bm, snap, verts, path, closed, fa, points, ends):
    """Sort the result into Maya's ids. ``verts`` / ``path``: the chain (as before the command), ``fa``: its side-A
    faces per path edge (old faces), ``points``: per chain vertex its [side-A, side-B] copy, ``ends``: [(chain
    index, dissolved continuation edge, far vertex)]. Leaves the mesh alone when something isn't found."""
    old_v, old_e, old_f = snap
    eid = {frozenset((a, b)): k for k, a, b in old_e}
    fid = {f: k for k, _c, f in old_f}
    ids = [eid.get(frozenset(e.verts)) for e in path]
    if None in ids:
        return
    n = len(verts)
    i0 = min(range(len(path)), key=lambda i: ids[i])
    a0, b0 = path[i0].verts
    first = min((f for _k, c, f in old_f if a0 in c and b0 in c), key=lambda f: fid[f], default=None)
    corners = next((c for _k, c, f in old_f if f is first), None)
    if corners is None:
        return
    m = len(corners)
    forward_ab = any(corners[t] is a0 and corners[(t + 1) % m] is b0 for t in range(m))
    pa, pb = verts.index(a0), verts.index(b0)
    step = 1 if pb == (pa + 1) % n else -1          # a0 -> b0 along ``verts``
    if not forward_ab:
        step = -step
    if closed:
        walk = [(pa + step * t) % n for t in range(n)]      # from the edge's first vertex
    else:
        walk = list(range(n)) if step == 1 else list(range(n - 1, -1, -1))
    side_a = 0 if fa[i0] is first else 1
    side_b = 1 - side_a
    copies_a = [points[k][side_a] for k in walk]
    copies_b = [points[k][side_b] for k in reversed(walk)]
    owner = {}
    for k in range(n):
        owner[points[k][0]] = verts[k]
        owner[points[k][1]] = verts[k]
    vkey = {v: i for v, i in old_v.items() if v.is_valid}
    for c in copies_a + copies_b:
        vkey[c] = len(vkey)
    # edges: old ones, split side edges keep the piece at their first vertex
    ekey, rest = {}, {}
    gone = {frozenset((verts[k], far)) for k, _cont, far in ends}      # dissolved path continuations
    for k, a, b in old_e:
        if not (a.is_valid and b.is_valid) or frozenset((a, b)) in gone:
            continue
        e = _between(a, b)
        if e is not None:
            ekey[e] = k
            continue
        c = next((x for x in (y.other_vert(a) for y in a.link_edges) if x in owner and _between(x, b) is not None),
                 None)
        if c is not None:
            ekey[_between(a, c)] = k
            rest[c] = _between(c, b)
    end_far = {k: far for k, _cont, far in ends}
    head, tail = walk[0], walk[-1]
    seq_a = ([end_far[head]] if head in end_far and not closed else []) + copies_a + \
        ([end_far[tail]] if tail in end_far and not closed else [])
    seq_b = ([end_far[tail]] if tail in end_far and not closed else []) + copies_b + \
        ([end_far[head]] if head in end_far and not closed else [])
    count = [len(old_e)]

    def add(e):
        if e is not None and e not in ekey:
            ekey[e] = count[0]
            count[0] += 1
    for seq in (seq_a, seq_b):
        for t, x in enumerate(seq):
            if x in rest:
                add(rest[x])
            if t:
                add(_between(seq[t - 1], x))
        if closed and len(seq) > 2:
            add(_between(seq[-1], seq[0]))
    # faces
    fkey, starts = {}, {}
    copies_of = {}
    for k in range(n):
        copies_of[verts[k]] = (points[k][0], points[k][1])
    chain = set(verts)
    for k, c, f in old_f:
        if not any(v in chain for v in c):
            if f.is_valid:
                fkey[f] = k
            continue
        found = None
        cand = set()
        offs = [v for v in c if v not in chain]
        if offs:
            cand = set(offs[0].link_faces)
            for v in offs[1:]:
                cand &= set(v.link_faces)
        for g in cand:
            gv = [lp.vert for lp in g.loops]
            if len(gv) != len(c):
                continue
            ok = True
            for v in c:
                if v in chain:
                    if not any(x in gv for x in copies_of[v]):
                        ok = False
                elif v not in gv:
                    ok = False
            if ok and not any(v in chain for v in gv):
                found = g
                break
        if found is None:
            return
        fkey[found] = k
        c0 = c[0]
        starts[found] = c0 if c0 not in chain else next(x for x in copies_of[c0] if x in found.verts)
    n_f = len(old_f)
    pairs_a = [(walk[t], walk[t + 1]) for t in range(n - 1)] + ([(walk[-1], walk[0])] if closed else [])
    rev = list(reversed(walk))
    pairs_b = [(rev[t], rev[t + 1]) for t in range(n - 1)] + ([(rev[-1], rev[0])] if closed else [])

    def strip(p, q, side):
        old = next((c for _k, c, f in old_f if verts[p] in c and verts[q] in c and
                    (f in fa) == (side == 0)), None)
        g = _face_with([verts[p], verts[q], points[p][side], points[q][side]])
        if g is None or old is None:
            return None
        c0 = old[0]
        if c0 in chain:
            return g, c0
        m = len(old)
        t = old.index(c0)
        nb = old[(t + 1) % m] if old[(t + 1) % m] in chain else old[t - 1]
        return g, points[verts.index(nb)][side]
    order = []

    def diamond(k):
        if closed or k not in end_far:
            return
        g = _face_with([end_far[k], verts[k], points[k][0], points[k][1]])
        if g is not None:
            order.append((g, end_far[k]))
    diamond(head)
    for p, q in pairs_a:
        order.append(strip(p, q, side_a))
    diamond(tail)
    for p, q in pairs_b:
        order.append(strip(p, q, side_b))
    for got in order:
        if got is None or got[0] in fkey:
            return
        fkey[got[0]] = n_f
        starts[got[0]] = got[1]
        n_f += 1
    if len(fkey) != len(bm.faces) or len(ekey) != len(bm.edges):
        return
    for f, v in list(starts.items()):
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    reorder(bm, vkey, ekey, fkey)
