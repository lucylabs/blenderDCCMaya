# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's uniform Rebuild Curve fit (bpy-free), found by probing rebuildCurve with chosen inputs
(parity/probes/p01-p04_rebuild_*.py; matches Maya to 1e-7 on lines, polylines, cubics, rational, 3D, degrees 1-7):

1. Each input span is cut into k equal parameter steps, k = max(6, floor(5 x the span's arc length)) (an absolute
   density: a curve scaled x2 gives a different fit); the samples are the curve points at those parameters.
2. Each sample gets the chord-length parameter of the sample polyline (0..1); the input's own parametrisation does
   not matter beyond the per-span counts.
3. Least-squares fit of a clamped uniform curve (``spans`` spans, ``degree``): end CVs = the curve ends, CV 1 and CV
   n-2 slide on the input's end tangent lines (their distances are unknowns), the other CVs are free.
4. Fewer than 4 CVs: the span count doubles until there are 4 (degree 1 x 2 spans -> 4, degree 2 x 1 span -> 2);
   degree 1 x 1 span is the chord with knots 0 .. chord length.
Tolerance, keepEndPoints and keepTangents do not change the result.

``smooth_curve`` is Maya's smoothCurve (parity/probes/p05-p07_smooth*.py, exact on degrees 2, 3, 5, non-uniform knots):
interior knot q is paired with CV q + floor(degree / 2) + 1 (cubic: CV 2 .. n-3; the first / last two CVs never move).
One pass moves every selected paired CV, all at once, a third of the way to the position that removes the jump of the
degree-th derivative at its knot (Farin-style knot fairing): P_i -= J . P / (3 J_i), J = that jump per CV.
Smoothness s <= 1 is a fraction s of one pass; s > 1 gives ceil(s) - 1 passes. Degree 1 is refused by Maya.

``rebuild_lines`` is Maya's rebuildSurface -rt 0 along one open direction (parity/probes/p09-p13_rsurf*.py, exact):
every CV line (knots mapped onto 0..1) is fitted by least squares on CONTROL POINTS in a common spline space that holds
both the old and the new curve: the union of the knots, each at the multiplicity it has once its curve is
degree-elevated to the higher degree (multiplicity + higher degree - own degree; same degree: plain refinement;
degree 1 -> 3: piecewise Bezier; 3 -> 5 and 3 -> 7 checked in parity 3306); no end is kept. Both directions (-dir 2): V first,
then U, where the two U lines on the V boundaries keep their end CVs at the original surface corners.
"""

import math

from .curves_math_eval import add, sub, mul, dot, norm, unit, full, span, ders_basis, solve

_GL = None


def _gauss():
    global _GL
    if _GL is None:
        # 8-point Gauss-Legendre nodes / weights on [-1, 1]
        x = (0.1834346424956498, 0.5255324099163290, 0.7966664774136267, 0.9602898564975363)
        w = (0.3626837833783620, 0.3137066458778873, 0.2223810344533745, 0.1012285362903763)
        _GL = [(s * xi, wi) for xi, wi in zip(x, w) for s in (-1.0, 1.0)]
    return _GL


def _point_d1(U, p, n, cvs, weights, u):
    """Point and first derivative (rational aware)."""
    i = span(U, p, u, n)
    d = ders_basis(i, u, p, U, 1)
    if weights is None:
        pt, dv = (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)
        for j in range(p + 1):
            c = cvs[i - p + j]
            pt, dv = add(pt, mul(c, d[0][j])), add(dv, mul(c, d[1][j]))
        return pt, dv
    a, da, w, dw = (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), 0.0, 0.0
    for j in range(p + 1):
        k = i - p + j
        wk = weights[k]
        a = add(a, mul(cvs[k], d[0][j] * wk))
        da = add(da, mul(cvs[k], d[1][j] * wk))
        w += d[0][j] * wk
        dw += d[1][j] * wk
    pt = mul(a, 1.0 / w)
    return pt, mul(sub(da, mul(pt, dw)), 1.0 / w)


def span_length(U, p, n, cvs, weights, a, b, pieces=8):
    total = 0.0
    for q in range(pieces):
        lo = a + (b - a) * q / pieces
        hi = a + (b - a) * (q + 1) / pieces
        h = 0.5 * (hi - lo)
        for x, w in _gauss():
            total += w * h * norm(_point_d1(U, p, n, cvs, weights, lo + h + h * x)[1])
    return total


def maya_samples(cvs, knots, degree, weights=None):
    """Rebuild's sample points (per span max(6, floor(5 x arc length)) equal parameter steps) with their chord
    parameters 0..1, plus the unit end tangents."""
    U = full(knots)
    p, n = degree, len(cvs)
    br = sorted(set(knots[p - 1:len(knots) - p + 1]))
    pts = []
    for a, b in zip(br, br[1:]):
        k = max(6, int(5.0 * span_length(U, p, n, cvs, weights, a, b)))
        pts += [_point_d1(U, p, n, cvs, weights, a + (b - a) * i / k)[0] for i in range(k)]
    pts.append(_point_d1(U, p, n, cvs, weights, br[-1])[0])
    acc = [0.0]
    for q0, q1 in zip(pts, pts[1:]):
        acc.append(acc[-1] + norm(sub(q1, q0)))
    tot = acc[-1] or 1.0
    t0 = _point_d1(U, p, n, cvs, weights, br[0])[1]
    t1 = _point_d1(U, p, n, cvs, weights, br[-1])[1]
    if norm(t0) < 1e-12:
        t0 = next((sub(c, cvs[0]) for c in cvs[1:] if norm(sub(c, cvs[0])) > 1e-12), (1.0, 0.0, 0.0))
    if norm(t1) < 1e-12:
        t1 = next((sub(cvs[-1], c) for c in reversed(cvs[:-1]) if norm(sub(cvs[-1], c)) > 1e-12), (1.0, 0.0, 0.0))
    return pts, [s / tot for s in acc], unit(t0), unit(t1)


def _basis_row(U, p, n, u):
    i = span(U, p, u, n)
    d = ders_basis(i, u, p, U, 0)[0]
    return {i - p + j: d[j] for j in range(p + 1) if d[j]}


def fit_tangent_ends(pts, params, T0, T1, spans, degree):
    """Least squares of a clamped uniform curve (knots 0..1) to ``pts`` at ``params``: ends fixed, CV 1 / CV n-2 on
    the end tangent lines, the rest free. Returns (cvs, Maya knots)."""
    p = degree
    n = spans + p
    knots = [0.0] * (p - 1) + [i / spans for i in range(spans + 1)] + [1.0] * (p - 1)
    U = full(knots)
    P0, Pn = tuple(pts[0]), tuple(pts[-1])
    free = list(range(2, n - 2))
    fi = {j: q for q, j in enumerate(free)}
    nf = len(free)
    N = [[0.0] * nf for _ in range(nf)]
    R = [(0.0, 0.0, 0.0)] * nf
    G = [0.0] * nf
    H = [0.0] * nf
    rows = []
    for q, u in zip(pts, params):
        row = _basis_row(U, p, n, min(max(u, 0.0), 1.0))
        b1, bm = row.get(1, 0.0), row.get(n - 2, 0.0)
        base = sub(sub(q, mul(P0, row.get(0, 0.0) + b1)), mul(Pn, row.get(n - 1, 0.0) + bm))
        rows.append((row, b1, bm, base))
        for j, bj in row.items():
            if j in fi:
                x = fi[j]
                R[x] = add(R[x], mul(base, bj))
                G[x] += bj * b1
                H[x] += bj * bm
                for k, bk in row.items():
                    if k in fi:
                        N[x][fi[k]] += bj * bk
    if nf:
        sol = solve(N, [(r[0], r[1], r[2]) for r in R])
        gh = solve(N, [(g, h, 0.0) for g, h in zip(G, H)])
        XR = [tuple(s) for s in sol]
        g = [s[0] for s in gh]
        h = [s[1] for s in gh]
    else:
        XR, g, h = [], [], []
    # e_r = E0 + a alpha T0 + b beta T1; normal equations for a, b
    m00 = m01 = m10 = m11 = r0 = r1 = 0.0
    for row, b1, bm, base in rows:
        e0, al, be = base, -b1, bm
        for j, bj in row.items():
            if j in fi:
                x = fi[j]
                e0 = sub(e0, mul(XR[x], bj))
                al += bj * g[x]
                be -= bj * h[x]
        c0, c1 = b1, bm
        t0e, t1e = dot(T0, e0), dot(T1, e0)
        t01 = dot(T0, T1)
        m00 += c0 * al
        m01 += c0 * be * t01
        r0 -= c0 * t0e
        m10 += c1 * al * t01
        m11 += c1 * be
        r1 -= c1 * t1e
    det = m00 * m11 - m01 * m10
    if abs(det) > 1e-18:
        a = (r0 * m11 - m01 * r1) / det
        b = (m00 * r1 - m10 * r0) / det
    else:
        a = b = 0.0
    out = [None] * n
    out[0], out[-1] = P0, Pn
    out[1] = add(P0, mul(T0, a))
    out[n - 2] = sub(Pn, mul(T1, b))
    for j in free:
        x = fi[j]
        out[j] = add(sub(XR[x], mul(T0, a * g[x])), mul(T1, b * h[x]))
    return out, knots


def rebuild_uniform(cvs, knots, degree, spans=4, new_degree=3, weights=None):
    """Maya rebuildCurve -rt 0 of an open curve: (cvs, knots 0..1, degree, chord_range). ``chord_range`` is set
    (knots 0..chord) only for the degree 1 x 1 span case, where Maya ignores keepRange."""
    d = max(1, new_degree)
    s = max(1, spans)
    if d == 1 and s == 1:
        a, b = tuple(cvs[0]), tuple(cvs[-1])
        if weights is not None:
            U = full(knots)
            a = _point_d1(U, degree, len(cvs), cvs, weights, knots[degree - 1])[0]
            b = _point_d1(U, degree, len(cvs), cvs, weights, knots[len(knots) - degree])[0]
        return [a, b], [0.0, norm(sub(b, a))], 1, True
    while s + d < 4:
        s *= 2
    pts, params, T0, T1 = maya_samples(cvs, knots, degree, weights)
    out, kn = fit_tangent_ends(pts, params, T0, T1, s, d)
    return out, kn, d, False


def _jump_row(U, p, n, lo, u, hi):
    """Per-CV jump of the p-th derivative at knot u (between the spans around lo..u and u..hi)."""
    row = [0.0] * n
    for mid, sign in (((lo + u) * 0.5, -1.0), ((u + hi) * 0.5, 1.0)):
        i = span(U, p, mid, n)
        d = ders_basis(i, mid, p, U, p)[p]
        for j in range(p + 1):
            row[i - p + j] += sign * d[j]
    return row


def smooth_curve(cvs, knots, degree, smoothness=10.0, selected=None):
    """Maya smoothCurve on an open curve (see the module notes); ``selected`` = CV indices (None = all)."""
    pts = [tuple(c) for c in cvs]
    p, n = degree, len(pts)
    if p < 2 or n <= p + 1:
        return pts
    U = full(knots)
    br = sorted(set(knots[p - 1:len(knots) - p + 1]))
    start = p // 2 + 1
    rows = {}
    for q in range(1, len(br) - 1):
        i = start + q - 1
        if i < n and (selected is None or i in selected):
            r = _jump_row(U, p, n, br[q - 1], br[q], br[q + 1])
            if abs(r[i]) > 1e-12:
                rows[i] = r
    if smoothness <= 0.0 or not rows:
        return pts
    passes, frac = (1, smoothness) if smoothness <= 1.0 else (int(math.ceil(smoothness - 1e-12)) - 1, 1.0)
    for _ in range(passes):
        moves = {}
        for i, r in rows.items():
            j = (0.0, 0.0, 0.0)
            for k, rk in enumerate(r):
                if rk:
                    j = add(j, mul(pts[k], rk))
            moves[i] = mul(j, -frac / (3.0 * r[i]))
        for i, m in moves.items():
            pts[i] = add(pts[i], m)
    return pts


def _rows_at(knots, p, pts):
    U = full(knots)
    n = len(knots) - p + 1
    out = []
    for u in pts:
        r = _basis_row(U, p, n, u)
        out.append(tuple(r.get(j, 0.0) for j in range(n)))
    return out


def _in_space(cknots, P, knots, p):
    """Matrix (common CVs x CVs) re-expressing the (knots, p) space in the containing (cknots, P) space."""
    U = full(cknots)
    nc = len(cknots) - P + 1
    g = [sum(U[k + 1:k + P + 1]) / P for k in range(nc)]
    return solve([list(r) for r in _rows_at(cknots, P, g)], _rows_at(knots, p, g))


def _distinct_inner(knots, p, tol=1e-6):
    """{interior knot: multiplicity}, knots closer than ``tol`` merged."""
    a, b = knots[p - 1], knots[len(knots) - p]
    mult = {}
    for k in knots[p - 1:len(knots) - p + 1]:
        if a + tol < k < b - tol:
            kk = next((x for x in mult if abs(x - k) < tol), k)
            mult[kk] = mult.get(kk, 0) + 1
    return mult


def _merge(a, b, tol=1e-6):
    """Union of two {knot: multiplicity} maps (closer than ``tol`` = one knot): {knot: (mult in a, mult in b)}."""
    out = {k: [v, 0] for k, v in a.items()}
    for k, v in b.items():
        kk = next((x for x in out if abs(x - k) < tol), None)
        if kk is None:
            out[k] = [0, v]
        else:
            out[kk][1] = v
    return out


def line_fit_operator(knots, p, spans, d):
    """(To, M, Ti, new knots): the common space maps and the normal matrix M = To^T To of Maya's surface rebuild of
    one CV line with Maya ``knots`` on 0..1 (see the module notes)."""
    new = [0.0] * (d - 1) + [i / spans for i in range(spans + 1)] + [1.0] * (d - 1)
    P = max(p, d)
    m_in, m_out = _distinct_inner(knots, p), _distinct_inner(new, d)
    both = _merge(m_in, m_out)
    ks = sorted(both)
    # each knot at the multiplicity it has once its curve is degree-elevated to P (m + P - degree): the smallest
    # space holding both curves (probe: 3 -> 7 and 3 -> 5 exact; 1 -> 3 gives P, the same as before)
    mult = {k: max(a + P - p if a else 0, b + P - d if b else 0) for k, (a, b) in both.items()}
    cknots = [0.0] * P + [k for k in ks for _ in range(mult[k])] + [1.0] * P
    Ti = _in_space(cknots, P, knots, p)
    To = _in_space(cknots, P, new, d)
    n = len(To[0])
    M = [[sum(r[a] * r[b] for r in To) for b in range(n)] for a in range(n)]
    return To, M, Ti, new


def rebuild_lines(lines, knots, p, spans, d, ends=None):
    """Maya's surface rebuild of CV ``lines`` (each with Maya ``knots`` on 0..1, degree p) to ``spans`` x ``d``;
    ``ends`` = {line index: (first CV, last CV)} keeps those lines' end CVs. Returns (lines, new knots)."""
    To, M, Ti, new = line_fit_operator(knots, p, spans, d)
    n = len(M)
    nc = len(To)
    Mi = None
    out = []
    for li, line in enumerate(lines):
        y = [(0.0, 0.0, 0.0)] * nc
        for r in range(nc):
            acc = (0.0, 0.0, 0.0)
            for j, t in enumerate(Ti[r]):
                if t:
                    acc = add(acc, mul(line[j], t))
            y[r] = acc
        if ends and li in ends:
            c0, cn = ends[li]
            ys = [sub(sub(y[r], mul(c0, To[r][0])), mul(cn, To[r][n - 1])) for r in range(nc)]
            if Mi is None:
                Mi = [row[1:n - 1] for row in M[1:n - 1]]
            rhs = [tuple(sum(To[r][a] * ys[r][c] for r in range(nc)) for c in range(3)) for a in range(1, n - 1)]
            mid = solve(Mi, rhs) if Mi else []
            out.append([tuple(c0)] + [tuple(v) for v in mid] + [tuple(cn)])
            continue
        rhs = [tuple(sum(To[r][a] * y[r][c] for r in range(nc)) for c in range(3)) for a in range(n)]
        out.append([tuple(v) for v in solve(M, rhs)])
    return out, new


__all__ = ["maya_samples", "fit_tangent_ends", "rebuild_uniform", "span_length", "smooth_curve", "rebuild_lines",
           "line_fit_operator"]
