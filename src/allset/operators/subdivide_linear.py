# SPDX-License-Identifier: GPL-3.0-or-later
"""Edit Mesh > Add Divisions, linear (polySubdivideFacet -sbm 1 -duv U -dvv V) with Maya's numbering.

Each quad becomes a U x V grid (U along its first edge); its edges are split, the neighbours' too. Other faces: each
edge into U (no renumbering). Numbering (Maya 2027, parity 47_add_divisions_linear):

- Old vertices, edges and faces keep their ids. The face's edges are split in descending edge id, each from its first
  vertex; a split edge keeps its id for the piece at its first vertex, the other pieces follow in order.
- Maya then cuts the face like polySplit: first the column lines (corner 0 side first), each from the face's first
  edge to its third, making the inner points; then the rows, out of the last column line: to its right going up,
  then to its left going back down (and so on for the lines before it). Each cut gives its edges in cut order.
- A cut splits one piece in two: the piece holding the face's first corner and its next corner keeps the piece's id
  (and first corner); the other piece is a new face that starts at the cut's end.
"""

import bmesh


def linear_divide(bm, faces, du, dv):
    """Divide ``faces`` (BMFaces) of ``bm`` into ``du`` x ``dv`` grids and give the mesh Maya's ids."""
    from .maya_ids import reorder, start_at
    faces = sorted((f for f in faces if f.is_valid), key=lambda f: f.index)
    quads_only = all(len(f.verts) == 4 for f in faces)
    for seq in (bm.verts, bm.edges, bm.faces):
        seq.index_update()
    vkey = {v: v.index for v in bm.verts}
    old_edges = [(e.index, e.verts[0], e.verts[1]) for e in bm.edges]
    edge_id = {frozenset((a, b)): k for k, a, b in old_edges}
    fkey = {f: f.index for f in bm.faces}
    n_f = len(bm.faces)
    ekey_pairs = []                    # (a, b, id) for every edge with a known id, resolved at the end
    new_pairs = []                     # (a, b) new edges in Maya order
    split = {}                         # old edge id -> points from its first vertex to its second (ends included)
    starts = {}
    for face in faces:
        if not face.is_valid:
            continue
        if len(face.verts) != 4:
            bmesh.ops.subdivide_edges(bm, edges=list(face.edges), cuts=du - 1)
            continue
        corners = [lp.vert for lp in face.loops]
        sides = []
        for k in range(4):
            a, b = corners[k], corners[(k + 1) % 4]
            sides.append((edge_id.get(frozenset((a, b))), a, b, du if k % 2 == 0 else dv))
        for k_id, a, b, n in sorted(sides, key=lambda s: -(s[0] if s[0] is not None else -1)):
            if k_id is None or k_id in split:
                continue
            first, second = next((x, y) for kk, x, y in old_edges if kk == k_id)
            pts = [first]
            edge, start = bm.edges.get((first, second)), first
            for step in range(n - 1):
                _e, start = bmesh.utils.edge_split(edge, start, 1.0 / (n - step))
                pts.append(start)
                vkey[start] = len(vkey)
                edge = bm.edges.get((start, second))
            pts.append(second)
            split[k_id] = pts
            ekey_pairs.append((pts[0], pts[1], k_id))
            new_pairs += list(zip(pts[1:-1], pts[2:]))
        # the face is now a ring: corner 0, du - 1 new, corner 1, dv - 1 new, corner 2, ... (its own loop order)
        seq = [lp.vert for lp in face.loops]
        s0 = seq.index(corners[0])
        seq = seq[s0:] + seq[:s0]
        grid = [[None] * (du + 1) for _ in range(dv + 1)]
        for i in range(du + 1):
            grid[0][i] = seq[i]
            grid[dv][du - i] = seq[du + dv + i]
        for j in range(dv + 1):
            grid[j][du] = seq[du + j]
            grid[dv - j][0] = seq[(2 * du + dv + j) % len(seq)]
        for i in range(1, du):              # inner points line by line (Maya's column cuts)
            for j in range(1, dv):
                grid[j][i] = bm.verts.new(grid[j][0].co.lerp(grid[j][du].co, i / du))
                vkey[grid[j][i]] = len(vkey)
        mat, smooth = face.material_index, face.smooth
        fid = fkey.pop(face)
        bm.faces.remove(face)
        cells = {}
        for j in range(dv):
            for i in range(du):
                quad = (grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i])
                nf = bm.faces.new(quad)
                nf.material_index, nf.smooth = mat, smooth
                cells[frozenset(quad)] = nf
        if not quads_only:
            continue
        # Maya's cuts on the face, as vertex paths
        cuts = [[grid[j][i] for j in range(dv + 1)] for i in range(1, du)]
        if du == 1:
            cuts += [[grid[j][0], grid[j][1]] for j in range(1, dv)]
        else:
            last = du - 1
            cuts += [[grid[j][last], grid[j][last + 1]] for j in range(1, dv)]
            for i in range(last, 0, -1):
                cuts += [[grid[j][i], grid[j][i - 1]] for j in range(dv - 1, 0, -1)]
        pieces = {fid: seq}
        for path in cuts:
            p0, pk = path[0], path[-1]
            hit = next(((k, p) for k, p in pieces.items() if p0 in p and pk in p), None)
            if hit is None:
                continue
            k, p = hit
            a, b = p.index(p0), p.index(pk)
            n = len(p)
            one = [p[(a + t) % n] for t in range((b - a) % n + 1)] + path[-2:0:-1]
            two = [p[(b + t) % n] for t in range((a - b) % n + 1)] + path[1:-1]
            head = (p[0], p[1])

            def keeps(q, head=head):
                return any(q[t] is head[0] and q[(t + 1) % len(q)] is head[1] for t in range(len(q)))
            keep, new = (one, two) if keeps(one) else (two, one)
            r = keep.index(p[0])
            pieces[k] = keep[r:] + keep[:r]
            r = new.index(pk)
            pieces[n_f] = new[r:] + new[:r]
            n_f += 1
            new_pairs += list(zip(path, path[1:]))
        for k, p in pieces.items():
            nf = cells.get(frozenset(p))
            if nf is not None:
                fkey[nf] = k
                starts[nf] = p[0]
    bm.normal_update()
    if not quads_only:
        return
    ekey = {}
    for k, a, b in old_edges:
        e = bm.edges.get((a, b))
        if e is not None:
            ekey[e] = k
    for a, b, k in ekey_pairs:
        e = bm.edges.get((a, b))
        if e is not None:
            ekey[e] = k
    n_e = len(old_edges)
    for a, b in new_pairs:
        e = bm.edges.get((a, b))
        if e is not None and e not in ekey:
            ekey[e] = n_e
            n_e += 1
    for f, v in list(starts.items()):
        nf = start_at(bm, f, v)
        if nf is not f:
            fkey[nf] = fkey.pop(f)
    reorder(bm, {v: k for v, k in vkey.items() if v.is_valid}, ekey, {f: k for f, k in fkey.items() if f.is_valid})
