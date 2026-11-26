"""Compare the opt-in "xgen" dump (xgen_dump.py): interactive groom descriptions, tag groom.

Per description shape (matched by name, else by transform): spline count, CV count per spline, spline lengths
(sorted), every spline's CVs (splines paired by nearest root; roots and CVs within the position tolerance), history
(names and types), the xgm nodes' attribute values and the shape's width attributes.
"""

import math

XGEN_TOL = 1e-3          # spline CVs come back from an Alembic cache in float32


def _d(p, q):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))


def _length(sp):
    return sum(_d(p, q) for p, q in zip(sp, sp[1:]))


def _num_close(a, b, tol):
    if isinstance(a, bool) or isinstance(b, bool):
        return bool(a) == bool(b)
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= tol * max(1.0, abs(a))
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_num_close(x, y, tol) for x, y in zip(a, b))
    return a == b


def compare(r, m, b, tol, f4):
    mx, bx = m.get("xgen"), b.get("xgen") or {}
    if mx is None:
        return
    if "error" in bx:
        r.diff("xgen dump error in ours: %s" % bx["error"])
        return
    ptol = max(tol.get("pos", 1e-4), tol.get("xgen", XGEN_TOL))
    by_tf = {v.get("transform"): k for k, v in bx.items()}
    used = set()
    for shape, a in mx.items():
        o = shape if shape in bx else by_tf.get(a.get("transform"))
        if o is None:
            r.diff("groom description %s (%s) missing in ours" % (shape, a.get("transform")))
            continue
        used.add(o)
        c = bx[o]
        if o != shape:
            r.diff("groom description shape: Maya %s, ours %s" % (shape, o))
        if a.get("count") != c.get("count"):
            r.diff("%s spline count: Maya %s, ours %s" % (shape, a.get("count"), c.get("count")))
        if a.get("splines_error"):
            r.note("%s: Maya's spline export failed (%s)" % (shape, a["splines_error"]))
        sa, sc = a.get("splines") or [], c.get("splines") or []
        if "splines" in a:
            ca, cc = sorted(len(s) for s in sa), sorted(len(s) for s in sc)
            if ca != cc:
                r.diff("%s CVs per spline: Maya %s, ours %s" % (shape, _summary(ca), _summary(cc)))
            la, lc = sorted(_length(s) for s in sa), sorted(_length(s) for s in sc)
            if len(la) == len(lc):
                bad = [(x, y) for x, y in zip(la, lc) if abs(x - y) > ptol]
                if bad:
                    r.diff("%s: %d of %d spline lengths differ (Maya %s, ours %s)" % (
                        shape, len(bad), len(la), f4(bad[0][0]), f4(bad[0][1])))
            _cmp_points(r, shape, sa, sc, ptol, f4)
        ha, hc = a.get("history") or [], c.get("history") or []
        if [h[0] for h in ha] != [h[0] for h in hc]:
            r.diff("%s history: Maya %s, ours %s" % (shape, ", ".join(h[0] for h in ha) or "(none)",
                                                    ", ".join(h[0] for h in hc) or "(none)"))
        elif [h[1] for h in ha] != [h[1] for h in hc]:
            r.diff("%s history node types: Maya %s, ours %s" % (shape, ", ".join(h[1] for h in ha),
                                                               ", ".join(h[1] for h in hc)))
        na, nc = a.get("nodes") or {}, c.get("nodes") or {}
        lines = []
        for node, vals in na.items():
            ours = nc.get(node)
            if ours is None:
                lines.append("node %s missing in ours" % node)
                continue
            for attr, v in vals.items():
                if attr not in ours:
                    lines.append("%s.%s missing in ours" % (node, attr))
                elif not _num_close(v, ours[attr], 1e-5):
                    lines.append("%s.%s: Maya %s, ours %s" % (node, attr, f4(v), f4(ours[attr])))
        if lines:
            r.diff("%s node values: %d difference(s)" % (shape, len(lines)))
            r.capped(lines, "  ")
        for attr, v in (a.get("shape_attrs") or {}).items():
            w = (c.get("shape_attrs") or {}).get(attr)
            if not _num_close(v, w, 1e-5):
                r.diff("%s.%s: Maya %s, ours %s" % (shape, attr, f4(v), f4(w)))
        if (a.get("bound") or []) != (c.get("bound") or []):
            r.diff("%s bound meshes: Maya %s, ours %s" % (shape, a.get("bound"), c.get("bound")))
    extra = [k for k in bx if k not in used]
    if extra:
        r.diff("groom descriptions only in ours: %s" % ", ".join(extra))


def _summary(counts):
    out = {}
    for n in counts:
        out[n] = out.get(n, 0) + 1
    return ", ".join("%d x %d CVs" % (k, n) for n, k in sorted(out.items()))


def _cmp_points(r, shape, sa, sc, tol, f4):
    """Pair splines by nearest root; report roots that differ (placement) and CVs that differ."""
    if not sa or not sc:
        return
    left = list(range(len(sc)))
    roots_bad, cv_bad = [], []
    for i, s in enumerate(sa):
        if not left:
            break
        j = min(left, key=lambda k: _d(s[0], sc[k][0]))
        left.remove(j)
        t = sc[j]
        dr = _d(s[0], t[0])
        if dr > tol:
            roots_bad.append((i, dr))
            continue
        if len(s) == len(t):
            worst = max((_d(p, q) for p, q in zip(s, t)), default=0.0)
            if worst > tol:
                cv_bad.append((i, worst, s, t))
    if roots_bad:
        roots_bad.sort(key=lambda x: -x[1])
        r.diff("%s: %d of %d spline roots placed differently (max %.4g cm)" % (shape, len(roots_bad), len(sa),
                                                                               roots_bad[0][1]))
    if cv_bad:
        cv_bad.sort(key=lambda x: -x[1])
        r.diff("%s: %d of %d splines (same root) have other CVs (max %.4g cm)" % (shape, len(cv_bad), len(sa),
                                                                                 cv_bad[0][1]))
        r.capped(["root %s: Maya %s, ours %s" % (f4(s[0]), f4(s), f4(t)) for _i, _w, s, t in cv_bad], "  ")
