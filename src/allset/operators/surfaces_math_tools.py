# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Surfaces menu tools on the kit's NURBS maths, bpy-free: Extend, Offset, Bevel, Align, Stitch (global /
points), Circular and Freeform Fillet, Intersect, Project Curve, Project Tangent and the curve-on-surface helpers
(closest point, ray projection, offset / extend on the surface).

Same conventions as ``surfaces_math`` (Maya knot lists, ``Surf.cvs[u][v]`` u-major, periodic directions with their
wrap CVs, every rule rotation-free). A curve on a surface is kept as a 3D curve whose CVs are the surface points of
its UV CVs (the kit has no UV-space curves): ``on_surface`` maps 3D CVs to UVs and back.

Exact where Maya's result is exact: Extend (a Bezier span along the end tangent), Align (the first surface moved),
Global Stitch / Stitch Surface Points (the CVs met halfway), Project Curve and Intersect when the result is a
re-parameterisation of an existing curve (the Bezier spans of the curve / isoparm, Maya's output for a flat surface),
Circular Fillet of two planes (a cubic arc, handles 4/3 tan(angle / 4) r), Project Tangent. Offset, Bevel's offset
rows, Freeform Fillet, Intersect's general case and Offset / Extend Curve on Surface are Maya's tolerance refits:
here an interpolation at the Greville points of the input's own knots (same shape within the fit, other CV counts).
"""

import math

from . import curves_math as cm
from .surfaces_math_base import (Crv, Surf, add, sub, mul, dot, cross, norm, domain, greville, _basis_row,
                                 _combine, transpose, open_periodic_curve)

EPS = 1e-9


def _unit(a, fallback=(0.0, 0.0, 1.0)):
    n = norm(a)
    return mul(a, 1.0 / n) if n > 1e-15 else fallback


def _mid(a, b):
    return mul(add(a, b), 0.5)


# --- evaluation -------------------------------------------------------------------------------------------------

def wrap(knots, degree, periodic, t):
    """``t`` inside the knot list's domain: wrapped for a periodic direction, clamped otherwise."""
    a, b = domain(knots, degree)
    if periodic:
        return a + (t - a) % (b - a)
    return min(max(t, a), b)


def derivs(s, u, v):
    """(point, dS/du, dS/dv) of Surf ``s`` at (u, v)."""
    u = wrap(s.knots_u, s.degree_u, s.periodic_u, u)
    v = wrap(s.knots_v, s.degree_v, s.periodic_v, v)
    nu, nv = s.num_cvs
    out = []
    for du, dv in ((0, 0), (1, 0), (0, 1)):
        ru = _basis_row(s.knots_u, s.degree_u, nu, u, du)
        rv = _basis_row(s.knots_v, s.degree_v, nv, v, dv)
        p = (0.0, 0.0, 0.0)
        for i, w in enumerate(ru):
            if w:
                p = add(p, mul(_combine(rv, s.cvs[i]), w))
        out.append(p)
    return out


def normal(s, u, v):
    """Unit normal dS/du x dS/dv (Maya's surface normal); at a pole, the normal just inside the domain."""
    (a, b), (c, d) = s.domain_u(), s.domain_v()
    n = (0.0, 0.0, 0.0)
    for k in range(5):
        f = 0.0 if k == 0 else 10.0 ** (k - 8)
        uu = u if s.periodic_u else u + ((a + b) / 2.0 - u) * f
        vv = v if s.periodic_v else v + ((c + d) / 2.0 - v) * f
        _p, su, sv = derivs(s, uu, vv)
        n = cross(su, sv)
        if norm(n) > 1e-12 * max(1.0, norm(su) * norm(sv)):
            break
    return _unit(n)


def _solve2(a11, a12, a22, b1, b2):
    det = a11 * a22 - a12 * a12
    if abs(det) < 1e-30:
        return (b1 / a11 if abs(a11) > 1e-30 else 0.0), (b2 / a22 if abs(a22) > 1e-30 else 0.0)
    return (b1 * a22 - b2 * a12) / det, (a11 * b2 - a12 * b1) / det


def _search(s, residual, grid=16):
    """(u, v) minimising |residual| over the surface: a grid search refined by Gauss-Newton. ``residual(P, Su, Sv)``
    returns (r, Ju, Jv) (the residual vector and its derivatives along u and v)."""
    (a, b), (c, d) = s.domain_u(), s.domain_v()
    best = None
    for i in range(grid + 1):
        u = a + (b - a) * i / grid
        for j in range(grid + 1):
            v = c + (d - c) * j / grid
            r = residual(*derivs(s, u, v))[0]
            e = dot(r, r)
            if best is None or e < best[0] - 1e-18:
                best = (e, u, v)
    _e, u, v = best
    for _ in range(40):
        r, ju, jv = residual(*derivs(s, u, v))
        du, dv = _solve2(dot(ju, ju), dot(ju, jv), dot(jv, jv), -dot(ju, r), -dot(jv, r))
        nu_ = wrap(s.knots_u, s.degree_u, s.periodic_u, u + du)
        nv_ = wrap(s.knots_v, s.degree_v, s.periodic_v, v + dv)
        done = abs(nu_ - u) < 1e-13 * max(1.0, b - a) and abs(nv_ - v) < 1e-13 * max(1.0, d - c)
        u, v = nu_, nv_
        if done:
            break
    return u, v


def closest_uv(s, p):
    """(u, v) of the point of ``s`` closest to ``p``."""
    return _search(s, lambda P, su, sv: (sub(P, p), su, sv))


def ray_uv(s, p, direction):
    """(u, v) where the line through ``p`` along ``direction`` meets ``s`` (the closest approach when it misses)."""
    d = _unit(direction)

    def residual(P, su, sv):
        r = sub(P, p)
        return (sub(r, mul(d, dot(r, d))), sub(su, mul(d, dot(su, d))), sub(sv, mul(d, dot(sv, d))))
    return _search(s, residual)


def is_planar(s, tol=1e-6):
    """(point, unit normal) when every CV of ``s`` lies in one plane, else None."""
    (a, b), (c, d) = s.domain_u(), s.domain_v()
    p0 = s.point((a + b) / 2.0, (c + d) / 2.0)
    n = normal(s, (a + b) / 2.0, (c + d) / 2.0)
    size = max(1.0, max(norm(sub(q, p0)) for row in s.cvs for q in row))
    if all(abs(dot(sub(q, p0), n)) <= tol * size for row in s.cvs for q in row):
        return p0, n
    return None


# --- curves -----------------------------------------------------------------------------------------------------

def bezier_pieces(cvs, knots, degree):
    """Bezier CVs of each span of the curve's domain (open or periodic: blossoms of the span's polynomial), and the
    span breaks."""
    a, b = domain(knots, degree)
    brk = sorted({k for k in knots if a - EPS <= k <= b + EPS})
    pieces, used = [], [brk[0]]
    for x0, x1 in zip(brk, brk[1:]):
        if x1 - x0 < EPS:
            continue
        m = (x0 + x1) / 2.0
        pieces.append([tuple(cm.blossom(cvs, knots, degree, m, [x0] * (degree - k) + [x1] * k))
                       for k in range(degree + 1)])
        used.append(x1)
    return pieces, used


def bezier_curve(pieces, breaks, degree):
    """One curve from Bezier pieces (knots of full multiplicity at the breaks): (cvs, Maya knots)."""
    cvs = list(pieces[0])
    for pc in pieces[1:]:
        cvs += list(pc[1:])
    knots = []
    for x in breaks:
        knots += [float(x)] * degree
    return cvs, knots


def _span_param_curve(cvs, knots, degree, t, der=0):
    return cm.evaluate(cvs, knots, degree, t, None, deriv=der)


def interpolate_at_greville(knots, degree, n, points_at):
    """CVs (open knots, ``n`` CVs) of the curve through ``points_at(t)`` at the Greville parameters."""
    g = greville(knots, degree, n)
    A = [_basis_row(knots, degree, n, t) for t in g]
    return [tuple(p) for p in cm.solve(A, [points_at(t) for t in g])]


def _interp_periodic(knots, degree, n_total, points_at):
    """Periodic curve's CVs (``n_total`` with the wrap CVs) through ``points_at`` at the unique CVs' Greville
    parameters."""
    a, b = domain(knots, degree)
    per = b - a
    nu = n_total - degree
    g = greville(knots, degree, n_total)[:nu]
    rows, rhs = [], []
    for t in g:
        tt = a + (t - a) % per
        row = _basis_row(knots, degree, n_total, tt)
        folded = [0.0] * nu
        for i, w in enumerate(row):
            folded[i % nu] += w
        rows.append(folded)
        rhs.append(points_at(tt))
    sol = [tuple(p) for p in cm.solve(rows, rhs)]
    return sol + sol[:degree]


# --- Extend Surface ---------------------------------------------------------------------------------------------

def extend_surface(s, direction="V", side=0, distance=1.0, extrapolate=False):
    """Maya Extend Surface: a Bezier span added to the end (``side`` 0), start (1) or both (2) of ``direction``
    ("U", "V" or "BOTH"), each CV line continued along its end tangent by ``distance`` (``extrapolate``: the end span's
    own polynomial instead); the joint keeps full multiplicity (C0, the old CVs unchanged)."""
    if direction == "BOTH":
        return extend_surface(extend_surface(s, "U", side, distance, extrapolate), "V", side, distance, extrapolate)
    w = transpose(s) if direction == "V" else s.copy()
    if w.periodic_u:
        raise ValueError("a periodic direction can't be extended")
    deg = w.degree_u
    cvs, knots = [list(r) for r in w.cvs], list(w.knots_u)
    for at_end in ((True,) if side == 0 else (False,) if side == 1 else (False, True)):
        if not at_end:
            cvs = cvs[::-1]
            a, b = knots[0], knots[-1]
            knots = [a + b - k for k in reversed(knots)]
        last, prev = cvs[-1], cvs[-2]
        end = knots[-1]
        prev_k = max(k for k in knots if k < end - EPS)
        lens = [norm(sub(p, q)) for p, q in zip(last, prev)]
        mean = sum(lens) / len(lens) if lens else 1.0
        h = distance * (end - prev_k) / (deg * mean) if mean > 1e-15 else distance
        rows = []
        for k in range(1, deg + 1):
            row = []
            for j, (p, q) in enumerate(zip(last, prev)):
                if extrapolate:
                    line = [r[j] for r in cvs]
                    row.append(tuple(cm.blossom(line, knots, deg, end - EPS,
                                                [end] * (deg - k) + [end + h] * k)))
                else:
                    row.append(add(p, mul(_unit(sub(p, q)), distance * k / deg)))
            rows.append(row)
        cvs = cvs + rows
        knots = knots + [end + h] * deg
        if not at_end:
            cvs = cvs[::-1]
            a, b = knots[0], knots[-1]
            knots = [a + b - k for k in reversed(knots)]
    out = Surf(cvs, knots, w.knots_v, w.degree_u, w.degree_v, False, w.periodic_v)
    return transpose(out) if direction == "V" else out


# --- Offset Surface ---------------------------------------------------------------------------------------------

def offset_surface(s, distance):
    """Offset Surface (Maya's surface fit modelled): the points ``distance`` along the normal at the Greville
    parameters of the CVs, interpolated with ``s``'s knots (V first, then U)."""
    nu, nv = s.num_cvs
    gu = greville(s.knots_u, s.degree_u, nu)

    def off(u, v):
        return add(s.point(wrap(s.knots_u, s.degree_u, s.periodic_u, u),
                           wrap(s.knots_v, s.degree_v, s.periodic_v, v)), mul(normal(s, u, v), distance))
    # rows at the U Greville parameters, fitted along V; then each V column fitted along U
    rows = []
    for i in range(nu):
        u = wrap(s.knots_u, s.degree_u, s.periodic_u, gu[i])
        if s.periodic_v:
            rows.append(_interp_periodic(s.knots_v, s.degree_v, nv, lambda v, u=u: off(u, v)))
        else:
            rows.append(interpolate_at_greville(s.knots_v, s.degree_v, nv, lambda v, u=u: off(u, v)))
    # rows[i] = the offset isoparm at gu[i] (as V CVs): solve along U so the surface takes them at gu
    cols = []
    for j in range(nv):
        pts = [rows[i][j] for i in range(nu)]
        A = [_basis_row(s.knots_u, s.degree_u, nu, wrap(s.knots_u, s.degree_u, s.periodic_u, t)) for t in gu]
        if s.periodic_u:
            m = nu - s.degree_u
            A = [[sum(r[k] for k in range(len(r)) if k % m == c) for c in range(m)] for r in A[:m]]
            sol = [tuple(p) for p in cm.solve(A, pts[:m])]
            cols.append(sol + sol[:s.degree_u])
        else:
            cols.append([tuple(p) for p in cm.solve(A, pts)])
    cvs = [[cols[j][i] for j in range(nv)] for i in range(nu)]
    return Surf(cvs, s.knots_u, s.knots_v, s.degree_u, s.degree_v, s.periodic_u, s.periodic_v)


# --- Bevel ------------------------------------------------------------------------------------------------------

def bevel_profile(width, depth, extrude_depth):
    """(offset, height) of each U row of Maya's default bevel (front bevel, extrusion, back bevel; straight: one
    Bezier span each)."""
    rows = [(width * k / 3.0, depth * k / 3.0) for k in range(4)]
    rows += [(width, depth + extrude_depth * k / 3.0) for k in range(1, 4)]
    rows += [(width * (1.0 - k / 3.0), depth + extrude_depth + depth * k / 3.0) for k in range(1, 4)]
    return rows


def bevel(c, width=0.5, depth=0.5, extrude_depth=1.0):
    """Surfaces > Bevel of planar curve ``c`` (Crv; a periodic one opened at its start): U = the profile rows of
    ``bevel_profile`` (knots 0..3), V = the curve offset outward by each row's offset (interpolated at its Greville
    points) and moved along the curve normal by the row's height."""
    c = open_periodic_curve(c) if c.periodic else c
    from .surfaces_math import newell
    pts = list(c.cvs)
    try:
        n = newell(pts)
    except ValueError:
        n = (0.0, 0.0, 1.0)
    deg = c.degree
    nc = len(c.cvs)

    def off(w, h, t):
        p = _span_param_curve(c.cvs, c.knots, deg, t)
        tan = _unit(_span_param_curve(c.cvs, c.knots, deg, t, 1), n)
        m = _unit(cross(tan, n))
        return add(add(p, mul(m, w)), mul(n, h))
    rows = []
    for w, h in bevel_profile(width, depth, extrude_depth):
        if abs(w) < EPS:
            rows.append([add(p, mul(n, h)) for p in c.cvs])
        else:
            rows.append(interpolate_at_greville(c.knots, deg, nc, lambda t, w=w, h=h: off(w, h, t)))
    knots_u = [0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 2.0, 2.0, 2.0, 3.0, 3.0, 3.0]
    return Surf(rows, knots_u, c.knots, 3, deg, False, False)


# --- edges / isoparms ------------------------------------------------------------------------------------------

def edge_line(s, direction, t):
    """CV line of the boundary isoparm ``direction``[t] (Maya ``srf.u[t]``): (cvs along the edge, cvs one row in,
    knots, degree), or None when ``t`` is not at an end of the domain."""
    if direction == "U":
        a, b = s.domain_u()
        if abs(t - b) < 1e-7:
            return list(s.cvs[-1]), list(s.cvs[-2]), list(s.knots_v), s.degree_v
        if abs(t - a) < 1e-7:
            return list(s.cvs[0]), list(s.cvs[1]), list(s.knots_v), s.degree_v
        return None
    w = transpose(s)
    return edge_line(w, "U", t)


def isoparm_points(s, direction, t, count=9):
    from .surfaces_math_edit import isoparm
    c = isoparm(s, direction, t)
    a, b = domain(c.knots, c.degree)
    return [tuple(cm.evaluate(c.cvs, c.knots, c.degree, a + (b - a) * i / (count - 1))) for i in range(count)]


def align_offset(sa, da, ta, sb, db, tb):
    """Translation moving isoparm ``da``[ta] of ``sa`` onto ``db``[tb] of ``sb`` (Maya Align, positional continuity,
    the first surface moved): the mean offset of the two isoparms' points, the second one turned to run the same
    way."""
    pa = isoparm_points(sa, da, ta)
    pb = isoparm_points(sb, db, tb)
    if dot(sub(pa[-1], pa[0]), sub(pb[-1], pb[0])) < 0:
        pb = pb[::-1]
    off = (0.0, 0.0, 0.0)
    for p, q in zip(pa, pb):
        off = add(off, sub(q, p))
    return mul(off, 1.0 / len(pa))


def translated(s, off):
    return Surf([[add(p, off) for p in row] for row in s.cvs], s.knots_u, s.knots_v, s.degree_u, s.degree_v,
                s.periodic_u, s.periodic_v)


# --- stitching -----------------------------------------------------------------------------------------------

def _edges(s):
    """The four boundary CV lines of an open direction: (key, [(i, j) ...])."""
    nu, nv = s.num_cvs
    out = []
    if not s.periodic_u:
        out += [("u0", [(0, j) for j in range(nv)]), ("u1", [(nu - 1, j) for j in range(nv)])]
    if not s.periodic_v:
        out += [("v0", [(i, 0) for i in range(nu)]), ("v1", [(i, nv - 1) for i in range(nu)])]
    return out


def global_stitch(surfaces, max_separation=0.1):
    """Maya Global Stitch (positions): every pair of boundary CV lines of two surfaces lying within
    ``max_separation`` of each other meet halfway. Returns new Surfs (same order)."""
    cvs = [[list(r) for r in s.cvs] for s in surfaces]
    for a in range(len(surfaces)):
        for b in range(a + 1, len(surfaces)):
            for _ka, ea in _edges(surfaces[a]):
                pa = [cvs[a][i][j] for i, j in ea]
                if max(norm(sub(p, pa[0])) for p in pa) < EPS:
                    continue                                    # a pole
                for _kb, eb in _edges(surfaces[b]):
                    if len(eb) != len(ea):
                        continue
                    for order in (eb, eb[::-1]):
                        qb = [cvs[b][i][j] for i, j in order]
                        if max(norm(sub(p, q)) for p, q in zip(pa, qb)) <= max_separation:
                            for (ia, ja), (ib, jb), p, q in zip(ea, order, pa, qb):
                                m = _mid(p, q)
                                cvs[a][ia][ja] = m
                                cvs[b][ib][jb] = m
                            break
    return [Surf(c, s.knots_u, s.knots_v, s.degree_u, s.degree_v, s.periodic_u, s.periodic_v)
            for c, s in zip(cvs, surfaces)]


# --- fillets -------------------------------------------------------------------------------------------------------

def _arc(c, ta, tb, r):
    """Cubic Bezier approximation of the circular arc of centre ``c`` from ``ta`` to ``tb`` (handles 4/3 tan(angle
    / 4) r, the tangents at the ends)."""
    ua, ub = _unit(sub(ta, c)), _unit(sub(tb, c))
    ang = math.acos(max(-1.0, min(1.0, dot(ua, ub))))
    k = 4.0 / 3.0 * math.tan(ang / 4.0) * r
    da = _unit(sub(ub, mul(ua, dot(ub, ua))))
    db = _unit(sub(ua, mul(ub, dot(ua, ub))))
    return [ta, add(ta, mul(da, k)), add(tb, mul(db, k)), tb]


def circular_fillet(sa, sb, ra=1.0, rb=1.0):
    """Maya Circular Fillet of two planar surfaces: the rolling-ball surface on the normals' side, one cubic span
    each way: U along the planes' intersection (over the part both surfaces cover), V the arc from the first
    surface's tangent line to the second's."""
    pla, plb = is_planar(sa), is_planar(sb)
    if pla is None or plb is None:
        raise ValueError("only planar surfaces are supported")
    (pa, na), (pb, nb) = pla, plb
    L = cross(nb, na)
    if norm(L) < 1e-9:
        raise ValueError("the surfaces are parallel")
    L = _unit(L)
    # centre line: na . c = ra + na . pa, nb . c = rb + nb . pb, L . c = 0
    rows = [list(na), list(nb), list(L)]
    rhs = [(ra + dot(na, pa),) * 3, (rb + dot(nb, pb),) * 3, (0.0,) * 3]
    c = tuple(x[0] for x in cm.solve(rows, rhs))
    ta, tb = sub(c, mul(na, ra)), sub(c, mul(nb, rb))
    arc = _arc(c, ta, tb, (ra + rb) / 2.0)

    def extent(s):
        vals = [dot(p, L) for row in s.cvs for p in row]
        return min(vals), max(vals)
    (a0, a1), (b0, b1) = extent(sa), extent(sb)
    lo, hi = max(a0, b0), min(a1, b1)
    if hi <= lo:
        raise ValueError("the surfaces don't overlap along their intersection")
    cvs = [[add(p, mul(L, lo + (hi - lo) * i / 3.0)) for p in arc] for i in range(4)]
    return Surf(cvs, [0.0, 0.0, 0.0, 1.0, 1.0, 1.0], [0.0, 0.0, 0.0, 1.0, 1.0, 1.0], 3, 3)


def freeform_fillet(edge_a, edge_b, depth=0.5, bias=0.0):
    """Maya Freeform Fillet between two boundary edges (``edge_line`` tuples): U = a two-span cubic from the first
    edge (leaving along the first surface) to the second (entering the second surface), tangent lengths ``depth`` x
    a third of the gap, the middle CV between them (moved by ``bias`` towards the second edge); V = the first
    edge's knots."""
    ea, ia, knots, deg = edge_a
    eb, ib, _kb, _db = edge_b
    if len(ea) != len(eb):
        raise ValueError("the edges need the same CV count")
    if dot(sub(ea[-1], ea[0]), sub(eb[-1], eb[0])) < 0:
        eb, ib = eb[::-1], ib[::-1]
    rows = [[] for _ in range(5)]
    for p0, q0, p1, q1 in zip(ea, ia, eb, ib):
        t0, t1 = _unit(sub(p0, q0)), _unit(sub(q1, p1))
        s = depth * norm(sub(p1, p0)) / 3.0
        c1, c3 = add(p0, mul(t0, s)), sub(p1, mul(t1, s))
        f = 0.5 + 0.5 * max(-1.0, min(1.0, bias))
        for k, p in enumerate((p0, c1, add(c1, mul(sub(c3, c1), f)), c3, p1)):
            rows[k].append(p)
    return Surf(rows, [0.0, 0.0, 0.0, 1.0, 2.0, 2.0, 2.0], knots, 3, deg)


# --- curves on surfaces ----------------------------------------------------------------------------------------

def project_points(s, pts, direction=None):
    """UVs of ``pts`` projected on ``s`` along ``direction`` (None: the closest points, Maya's surface normal)."""
    return [ray_uv(s, p, direction) if direction is not None else closest_uv(s, p) for p in pts]


def project_curve(s, c, direction=None):
    """Maya Project Curve on Surface for curve ``c`` (Crv): its Bezier spans, each CV projected on ``s``; returns
    (world CVs = the surface points of the UV CVs, Maya knots, closed)."""
    pieces, breaks = bezier_pieces(c.cvs, c.knots, c.degree)
    cvs, knots = bezier_curve(pieces, breaks, c.degree)
    uvs = project_points(s, cvs, direction)
    pts = [s.point(u, v) for u, v in uvs]
    closed = norm(sub(pts[0], pts[-1])) < 1e-6 * max(1.0, max(norm(p) for p in pts))
    return pts, knots, closed


def _on(s, p, tol):
    u, v = closest_uv(s, p)
    return norm(sub(s.point(u, v), p)) <= tol


def isoparm_intersections(sa, sb, tol=1e-6):
    """Isoparms (at knots) of either surface lying wholly on the other: [Crv], sb's first."""
    from .surfaces_math_edit import isoparm
    out = []
    for s, other in ((sb, sa), (sa, sb)):
        for direction, knots, degree, periodic in (("U", s.knots_u, s.degree_u, s.periodic_u),
                                                   ("V", s.knots_v, s.degree_v, s.periodic_v)):
            a, b = domain(knots, degree)
            ts = sorted({round(k, 12) for k in knots if a - EPS <= k <= b + EPS})
            if periodic:
                ts = [t for t in ts if t < b - EPS]
            for t in ts:
                c = isoparm(s, direction, t)
                lo, hi = domain(c.knots, c.degree)
                pts = [tuple(cm.evaluate(c.cvs, c.knots, c.degree, lo + (hi - lo) * i / 12.0)) for i in range(13)]
                if max(norm(sub(p, pts[0])) for p in pts) < 1e-9:
                    continue
                scale = max(1.0, max(norm(p) for p in pts))
                if all(_on(other, p, tol * scale) for p in pts):
                    out.append(c)
        if out:
            return out
    return out


def plane_intersections(sa, sb, samples=48):
    """Curves where surface ``sb`` crosses the plane of planar ``sa`` (or the other way round): marching squares on
    a parameter grid, chained, fitted through the crossing points (EP curves). [Crv]."""
    pl = is_planar(sa)
    s = sb
    if pl is None:
        pl = is_planar(sb)
        s = sa
    if pl is None:
        raise ValueError("neither surface is planar and the intersection isn't an isoparm")
    p0, n = pl
    (a, b), (c, d) = s.domain_u(), s.domain_v()
    us = [a + (b - a) * i / samples for i in range(samples + 1)]
    vs = [c + (d - c) * j / samples for j in range(samples + 1)]
    f = [[dot(sub(s.point(u, v), p0), n) for v in vs] for u in us]

    def cross_pt(i0, j0, i1, j1):
        f0, f1 = f[i0][j0], f[i1][j1]
        t = f0 / (f0 - f1)
        return (round(i0 + (i1 - i0) * t, 9), round(j0 + (j1 - j0) * t, 9))
    segs = []
    for i in range(samples):
        for j in range(samples):
            corners = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            hits = []
            for k in range(4):
                (i0, j0), (i1, j1) = corners[k], corners[(k + 1) % 4]
                if (f[i0][j0] < 0) != (f[i1][j1] < 0):
                    hits.append(cross_pt(i0, j0, i1, j1))
            if len(hits) == 2:
                segs.append(tuple(hits))
            elif len(hits) == 4:
                segs += [(hits[0], hits[1]), (hits[2], hits[3])]
    chains = []
    while segs:
        a_, b_ = segs.pop()
        chain = [a_, b_]
        grown = True
        while grown:
            grown = False
            for k, (x, y) in enumerate(segs):
                if x == chain[-1] or y == chain[-1]:
                    chain.append(y if x == chain[-1] else x)
                elif x == chain[0] or y == chain[0]:
                    chain.insert(0, y if x == chain[0] else x)
                else:
                    continue
                segs.pop(k)
                grown = True
                break
        chains.append(chain)
    out = []
    for chain in chains:
        pts = []
        for gi, gj in chain:
            u = a + (b - a) * gi / samples
            v = c + (d - c) * gj / samples
            q = s.point(u, v)
            pts.append(sub(q, mul(n, dot(sub(q, p0), n))))
        clean = [pts[0]]
        for q in pts[1:]:
            if norm(sub(q, clean[-1])) > 1e-9:
                clean.append(q)
        if len(clean) < 2:
            continue
        cvs, knots, deg = cm.ep_curve(clean, 3)
        out.append(Crv(cvs, knots, deg, False))
    return out


def orient_intersection(c, sa, sb):
    """``c`` running along n_b x n_a (Maya's direction of an intersection curve of surfaces a and b)."""
    a, b = domain(c.knots, c.degree)
    m = (a + b) / 2.0
    p = cm.evaluate(c.cvs, c.knots, c.degree, m)
    t = cm.evaluate(c.cvs, c.knots, c.degree, m, None, deriv=1)
    na = normal(sa, *closest_uv(sa, p))
    nb = normal(sb, *closest_uv(sb, p))
    if dot(t, cross(nb, na)) < 0:
        k0, k1 = c.knots[0], c.knots[-1]
        return Crv(list(reversed(c.cvs)), [k0 + k1 - k for k in reversed(c.knots)], c.degree, c.periodic)
    return c


def curve_on(s, c):
    """Curve ``c`` (Crv, near ``s``) as a curve on ``s``: its Bezier spans with each CV moved to the surface point
    of its UV (the closest point). (cvs, knots, closed)."""
    return project_curve(s, c, None)


def offset_on_surface(s, c, distance):
    """Offset Curve On Surface: the points ``distance`` along n x tangent (in the surface) from the curve at the
    Greville parameters of its CVs, put on the surface (closest point) and interpolated with the curve's knots."""
    deg = c.degree

    def at(t):
        p = cm.evaluate(c.cvs, c.knots, deg, t)
        tan = cm.evaluate(c.cvs, c.knots, deg, t, None, deriv=1)
        u, v = closest_uv(s, p)
        q = add(p, mul(_unit(cross(normal(s, u, v), tan)), distance))
        return s.point(*closest_uv(s, q))
    return interpolate_at_greville(c.knots, deg, len(c.cvs), at)


def project_tangent(cvs, s, direction=1, scale=1.0, rotate=0.0, reverse=False):
    """Maya Project Tangent: the curve end nearest ``s`` gets the tangent of the surface there (``direction`` 1 =
    the U isoparm's tangent dS/dv, 2 = the V isoparm's dS/du, 3 = the normal), its length kept (times ``scale``),
    turned by ``rotate`` degrees about the normal; the sign keeps the curve's own end direction. Returns new CVs."""
    cvs = list(cvs)
    best = None
    for end in (0, -1):
        u, v = closest_uv(s, cvs[end])
        d = norm(sub(s.point(u, v), cvs[end]))
        if best is None or d < best[0] - 1e-12:
            best = (d, end, u, v)
    _d, end, u, v = best
    _p, su, sv = derivs(s, u, v)
    nrm = normal(s, u, v)
    t = {1: sv, 2: su}.get(direction, nrm)
    t = _unit(t)
    if abs(rotate) > EPS and direction in (1, 2):
        from .surfaces_math_base import axis_rot, _mv
        t = _mv(axis_rot(nrm, math.radians(rotate)), t)
    if end == 0:
        own = sub(cvs[1], cvs[0])
        sign = -1.0 if dot(own, t) < -1e-9 * max(1.0, norm(own)) else 1.0
        if reverse:
            sign = -sign
        cvs[1] = add(cvs[0], mul(t, sign * norm(own) * scale))
    else:
        own = sub(cvs[-1], cvs[-2])
        sign = -1.0 if dot(own, t) < -1e-9 * max(1.0, norm(own)) else 1.0
        if reverse:
            sign = -sign
        cvs[-2] = sub(cvs[-1], mul(t, sign * norm(own) * scale))
    return cvs
