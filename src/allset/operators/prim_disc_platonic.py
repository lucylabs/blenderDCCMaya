# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya polyDisc and polyPlatonic as data: ``poly_disc`` (an n-sided disc in Quads / Triangles / Pie / Caps / Circle
subdivision) and ``poly_platonic`` (tetrahedron ... icosahedron, subdivided and inflated towards a sphere) return a
``Mesh``. ``_platonic_base`` is also the Soccer Ball's start (prim_shapes_more.py). Pure Python."""

import math

from .prim_nodes import ALL, Mesh, face_order_edges
from .prim_poly import _lerp


# --- polyDisc  ------------------------------------------------------------------------------------------

def _polygon(n, r):
    """polyDisc corners in (x, z): corner i at 90 + 180 / n - 360 i / n degrees (n = 3 -> (-0.866, 0.5),
    (0.866, 0.5), (0, -1))."""
    out = []
    for i in range(n):
        t = math.pi / 2 + math.pi / n - 2 * math.pi * i / n
        out.append((r * math.cos(t), r * math.sin(t)))
    return out


class _Builder:
    def __init__(self):
        self.verts, self.faces, self.index = [], [], {}

    def v(self, p):
        key = tuple(round(c, 7) for c in p)
        if key not in self.index:
            self.index[key] = len(self.verts)
            self.verts.append(tuple(p))
        return self.index[key]


def _disc_2d(n, mode, sub, r):
    """polyDisc in (x, z): list of 2D points and faces."""
    corners = _polygon(n, r)
    b = _Builder()
    centre = (0.0, 0.0)
    if mode in (0, 4):
        if sub == 0:
            b.faces.append([b.v(c) for c in corners])
            return b
        return _disc_kites(n, sub, r, corners, mode == 4)
    if mode == 3:   # Caps: sub + 1 concentric rings, centre fan
        rings = sub + 1
        for k in range(rings):
            s0, s1 = 1 - k / rings, 1 - (k + 1) / rings
            for i in range(n):
                j = (i + 1) % n
                a0, a1 = _lerp(centre, corners[i], s0), _lerp(centre, corners[j], s0)
                if k == rings - 1:
                    b.faces.append([b.v(a0), b.v(a1), b.v(centre)])
                else:
                    b.faces.append([b.v(a0), b.v(a1), b.v(_lerp(centre, corners[j], s1)),
                                    b.v(_lerp(centre, corners[i], s1))])
        return b
    if mode == 1 and n == 3:   # Triangles on a triangle: the triangle itself on a (sub + 1) grid
        _tri_grid(b, corners[0], corners[1], corners[2], sub + 1)
        return b
    tris = [(corners[i], corners[(i + 1) % n], centre) for i in range(n)]
    if mode == 1:
        for t in tris:
            _tri_grid(b, t[0], t[1], t[2], max(sub, 1))
        return b
    # Pie: fan, then (sub - 1) centroid splits
    for _ in range(max(sub, 1) - 1):
        tris = [s for t in tris for s in _centroid_split(t)]
    for t in tris:
        b.faces.append([b.v(p) for p in t])
    return b


def _disc_kites(n, sub, r, corners, circle):
    """Quads / Circle: Maya's order. Level 1 = the corners, the side midpoints (side i = corner i -> i + 1; on the
    circle in Circle mode), the centre and one kite per corner (previous midpoint, corner, next midpoint, centre).
    Each further level splits every quad in four: per face in order its new edge points (edges in corner order;
    a rim edge point on the circle in Circle mode), then its face point (corner average); child k = (point of the edge
    before corner k, corner k, point of the edge after it, face point), faces in parent order."""
    b = _Builder()

    def on_circle(p):
        d = math.hypot(p[0], p[1])
        return (p[0] * r / d, p[1] * r / d) if d else p
    verts = list(corners)
    for i in range(n):
        m = _lerp(corners[i], corners[(i + 1) % n], 0.5)
        verts.append(on_circle(m) if circle else m)
    verts.append((0.0, 0.0))
    rim = {frozenset((i, n + i)) for i in range(n)} | {frozenset(((i + 1) % n, n + i)) for i in range(n)}
    faces = [[n + (i - 1) % n, i, n + i, 2 * n] for i in range(n)]
    for _level in range(sub - 1):
        mids, out, new_rim = {}, [], set()
        for f in faces:
            k = len(f)
            pts = []
            for j in range(k):
                key = frozenset((f[j], f[(j + 1) % k]))
                if key not in mids:
                    m = _lerp(verts[f[j]], verts[f[(j + 1) % k]], 0.5)
                    if key in rim:
                        m = on_circle(m) if circle else m
                        new_rim |= {frozenset((f[j], len(verts))), frozenset((f[(j + 1) % k], len(verts)))}
                    mids[key] = len(verts)
                    verts.append(m)
                pts.append(mids[key])
            fc = len(verts)
            verts.append(tuple(sum(verts[v][c] for v in f) / k for c in range(2)))
            out += [[pts[j - 1], f[j], pts[j], fc] for j in range(k)]
        faces, rim = out, new_rim
    b.verts, b.faces = verts, faces
    return b


def _tri_grid(b, p0, p1, p2, g):
    def pt(i, j):   # i along p0->p1, j along p0->p2
        return tuple(p0[k] + (p1[k] - p0[k]) * i / g + (p2[k] - p0[k]) * j / g for k in range(len(p0)))
    for j in range(g):
        for i in range(g - j):
            b.faces.append([b.v(pt(i, j)), b.v(pt(i + 1, j)), b.v(pt(i, j + 1))])
            if i + j + 1 < g:
                b.faces.append([b.v(pt(i + 1, j)), b.v(pt(i + 1, j + 1)), b.v(pt(i, j + 1))])


def _centroid_split(t):
    c = tuple(sum(p[k] for p in t) / 3 for k in range(len(t[0])))
    return [(t[0], t[1], c), (t[1], t[2], c), (t[2], t[0], c)]


def poly_disc(a):
    n, mode, sub, r = a["sides"], a["subdivisionMode"], a["subdivisions"], a["radius"]
    b = _disc_2d(n, mode, sub, r)
    verts = [(x, 0.0, z) for x, z in b.verts]
    faces = [list(reversed(f)) if _facing_down(verts, f) else f for f in b.faces]
    # UVs: the disc's bounding box left / top edge at (0, 0), 2 x radius = 1 (a hexagon's v runs 0 .. 0.866)
    x0, z1 = min(v[0] for v in verts), max(v[2] for v in verts)
    uvs = [[((verts[v][0] - x0) / (2 * r or 1), (z1 - verts[v][2]) / (2 * r or 1)) for v in f] for f in faces]
    return Mesh(verts, faces, uvs, (), face_order_edges(faces))


def _facing_down(verts, f):
    s = 0.0
    for i in range(len(f)):
        p, q = verts[f[i - 1]], verts[f[i]]
        s += p[2] * q[0] - p[0] * q[2]
    return s < 0


# --- polyPlatonic  ----------------------------------------------------------------------------------------

def _platonic_base(kind):
    phi = (1 + math.sqrt(5)) / 2
    if kind == 0:   # tetrahedron, apex on +Z
        # Maya's tetrahedron: apex +Z, base ring at z = -0.5 (radius 0.866), not the regular -1/3
        k = math.sqrt(0.75)
        v = [(0, 0, 1)] + [(k * math.cos(t), k * math.sin(t), -0.5) for t in (0, 2 * math.pi / 3, -2 * math.pi / 3)]
        f = [[0, 1, 2], [1, 3, 2], [0, 2, 3], [0, 3, 1]]
    elif kind == 1:
        s = 1 / math.sqrt(3)
        v = [(s, s, s), (s, -s, s), (-s, -s, s), (-s, s, s), (s, s, -s), (s, -s, -s), (-s, -s, -s), (-s, s, -s)]
        f = [[0, 3, 2, 1], [7, 4, 5, 6], [2, 6, 5, 1], [0, 4, 7, 3], [2, 3, 7, 6], [1, 5, 4, 0]]
    elif kind == 2:
        v = [(0, 0, 1), (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]
        f = [[1, 2, 0], [2, 3, 0], [3, 4, 0], [0, 4, 1], [5, 2, 1], [5, 3, 2], [5, 4, 3], [5, 1, 4]]
    elif kind == 4:   # icosahedron, poles on Z
        z = 1 / math.sqrt(5)
        rr = 2 / math.sqrt(5)
        v = [(0, 0, -1)]
        v += [(rr * math.cos(math.radians(36 + 72 * k)), rr * math.sin(math.radians(36 + 72 * k)), -z) for k in range(5)]
        v += [(rr * math.cos(math.radians(72 * k)), rr * math.sin(math.radians(72 * k)), z) for k in range(5)]
        v += [(0, 0, 1)]
        f = [[0, 2, 1], [0, 3, 2], [0, 4, 3], [0, 5, 4], [0, 1, 5], [1, 2, 7], [2, 3, 8], [3, 4, 9], [4, 5, 10],
             [5, 1, 6], [1, 7, 6], [2, 8, 7], [3, 9, 8], [4, 10, 9], [5, 6, 10], [6, 7, 11], [7, 8, 11], [8, 9, 11],
             [9, 10, 11], [10, 6, 11]]
    else:   # dodecahedron: (+-1, +-1, +-1) and (0, +-1/phi, +-phi) cycles over sqrt(3), Maya's order
        q, g = 1 / phi, phi
        raw = [(0, -q, -g), (-q, -g, 0), (-g, 0, -q), (-1, -1, -1), (-1, -1, 1), (0, -q, g), (-q, g, 0), (-g, 0, q),
               (-1, 1, -1), (-1, 1, 1), (0, q, -g), (q, -g, 0), (g, 0, -q), (1, -1, -1), (1, -1, 1), (0, q, g),
               (q, g, 0), (g, 0, q), (1, 1, -1), (1, 1, 1)]
        s3 = math.sqrt(3)
        v = [(x / s3, y / s3, z / s3) for x, y, z in raw]
        f = []
        for nrm in [(0, g, 1), (0, g, -1), (0, -g, 1), (0, -g, -1), (g, 1, 0), (g, -1, 0), (-g, 1, 0), (-g, -1, 0),
                    (1, 0, g), (1, 0, -g), (-1, 0, g), (-1, 0, -g)]:
            five = sorted(range(20), key=lambda i: -sum(v[i][k] * nrm[k] for k in range(3)))[:5]
            cx = [sum(v[i][k] for i in five) / 5 for k in range(3)]
            ref = [v[five[0]][k] - cx[k] for k in range(3)]
            ref2 = (nrm[1] * ref[2] - nrm[2] * ref[1], nrm[2] * ref[0] - nrm[0] * ref[2],
                    nrm[0] * ref[1] - nrm[1] * ref[0])

            def ang(i, ref=ref, ref2=ref2, cx=cx):
                d = [v[i][k] - cx[k] for k in range(3)]
                return math.atan2(sum(d[k] * ref2[k] for k in range(3)), sum(d[k] * ref[k] for k in range(3)))
            f.append(sorted(five, key=ang))
    return [tuple(float(c) for c in p) for p in v], f


def poly_platonic(a):
    kind, mode, sub, r, infl = (a["primitive"], a["subdivisionMode"], a["subdivisions"], a["radius"],
                                a["sphericalInflation"])
    base_v, base_f = _platonic_base(kind)
    b = _Builder()
    polys = [[base_v[i] for i in f] for f in base_f]
    if mode == 3:   # Caps: sub + 1 rings per face, centre fan
        for p in polys:
            n = len(p)
            c = tuple(sum(q[k] for q in p) / n for k in range(3))
            rings = sub + 1
            for k in range(rings):
                s0, s1 = 1 - k / rings, 1 - (k + 1) / rings
                for i in range(n):
                    j = (i + 1) % n
                    a0, a1 = _lerp(c, p[i], s0), _lerp(c, p[j], s0)
                    if k == rings - 1:
                        b.faces.append([b.v(a0), b.v(a1), b.v(c)])
                    else:
                        b.faces.append([b.v(a0), b.v(a1), b.v(_lerp(c, p[j], s1)), b.v(_lerp(c, p[i], s1))])
    elif sub == 0:      # Maya keeps the solid's own vertex order
        for q in base_v:
            b.v(q)
        for p in polys:
            b.faces.append([b.v(q) for q in p])
    elif mode == 0:   # Quads: each n-gon -> n quads, then each quad -> 4 per further level
        quads = []
        for p in polys:
            n = len(p)
            c = tuple(sum(q[k] for q in p) / n for k in range(3))
            for i in range(n):
                quads.append([p[i], _lerp(p[i], p[(i + 1) % n], 0.5), c, _lerp(p[i - 1], p[i], 0.5)])
        for _ in range(sub - 1):
            nq = []
            for q in quads:
                c = tuple(sum(x[k] for x in q) / 4 for k in range(3))
                m = [_lerp(q[i], q[(i + 1) % 4], 0.5) for i in range(4)]
                for i in range(4):
                    nq.append([q[i], m[i], c, m[i - 1]])
            quads = nq
        for q in quads:
            b.faces.append([b.v(x) for x in q])
    elif mode == 1:   # Triangles: n-gons fan first, then midpoint splits
        tris, levels = [], sub
        for p in polys:
            if len(p) == 3:
                tris.append(tuple(p))
            else:
                c = tuple(sum(q[k] for q in p) / len(p) for k in range(3))
                tris += [(p[i], p[(i + 1) % len(p)], c) for i in range(len(p))]
        if any(len(p) > 3 for p in polys):
            levels -= 1
        for _ in range(levels):
            nt = []
            for t in tris:
                m = [_lerp(t[i], t[(i + 1) % 3], 0.5) for i in range(3)]
                nt += [(t[0], m[0], m[2]), (m[0], t[1], m[1]), (m[2], m[1], t[2]), (m[0], m[1], m[2])]
            tris = nt
        for t in tris:
            b.faces.append([b.v(x) for x in t])
    else:   # Pie: centroid fan, then centroid splits
        tris = []
        for p in polys:
            c = tuple(sum(q[k] for q in p) / len(p) for k in range(3))
            tris += [(p[i], p[(i + 1) % len(p)], c) for i in range(len(p))]
        for _ in range(sub - 1):
            tris = [s for t in tris for s in _centroid_split(t)]
        for t in tris:
            b.faces.append([b.v(x) for x in t])
    verts = []
    for p in b.verts:
        n = math.sqrt(sum(x * x for x in p)) or 1.0
        s = (1 - infl) + infl / n
        verts.append(tuple(x * s * r for x in p))
    # UVs (Maya 2027, icosahedron, parity scenario 77): u = 0.75 - atan2(z, x) / 2 pi in (0.25, 1.25], v = 0.5 +
    # asin(y) / pi; a face spanning more than half the width has its corners past the middle moved back by 1
    uvs = []
    for f in b.faces:
        us = [0.75 - math.atan2(verts[v][2], verts[v][0]) / (2 * math.pi) for v in f]
        lo = min(us)
        if max(us) - lo > 0.5 + 1e-6:
            us = [u - 1.0 if u > lo + 0.5 else u for u in us]
        uvs.append([(u, 0.5 + math.asin(max(-1.0, min(1.0, verts[v][1] / (r or 1)))) / math.pi)
                    for u, v in zip(us, f)])
    edges = None
    if sub == 0:        # a mesh made from a face list: edges as the faces' corners first meet them
        seen, edges = set(), []
        for f in b.faces:
            for i in range(len(f)):
                key = frozenset((f[i], f[(i + 1) % len(f)]))
                if key not in seen:
                    seen.add(key)
                    edges.append((f[i], f[(i + 1) % len(f)]))
    return Mesh(verts, b.faces, uvs, ALL if sub == 0 else (), edges)
