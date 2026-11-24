# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's component numbering after a modeling command (vertex / edge / face ids and each face's first corner).

Scripts and selections address components by id (``pCube1.e[12]``), so the kit renumbers its results like Maya's
nodes do. Rules taken from Maya 2027 results (parity/golden):

- Split commands (Connect, Insert Edge Loop: ``split_renumber``): old vertices, edges and faces keep their ids. A
  split edge keeps its id for the half at its first vertex; the new points follow the split edges in order. New edges
  go face by face: the second halves of the face's split edges (loop order), then the cuts inside it. Each old face
  keeps its id for the piece holding its first corner (which stays first); the other pieces follow, face by face,
  each starting where its cut edge starts.
- Merge commands (Collapse, Delete Edge/Vertex: ``merge_renumber``): what is left keeps its relative order.
- Poke (``poke_finish``), Quadrangulate (``quad_finish``), Flip Triangle Edge (``flip_finish``).
- Merge (poly_maya.merge: ``merge_renumber`` with the welded vertices as aliases), Extrude Vertex
  (``extrude_vertex_renumber``), Add Divisions exponential 1 level (``subdivide_renumber``), Bridge between open
  borders (``bridge_renumber``). Elsewhere: Extrude Edge (extrude_edge_vertex.extrude_edges builds in Maya's order),
  Wedge (edit_mesh_items.wedge_face), Mirror (mesh_maya.mirror_bmesh), Separate (mesh_maya._piece_order: each piece
  keeps the relative order), Append (poly_draw.append_face: new edges in the face's loop order).

``allset.noted`` (history_note.py) runs the ``prepare`` / ``finish`` pair of ``HOOKS`` around a Blender operator.
"""

BIG = 1 << 40


class Snapshot:
    """The mesh before the command: element ids, edge ends, face corners (the element wrappers stay valid across
    edit-mode operators while the BMesh wrapper lives)."""

    def __init__(self, bm):
        self.bm = bm            # the element wrappers die with the BMesh wrapper: keep it alive across operators
        for seq in (bm.verts, bm.edges, bm.faces):
            seq.index_update()
        self.vid = {v: v.index for v in bm.verts}
        self.edges = [(e.index, e.verts[0], e.verts[1]) for e in bm.edges]
        self.faces = [(f.index, [lp.vert for lp in f.loops], f) for f in bm.faces]
        self.selected = {
            'VERT': [v for v in bm.verts if v.select],
            'EDGE': [e for e in bm.edges if e.select],
            'FACE': [f for f in bm.faces if f.select]}


def refresh(bm, snap):
    """``snap`` with its vertices found again by index (an operator that invalidates the vertex wrappers but keeps
    the old vertices first, in order: bmesh.ops.subdivide_edges)."""
    bm.verts.ensure_lookup_table()
    old = sorted(snap.vid.items(), key=lambda t: t[1])
    if len(bm.verts) < len(old):
        return snap
    new = {v: bm.verts[i] for v, i in old}
    snap.vid = {new[v]: i for v, i in old}
    snap.edges = [(k, new[a], new[b]) for k, a, b in snap.edges]
    snap.faces = [(i, [new[c] for c in corners], f) for i, corners, f in snap.faces]
    return snap


def _between(a, b):
    for e in a.link_edges:
        if e.other_vert(a) is b:
            return e
    return None


def start_at(bm, f, v):
    """``f`` rebuilt to start at its corner ``v`` (same corners, loop data, flags); returns the face to use. BMesh
    can't rotate a face in place and won't make a second face on the same corners, so the loop data waits on a
    temporary face (the corners plus a scratch vertex) meanwhile."""
    loops = list(f.loops)
    i = next((k for k, lp in enumerate(loops) if lp.vert is v), 0)
    if i == 0:
        return f
    order = loops[i:] + loops[:i]
    verts = [lp.vert for lp in order]
    scratch = bm.verts.new(f.calc_center_median())
    tmp = bm.faces.new(verts + [scratch], f)
    for new, old in zip(tmp.loops, order):
        new.copy_from(old)
    flags = (f.select, f.hide, f.smooth, f.material_index)
    bm.faces.remove(f)
    nf = bm.faces.new(verts, tmp)
    for new, old in zip(nf.loops, tmp.loops):
        new.copy_from(old)
    bm.verts.remove(scratch)                     # takes the temporary face and its two edges along
    nf.select, nf.hide, nf.smooth, nf.material_index = flags
    nf.normal_update()
    return nf


def reorder(bm, vkey=None, ekey=None, fkey=None):
    """Sort the mesh elements by the given {element: number}; unlisted elements keep their order after the listed."""
    for seq, key in ((bm.verts, vkey), (bm.edges, ekey), (bm.faces, fkey)):
        if not key:
            continue
        seq.index_update()
        seq.sort(key=lambda el, key=key: float(key.get(el, BIG + el.index)))
        seq.index_update()
    for seq in (bm.verts, bm.edges, bm.faces):
        seq.ensure_lookup_table()


# --- split commands ----------------------------------------------------------------------------------------------

def split_renumber(bm, snap, edge_order=None, face_order=None, first_ends=False):
    """Maya ids after a command that only cut edges once and split faces (see the module notes). ``edge_order`` /
    ``face_order``: old edge / face ids in the order Maya walks them (default: by id); ``first_ends``: the first
    walked face's new piece starts at the end of its cut (Insert Edge Loop round a closed ring)."""
    old_v = snap.vid
    mids = {}                                  # old edge id -> (a, b, new point)
    for k, a, b in snap.edges:
        if not (a.is_valid and b.is_valid) or _between(a, b) is not None:
            continue
        cand = [e.other_vert(a) for e in a.link_edges]
        cand = [m for m in cand if m not in old_v and _between(m, b) is not None]
        if len(cand) == 1:
            mids[k] = (a, b, cand[0])
    n_v = len(old_v)
    vkey = {v: i for v, i in old_v.items() if v.is_valid}
    order = list(edge_order or ()) + sorted(k for k in mids if k not in (edge_order or ()))
    for k in order:
        if k in mids and mids[k][2] not in vkey:
            vkey[mids[k][2]] = n_v + len([x for x in vkey if x not in old_v])
    ekey = {}
    for k, a, b in snap.edges:
        e = _between(a, b) if k not in mids else _between(a, mids[k][2])
        if e is not None:
            ekey[e] = k
    counter = [len(snap.edges)]

    def add(e):
        if e is not None and e not in ekey:
            ekey[e] = counter[0]
            counter[0] += 1

    faces = {i: (corners, f) for i, corners, f in snap.faces}
    order_f = list(face_order or ()) + sorted(i for i in faces if i not in (face_order or ()))
    edge_of = {}                               # old face id -> old edge ids in loop order
    eid = {(a, b): k for k, a, b in snap.edges}
    for i, (corners, _f) in faces.items():
        n = len(corners)
        edge_of[i] = [eid.get((corners[j], corners[(j + 1) % n]), eid.get((corners[(j + 1) % n], corners[j])))
                      for j in range(n)]
    fkey, starts, new_count = {}, {}, [len(faces)]
    for walk_i, i in enumerate(order_f):
        corners, _f = faces[i]
        ring = []                              # the face's border after the cuts: corners with their new points
        for j, c in enumerate(corners):
            ring.append(c)
            k = edge_of[i][j]
            if k in mids:
                a, b, m = mids[k]
                ring.append(m)
        region = set(ring)
        border = {frozenset((ring[j], ring[(j + 1) % len(ring)])) for j in range(len(ring))}
        for j, c in enumerate(corners):
            k = edge_of[i][j]
            if k in mids:
                add(_between(mids[k][2], mids[k][1]))
        pieces = []
        for v in (corners[0],) + tuple(ring):
            for pf in v.link_faces:
                if pf not in pieces and all(x in region for x in pf.verts):
                    pieces.append(pf)
        cuts = sorted({e for pf in pieces for e in pf.edges if frozenset(e.verts) not in border},
                      key=lambda e: e.index)
        for e in cuts:
            add(e)
        for pf in pieces:
            if pf in fkey:
                continue
            if corners[0] in pf.verts:
                fkey[pf], starts[pf] = i, corners[0]
                continue
            fkey[pf] = new_count[0]
            new_count[0] += 1
            seq = [lp.vert for lp in pf.loops]
            pos = {v: n for n, v in enumerate(ring)}
            cands = [(pos.get(seq[j], 0), seq[(j + 1) % len(seq)] if first_ends and walk_i == 0 else seq[j])
                     for j in range(len(seq)) if frozenset((seq[j], seq[(j + 1) % len(seq)])) not in border]
            if cands:
                starts[pf] = min(cands, key=lambda c: c[0])[1]
    for pf, v in list(starts.items()):
        nf = start_at(bm, pf, v)
        if nf is not pf:
            fkey[nf] = fkey.pop(pf)
    reorder(bm, vkey, ekey, fkey)


# --- merge commands ----------------------------------------------------------------------------------------------

def merge_renumber(bm, snap, alias=None, faces=None, keep_faces=False):
    """Ids after a command that merged / removed elements: what is left keeps its relative order. ``alias``:
    {removed vertex: the vertex it was merged into} (edges are found by their old ends). ``keep_faces``: the faces
    keep the order the command left (Merge: weld remakes a face in place)."""
    alias = alias or {}

    def live(v):
        while not v.is_valid and v in alias:
            v = alias[v]
        return v if v.is_valid else None

    vkey = {v: i for v, i in snap.vid.items() if v.is_valid}
    for v, to in alias.items():
        t = live(to)
        if t is not None:
            vkey[t] = min(vkey.get(t, BIG), snap.vid.get(v, BIG))
    ekey = {}
    for k, a, b in snap.edges:
        a, b = live(a), live(b)
        if a is None or b is None or a is b:
            continue
        e = _between(a, b)
        if e is not None and e not in ekey:
            ekey[e] = k
    # an edge joined across a removed vertex (Delete Edge/Vertex cleaning a two-edge vertex) takes the place of the
    # later of the edges it replaces
    gone = {}
    for k, a, b in snap.edges:
        for x, y in ((a, b), (b, a)):
            if x.is_valid and not y.is_valid and y not in alias:
                gone.setdefault(x, []).append(k)
    for e in bm.edges:
        if e not in ekey:
            ks = gone.get(e.verts[0], []) + gone.get(e.verts[1], [])
            if ks:
                ekey[e] = max(ks) + 0.5
    fkey = dict(faces or {})
    for i, corners, f in snap.faces:
        if f.is_valid and f not in fkey and not keep_faces:
            fkey[f] = i
    reorder(bm, vkey, ekey, fkey)


def collapse_prepare(bm):
    """Collapse: the groups of vertices that merge (selected edges / faces)."""
    snap = Snapshot(bm)
    faces = snap.selected['FACE']
    snap.groups = []
    if faces:
        for f in faces:
            snap.groups.append([lp.vert for lp in f.loops])
    else:
        todo = set(snap.selected['EDGE'])
        while todo:
            group, stack = [], [todo.pop()]
            while stack:
                e = stack.pop()
                for v in e.verts:
                    if v not in group:
                        group.append(v)
                    for x in v.link_edges:
                        if x in todo:
                            todo.discard(x)
                            stack.append(x)
            snap.groups.append(group)
    return snap


def collapse_finish(bm, snap):
    """Maya polyCollapseFacet folds a face's corners in one by one (each time the midpoint with the point so far);
    the merged vertex takes the group's lowest id."""
    alias = {}
    for group, cos in zip(snap.groups, snap.cos):
        alive = [v for v in group if v.is_valid]
        if len(alive) != 1:
            continue
        keep = alive[0]
        if snap.selected['FACE']:
            co = cos[0].copy()
            for p in cos[1:]:
                co = (co + p) / 2.0
            keep.co = co
        for v in group:
            if v is not keep:
                alias[v] = keep
    merge_renumber(bm, snap, alias)


def collapse_prepare_full(bm):
    snap = collapse_prepare(bm)
    snap.cos = [[v.co.copy() for v in g] for g in snap.groups]
    return snap


# --- Delete Edge / Vertex -----------------------------------------------------------------------------------------

def dissolve_prepare(bm):
    """Delete Edge: where two faces join, Maya starts the joined face at the deleted edge's first corner in the
    second face (by id); when that vertex goes too (Clean Vertices), at the corner before it."""
    snap = Snapshot(bm)
    snap.joins = {}
    for e in snap.selected['EDGE']:
        fs = sorted(e.link_faces, key=lambda f: f.index)
        if len(fs) != 2:
            continue
        lp = next(x for x in e.link_loops if x.face is fs[1])
        for f in fs:
            snap.joins.setdefault(f.index, (lp.vert, lp.link_loop_prev.vert))
    return snap


def dissolve_finish(bm, snap):
    """Each face left keeps the id of its old face and starts at the old face's first remaining corner (a joined
    face: see ``dissolve_prepare``); vertices and edges keep their relative order."""
    old_valid = {f for _i, _c, f in snap.faces if f.is_valid}
    fkey, starts = {}, {}
    for i, corners, f in snap.faces:
        surv = [c for c in corners if c.is_valid]
        target = f if f.is_valid else None
        for c in (surv if target is None else ()):
            cand = [x for x in c.link_faces if x not in old_valid and x not in fkey]
            if cand:
                target = cand[0]
                break
        if target is None or target in fkey:
            continue
        fkey[target] = i
        s = next((x for x in snap.joins.get(i, ()) if x.is_valid and x in target.verts), None)
        if s is None:       # the old first corner, else (it went) the corner before it, like Maya
            s = next((c for c in reversed(surv) if c in target.verts), None) if not corners[0].is_valid else None
            s = s or next((c for c in surv if c in target.verts), None)
        if s is not None:
            starts[target] = s
    for f, v in starts.items():
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    merge_renumber(bm, snap, faces=fkey)


# --- Poke ---------------------------------------------------------------------------------------------------------

def poke_prepare(bm):
    return Snapshot(bm)


def poke_finish(bm, snap):
    """Maya polyPoke (from a quad): face c0 c1 c2 c3 around centre p keeps its id for (c3, p, c2); then (c0, c1, p),
    (p, c1, c2), (c0, p, c3); new edges c0-p, p-c2, c1-p, c3-p. Other sizes follow the same pattern: the first cut
    runs c0 - p - c[n/2]."""
    old_v = snap.vid
    ekey, keys = {}, {}
    new_f = len(snap.faces)
    new_e = len(snap.edges)
    vkey = {v: i for v, i in old_v.items() if v.is_valid}
    n_new_v = 0
    rotations = []
    for i, corners, f in snap.faces:
        if f.is_valid:
            keys[f] = i
            continue
        n = len(corners)
        common = None
        for e in corners[0].link_edges:
            p = e.other_vert(corners[0])
            if p not in old_v and all(_between(p, c) is not None for c in corners):
                common = p
                break
        if common is None:
            continue
        p = common
        vkey[p] = len(old_v) + n_new_v
        n_new_v += 1
        half = n // 2
        for c in [corners[0], corners[half]] + [corners[j] for j in range(1, n) if j != half]:
            e = _between(c, p)
            if e is not None and e not in ekey:
                ekey[e] = new_e
                new_e += 1
        tris = []
        for j in range(n):
            a, b = corners[j], corners[(j + 1) % n]
            tri = next((t for t in p.link_faces if a in t.verts and b in t.verts and len(t.verts) == 3), None)
            tris.append(tri)
        for j, tri in enumerate(tris):
            if tri is None:
                continue
            start = corners[j] if j < half - 1 else p if j == half - 1 else corners[(j + 1) % n]
            if j == half:
                key = i
            else:
                key = new_f
                new_f += 1
            rotations.append((tri, start, key))
    for k, a, b in snap.edges:
        if a.is_valid and b.is_valid:
            e = _between(a, b)
            if e is not None and e not in ekey:
                ekey[e] = k
    for tri, start, key in rotations:
        keys[start_at(bm, tri, start)] = key
    reorder(bm, vkey, ekey, keys)


# --- Bridge -------------------------------------------------------------------------------------------------------

def bridge_renumber(bm, source, old_edges):
    """Maya polyBridgeEdge between open borders: old ids stay. Each source edge (id order) a - b has a rail of new
    points from each end to the other border. New points level by level, b's rail before a's; new edges: the first
    rail steps (b, a), then per level the next rail steps and the level's rung b - a; new faces per source edge,
    level by level, each starting on a's rail. Returns False when the bridge isn't of that form."""
    old_v = {v for e in old_edges if e.is_valid for v in e.verts}
    rails = {}
    for e in source:
        for v in e.verts:
            if v in rails:
                continue
            rail, prev, cur = [v], None, v
            while True:
                nxt = [x.other_vert(cur) for x in cur.link_edges if x not in old_edges
                       and x.other_vert(cur) is not prev]
                if prev is not None and len(nxt) > 1:      # the rail goes on, the rungs go across
                    d = (cur.co - prev.co).normalized()
                    nxt = [max(nxt, key=lambda x: (x.co - cur.co).normalized().dot(d))]
                if len(nxt) != 1:
                    return False
                prev, cur = cur, nxt[0]
                rail.append(cur)
                if cur in old_v:
                    break
                if len(rail) > len(bm.verts):
                    return False
            rails[v] = rail
    if not rails:
        return False
    k = len(next(iter(rails.values()))) - 2
    if any(len(r) != k + 2 for r in rails.values()):
        return False
    for seq in (bm.verts, bm.edges, bm.faces):
        seq.index_update()
    new_v = {v for r in rails.values() for v in r[1:-1]}
    n_old_v = len(bm.verts) - len(new_v)
    if all(sum(1 for e in source if v in e.verts) == 2 for v in rails) and \
            all(source[i].verts[1] is source[(i + 1) % len(source)].verts[0] for i in range(len(source))):
        _bridge_loop_ids(bm, source, old_edges, rails, k, new_v)
        return True
    if len(source) > 1 and all(source[i].verts[1] is source[i + 1].verts[0] for i in range(len(source) - 1)):
        _bridge_chain_ids(bm, source, old_edges, rails, k, new_v)
        return True
    vkey = {v: v.index for v in bm.verts if v not in new_v}
    ends = [(e.verts[1], e.verts[0]) for e in source]            # (b, a)
    for j in range(1, k + 1):
        for pair in ends:
            for v in pair:
                vkey.setdefault(rails[v][j], n_old_v + len([x for x in vkey if x in new_v]))
    ekey = {e: e.index for e in old_edges if e.is_valid}
    count = [len(ekey)]

    def add(e):
        if e is not None and e not in ekey:
            ekey[e] = count[0]
            count[0] += 1
    for pair in ends:
        for v in pair:
            add(_between(rails[v][0], rails[v][1]))
    for j in range(1, k + 1):
        for pair in ends:
            for v in pair:
                add(_between(rails[v][j], rails[v][j + 1]))
        for b, a in ends:
            add(_between(rails[b][j], rails[a][j]))
    made = {f for r in rails.values() for x, y in zip(r, r[1:]) for e in [_between(x, y)] if e is not None
            for f in e.link_faces}
    n_f = len(bm.faces) - len(made)
    fkey = {f: f.index for f in bm.faces if f not in made}
    starts = {}
    for b, a in ends:
        for j in range(k + 1):
            quad = next((f for f in rails[a][j].link_faces if f in made and f not in fkey
                         and all(x in f.verts for x in (rails[b][j], rails[a][j + 1], rails[b][j + 1]))), None)
            if quad is None:
                continue
            fkey[quad] = n_f
            n_f += 1
            starts[quad] = rails[a][j]
    for f, v in list(starts.items()):
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    reorder(bm, vkey, ekey, fkey)
    return True


def _bridge_chain_ids(bm, source, old_edges, rails, k, new_v):
    """``bridge_renumber`` from an open chain of source edges a_i - b_i (id order, each b the next edge's a; Maya
    2027, parity scenario 462): the chain's vertices walked from its last end back to its first (``back``); new
    points level by level in that order; new edges: the first rail steps of the two ends (last end first), then of
    the inner vertices, then per level each vertex's next step followed by the rung to the vertex before it; new
    faces: the first level in edge order, the others in reverse, each face starting on a's rail. One edge: Maya's
    rule for a single edge (b before a)."""
    back = [source[-1].verts[1]] + [e.verts[0] for e in reversed(source)]
    vkey = {v: v.index for v in bm.verts if v not in new_v}
    for j in range(1, k + 1):
        for v in back:
            vkey.setdefault(rails[v][j], len(vkey))
    ekey = {e: e.index for e in old_edges if e.is_valid}
    count = [len(ekey)]

    def add(e):
        if e is not None and e not in ekey:
            ekey[e] = count[0]
            count[0] += 1
    for v in [back[0], back[-1]] + back[1:-1]:
        add(_between(rails[v][0], rails[v][1]))
    for j in range(1, k + 1):
        for i, v in enumerate(back):
            add(_between(rails[v][j], rails[v][j + 1]))
            if i:
                add(_between(rails[back[i - 1]][j], rails[v][j]))
    made = {f for r in rails.values() for x, y in zip(r, r[1:]) for e in [_between(x, y)] if e is not None
            for f in e.link_faces}
    n_f = len(bm.faces) - len(made)
    fkey = {f: f.index for f in bm.faces if f not in made}
    starts = {}
    for j in range(k + 1):
        for e in (source if j == 0 else list(reversed(source))):
            a, b = e.verts[0], e.verts[1]
            quad = next((f for f in rails[a][j].link_faces if f in made and f not in fkey
                         and all(x in f.verts for x in (rails[b][j], rails[a][j + 1], rails[b][j + 1]))), None)
            if quad is None:
                continue
            fkey[quad] = n_f
            n_f += 1
            starts[quad] = rails[a][j]
    for f, v in list(starts.items()):
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    reorder(bm, vkey, ekey, fkey)


def _bridge_loop_ids(bm, source, old_edges, rails, k, new_v):
    """``bridge_renumber`` between two closed borders (source edges a_i - b_i in id order, each b the next edge's a;
    polyBridgeEdge of a cylinder's removed row, #337): new points level by level in b order; new edges: the first
    rail steps (b order), then per level each b's next step followed by the rung of its edge, the first edge's rung
    last; new faces: the level at the other border first, then the levels from the source border, each level from
    the second edge on, the first edge last, each face starting on a's rail."""
    n = len(source)
    bs = [e.verts[1] for e in source]
    vkey = {v: v.index for v in bm.verts if v not in new_v}
    for j in range(1, k + 1):
        for b in bs:
            vkey.setdefault(rails[b][j], len(vkey))
    ekey = {e: e.index for e in old_edges if e.is_valid}
    count = [len(ekey)]

    def add(e):
        if e is not None and e not in ekey:
            ekey[e] = count[0]
            count[0] += 1
    for b in bs:
        add(_between(rails[b][0], rails[b][1]))
    for j in range(1, k + 1):
        for i, b in enumerate(bs):
            add(_between(rails[b][j], rails[b][j + 1]))
            if i:
                add(_between(rails[bs[i - 1]][j], rails[b][j]))
        add(_between(rails[bs[-1]][j], rails[bs[0]][j]))
    made = {f for r in rails.values() for x, y in zip(r, r[1:]) for e in [_between(x, y)] if e is not None
            for f in e.link_faces}
    n_f = len(bm.faces) - len(made)
    fkey = {f: f.index for f in bm.faces if f not in made}
    starts = {}
    for j in [k] + list(range(k)):
        for i in list(range(1, n)) + [0]:
            a, b = bs[i - 1], bs[i]
            quad = next((f for f in rails[a][j].link_faces if f in made and f not in fkey
                         and all(x in f.verts for x in (rails[b][j], rails[a][j + 1], rails[b][j + 1]))), None)
            if quad is None:
                continue
            fkey[quad] = n_f
            n_f += 1
            starts[quad] = rails[a][j]
    for f, v in list(starts.items()):
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    reorder(bm, vkey, ekey, fkey)


# --- Add Divisions (exponential, 1 level) --------------------------------------------------------------------------

def subdivide_renumber(bm, snap):
    """Maya polySubdivideFacet (exponential, 1 division): old ids stay. Face by face (id order) of the divided
    faces: its centre, then its edges' midpoints in loop order. A split edge keeps its id for the half at its first
    vertex; new edges face by face: the other halves (loop order), then the spokes midpoint - centre. The face keeps
    its id for the piece at its first corner; the pieces at its other corners follow, each starting at the midpoint
    before its corner."""
    old_v = snap.vid
    mids = {}
    for k, a, b in snap.edges:
        if not (a.is_valid and b.is_valid) or _between(a, b) is not None:
            continue
        cand = [m for m in (e.other_vert(a) for e in a.link_edges) if m not in old_v and _between(m, b) is not None]
        if len(cand) == 1:
            mids[(a, b)] = mids[(b, a)] = (k, cand[0], b)
    if not mids:
        return
    vkey = {v: i for v, i in old_v.items() if v.is_valid}
    n_v = [len(vkey)]

    def vadd(v):
        if v is not None and v not in vkey:
            vkey[v] = n_v[0]
            n_v[0] += 1
    ekey, n_e = {}, [len(snap.edges)]

    def eadd(e):
        if e is not None and e not in ekey:
            ekey[e] = n_e[0]
            n_e[0] += 1
    for k, a, b in snap.edges:
        if (a, b) in mids:
            ekey[_between(a, mids[(a, b)][1])] = k
        else:
            e = _between(a, b) if a.is_valid and b.is_valid else None
            if e is not None:
                ekey[e] = k
    fkey, starts, n_f = {}, {}, len(snap.faces)
    for i, corners, f in snap.faces:
        n = len(corners)
        sides = [mids.get((corners[j], corners[(j + 1) % n]), (None, None, None)) for j in range(n)]
        ms = [m for _k, m, _b in sides]
        if any(m is None for m in ms):
            if f.is_valid:
                fkey[f] = i
            continue
        centre = next((c for c in (e.other_vert(ms[0]) for e in ms[0].link_edges)
                       if c not in old_v and all(_between(c, m) is not None for m in ms)), None)
        if centre is None:
            continue
        vadd(centre)
        for m in ms:
            vadd(m)
        for _k, m, second in sides:
            eadd(_between(m, second))
        for m in ms:
            eadd(_between(m, centre))
        for j in range(n):
            before, corner, after = ms[j - 1], corners[j], ms[j]
            piece = next((x for x in corner.link_faces if centre in x.verts and before in x.verts
                          and after in x.verts), None)
            if piece is None or piece in fkey:
                continue
            if j == 0:
                fkey[piece] = i
            else:
                fkey[piece] = n_f
                n_f += 1
            starts[piece] = before
    for f, v in list(starts.items()):
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    reorder(bm, vkey, ekey, fkey)


# --- Extrude Vertex ------------------------------------------------------------------------------------------------

def extrude_vertex_renumber(bm, snap, verts, cuts):
    """Maya polyExtrudeVertex (1 division), after the vertex's edges were split and its faces cut: old ids stay; the
    new points follow the split edges (id order); a split edge keeps its id for the half at its first vertex, the
    other halves follow (edge order), then the cut edges, face by face from the highest face id down. Each face round
    the vertex keeps its id for the triangle at the vertex (starting at the point after it); the rest of the face
    takes a new id (same face order), starting at the old face's first corner."""
    vset = set(verts)
    vkey = {v: i for v, i in snap.vid.items() if v.is_valid}
    n = len(vkey)
    for _k, _a, _b, pts in cuts:
        for p in pts:
            vkey[p] = n
            n += 1
    ekey, counter = {}, [len(snap.edges)]

    def add(e):
        if e is not None and e not in ekey:
            ekey[e] = counter[0]
            counter[0] += 1

    split = {k for k, _a, _b, _p in cuts}
    for k, a, b, pts in cuts:
        chain = [a] + pts + [b]
        ekey[_between(chain[0], chain[1])] = k
    for k, a, b, pts in cuts:
        chain = [a] + pts + [b]
        for x, y in zip(chain[1:], chain[2:]):
            add(_between(x, y))
    for k, a, b in snap.edges:
        if k not in split:
            e = _between(a, b)
            if e is not None:
                ekey.setdefault(e, k)
    fkey, starts, rest = {}, {}, []
    for i, corners, f in sorted(snap.faces, key=lambda t: -t[0]):
        v = next((c for c in corners if c in vset), None)
        if v is None:
            if f.is_valid:
                fkey[f] = i
            continue
        tri = next((t for t in v.link_faces if len(t.verts) == 3 and t not in fkey
                    and all(x is v or x not in snap.vid for x in t.verts)
                    and all(any(x is p for p in _points_of(cuts, corners)) or x is v for x in t.verts)), None)
        if tri is None:
            continue
        seq = [lp.vert for lp in tri.loops]
        j = seq.index(v)
        after = seq[(j + 1) % 3]
        fkey[tri], starts[tri] = i, after
        e = _between(after, seq[(j + 2) % 3])
        add(e)
        others = [c for c in corners if c is not v]
        left = next((x for x in others[0].link_faces if x is not tri and x not in fkey
                     and all(c in x.verts for c in others)), None)
        if left is not None:
            rest.append((left, corners[0] if corners[0] is not v else corners[1]))
    n_f = len(snap.faces)
    for left, first in rest:
        fkey[left], starts[left] = n_f, first
        n_f += 1
    for f, v in list(starts.items()):
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    reorder(bm, vkey, ekey, fkey)


def _points_of(cuts, corners):
    cs = set(corners)
    return [p for _k, a, b, pts in cuts if a in cs and b in cs for p in pts]


# --- Quadrangulate / Flip Triangle Edge ---------------------------------------------------------------------------

def _joined(corners_a, corners_b):
    """Two faces joined across their shared edge as Maya does: the first face's corners from the far end of the
    shared edge (in its winding), then the second face's other corners."""
    n = len(corners_a)
    for j in range(n):
        a, b = corners_a[j], corners_a[(j + 1) % n]
        if a in corners_b and b in corners_b:
            first = corners_a[(j + 1) % n:] + corners_a[:(j + 1) % n]
            m = len(corners_b)
            k = corners_b.index(a)
            rest = [corners_b[(k + x) % m] for x in range(1, m - 1)]
            return first + rest
    return None


def _old_pairs(bm, snap, ekey):
    for k, a, b in snap.edges:
        if a.is_valid and b.is_valid:
            e = _between(a, b)
            if e is not None and e not in ekey:
                ekey[e] = k


def quad_finish(bm, snap):
    """Maya polyQuad: two triangles become one face with the lower id, starting at the far end of the shared edge
    in that triangle; edges and the other faces keep their relative order."""
    old_valid = {f for _i, _c, f in snap.faces if f.is_valid}
    gone = [(i, c) for i, c, f in snap.faces if not f.is_valid]
    fkey, starts = {}, {}
    for f in bm.faces:
        if f in old_valid:
            continue
        vs = set(f.verts)
        parts = sorted((i, c) for i, c in gone if all(x in vs for x in c))
        if len(parts) < 2:
            continue
        fkey[f] = parts[0][0]
        joined = _joined(parts[0][1], parts[1][1]) if len(parts) == 2 else None
        if joined is not None and set(joined) == vs:
            starts[f] = joined[0]
    for f, v in starts.items():
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    for i, _c, f in snap.faces:
        if f.is_valid:
            fkey[f] = i
    ekey = {}
    _old_pairs(bm, snap, ekey)
    reorder(bm, None, ekey, fkey)


def flip_prepare(bm):
    snap = Snapshot(bm)
    snap.flips = []
    for e in snap.selected['EDGE']:
        fs = sorted(e.link_faces, key=lambda f: f.index)
        if len(fs) == 2:
            snap.flips.append((e.index, [lp.vert for lp in fs[0].loops], [lp.vert for lp in fs[1].loops],
                               fs[0].index, fs[1].index))
    return snap


def flip_finish(bm, snap):
    """Maya polyFlipEdge: the edge keeps its id; the two triangles are joined (``_joined``) and cut again along the
    other diagonal: the lower id keeps the piece holding the joined face's first corner, the other piece starts
    where it runs along the new edge."""
    ekey, fkey, starts = {}, {}, {}
    for k, ca, cb, ia, ib in snap.flips:
        q = _joined(ca, cb)
        if q is None or len(q) != 4:
            continue
        a, b = (q[1], q[3]) if _between(q[1], q[3]) is not None else (q[0], q[2])
        e = _between(a, b)
        if e is None or len(e.link_faces) != 2:
            continue
        ekey[e] = k
        for f in e.link_faces:
            if q[0] in f.verts:
                fkey[f], starts[f] = ia, q[0]
            else:
                seq = [lp.vert for lp in f.loops]
                fkey[f] = ib
                starts[f] = next(seq[j] for j in range(len(seq)) if {seq[j], seq[(j + 1) % len(seq)]} == {a, b})
    for f, v in starts.items():
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    for i, _c, f in snap.faces:
        if f.is_valid and f not in fkey:
            fkey[f] = i
    _old_pairs(bm, snap, ekey)
    reorder(bm, None, ekey, fkey)


HOOKS = {
    "mesh.tris_convert_to_quads": (Snapshot, quad_finish),
    "mesh.edge_rotate": (flip_prepare, flip_finish),
    "mesh.poke": (poke_prepare, poke_finish),
    "mesh.edge_collapse": (collapse_prepare_full, collapse_finish),
    "mesh.dissolve_mode": (dissolve_prepare, dissolve_finish),
}
