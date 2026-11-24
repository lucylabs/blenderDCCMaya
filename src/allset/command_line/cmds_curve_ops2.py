# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: more NURBS curve / surface commands (Curves / Surfaces / Modify > Convert menus).

Curves: ``duplicateCurve`` (Duplicate Surface Curves of ``srf.u[t]`` / ``srf.v[t]``), ``hardenPointCurve`` (CV
Hardness), ``curveIntersect`` (Intersect: the parameter string), ``nurbsCurveToBezier`` (Modify > Convert > NURBS
Curve to Bezier: knots raised to full multiplicity, the shape becomes a bezierCurve), ``polyToCurve`` (Modify >
Convert > Polygon Edges to Curve: a curve through the edge chain's vertices).
Surfaces: ``duplicateSurface`` (Duplicate NURBS Patches of ``srf.sf[i][j]``), ``attachSurface``, ``detachSurface``,
``closeSurface`` (Open/Close), ``bevelPlus`` (Bevel Plus on a closed planar curve: a polygon solid
``bevelPolygonN``; Maya's counts and extent, its tessellation order is not matched).

The maths are the kit's Curves / Surfaces menu rules (operators/curves_math, surfaces_math); geometry is worked in
Blender world space like cmds_curve_ops.py, whose helpers these use.
Loaded by cmds_shim.py (``__all__`` are new commands, ``_extend_shim`` wraps shim functions where needed)."""

import re

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from . import cmds_curve_ops as _co
from .cmds_shim import _Flags, _flatten

_ORIG = {}
_PATCH = re.compile(r"^(?P<ob>[^.\[]+)\.sf\[(?P<a>[^\]]*)\]\[(?P<b>[^\]]*)\]$")
_EDGES = re.compile(r"^(?P<ob>[^.\[]+)\.e\[(?P<a>\*|\d+)(?::(?P<b>\d+))?\]$")


def _ops():
    return _co._ops()


def _common(f):
    return _co._common(f)


def _prepare():
    """Object mode, matrices current, nothing selected: the kit writes surface rows by extruding in edit mode
    (surfaces_maya._write_grid), which would also extrude the points of other selected surfaces."""
    _co._object_mode()
    _shim._view_layer()
    _shim._select_only([])


def _fmt(x):
    return "%g" % (0.0 if abs(x) < 1e-12 else x)


# --- duplicateCurve ----------------------------------------------------------------------------------------------

def duplicateCurve(*args, **kwargs):
    """``duplicateCurve srf.u[0.5] -ch 1 -rn 0 -local 0``: Curves > Duplicate Surface Curves: the isoparm as a new
    duplicatedCurveN (world space); a bare surface gives every visible isoparm (U first). Returns [curves..., node]
    (curveFromSurfaceIsoN)."""
    _prepare()
    sm = _ops()[3]
    f = _Flags("duplicateCurve", kwargs)
    ch, name = _common(f)
    for flags in (("local", "l"), ("maxValue", "max"), ("minValue", "min"), ("mergeItems", "mi"),
                  ("relative", "r")):
        f.get(*flags)
    f.done()
    made, lines = [], []
    for ob, kind, a, _b in _co._items(args) if list(_flatten(args)) else \
            [(o, None, None, None) for o in _shim._selection()]:
        s = _co._surf(ob)
        if kind in ("u", "v"):
            lines.append((s, kind.upper(), float(a)))
        else:
            lines += [(s, d, t) for d, t in sm.visible_isoparms(s)]
    if not lines:
        raise RuntimeError("duplicateCurve: give a surface isoparm (srf.u[0.5])")
    for s, direction, t in lines:
        cr = sm.isoparm(s, direction, t)
        made.append(_co._new_curve("duplicatedCurve", _co._mc(cr.cvs, cr.knots, cr.degree, None, cr.periodic)))
    if name and len(made) == 1:
        _shim.set_name(made[0], str(name))
    _co._select(made)
    return [o.name for o in made] + ([_co._node("curveFromSurfaceIso")] if ch else [])


# --- hardenPointCurve --------------------------------------------------------------------------------------------

def hardenPointCurve(*args, **kwargs):
    """``hardenPointCurve crv.cv[2] -m -1 -rpo 1``: Curves > CV Hardness: the knots of each named CV raised to full
    multiplicity (``-m -1``; ``-m 1`` smooths them back is not modelled: kept); CVs unchanged, end CVs left alone."""
    from ..operators.curves_math_cv_tools import harden
    f = _Flags("hardenPointCurve", kwargs)
    ch, _name = _common(f)
    rpo = _co._rpo(f, True)
    mult = int(f.get("multiplicity", "m", -1))
    f.done()
    picks = {}
    for ob, kind, a, _b in _co._items(args):
        if kind != "cv":
            raise RuntimeError("hardenPointCurve: give curve CVs (crv.cv[2])")
        lo, _c, hi = a.partition(":")
        picks.setdefault(ob, []).extend(range(int(lo), int(hi or lo) + 1))
    out = []
    for ob, cvs in picks.items():
        c = _co._curve(ob)
        knots = list(c.knots)
        if mult < 0 and not c.periodic:
            for cv in cvs:
                knots = harden(knots, c.degree, cv)
        target = ob if rpo else _co._copy_object(ob, f"{ob.name}hardenedCurve")
        _co._set_curve(target, _co._mc(c.cvs, knots, c.degree, c.weights, c.periodic))
        out.append(target)
    _co._select([])
    return [o.name for o in out] + ([_co._node("hardenPoint")] if ch and not rpo else [])


# --- curveIntersect ----------------------------------------------------------------------------------------------

def curveIntersect(*args, **kwargs):
    """``curveIntersect a b -ud 0 -tol 0.0001``: Curves > Intersect as a query: Maya's string of the crossing
    parameters, every one on the first curve, then every one on the second ("0.25 0.5 ")."""
    cm = _ops()[2]
    f = _Flags("curveIntersect", kwargs)
    _common(f)
    use_dir = bool(f.get("useDirection", "ud", False))
    direction = f.get("direction", "d")
    tol = float(f.get("tolerance", "tol", 0.0001))
    f.done()
    obs = _co._objects(args, 'CURVE')
    if len(obs) != 2:
        raise RuntimeError("curveIntersect: give two curves")
    ca, cb = _co._curve(obs[0]), _co._curve(obs[1])
    if use_dir and direction is not None:
        # projected along the direction: flatten both curves onto the plane through the origin normal to it
        dvec = Vector(_co._from_maya_dir(direction)).normalized()

        def flat(c):
            return _co._mc([tuple(Vector(p) - dvec * Vector(p).dot(dvec)) for p in c.cvs], c.knots, c.degree,
                           c.weights, c.periodic)
        ca, cb = flat(ca), flat(cb)
    hits = sorted(cm.intersections(ca.math(), cb.math(), tol=max(tol, 1e-6) * _co._k()))
    return "".join(_fmt(u) + " " for u, _v in hits) + "".join(_fmt(v) + " " for _u, v in hits)


# --- nurbsCurveToBezier ------------------------------------------------------------------------------------------

def nurbsCurveToBezier(*args, **kwargs):
    """``nurbsCurveToBezier`` (selected or named curves): Modify > Convert > NURBS Curve to Bezier. A cubic's interior
    knots go to multiplicity 3 (same shape, 3 spans + 1 CVs per segment) and the shape becomes a bezierCurve (Maya
    keeps the shape's name); other degrees are rebuilt cubic through their own CVs first is not modelled (refused)."""
    cm = _ops()[2]
    f = _Flags("nurbsCurveToBezier", kwargs)
    f.done()
    obs = _co._objects(args, 'CURVE')
    for ob in obs:
        c = _co._curve(ob)
        if c.periodic:
            from ..operators import surfaces_math_base as smb
            o = smb.open_periodic_curve(smb.Crv(c.cvs, c.knots, c.degree, True))
            c = _co._mc(o.cvs, o.knots, c.degree)
        if c.degree != 3:
            raise RuntimeError(f"nurbsCurveToBezier: {ob.name} is not cubic")
        segs = cm.to_bezier(list(c.cvs), [c.knots[0]] + list(c.knots) + [c.knots[-1]], 3)
        cvs = [segs[0][0]] + [p for s in segs for p in s[1:]]
        lo = c.knots[0]
        knots = [lo] * 3 + [float(k) for k in range(1, len(segs)) for _ in range(3)] + [float(len(segs))] * 3
        _co._set_curve(ob, _co._mc(cvs, knots, 3))
        ob.data[_co.BEZIER_PROP] = True
    return None


def shape_type(ob):
    """The shim's shape_type, with ``nurbsCurveToBezier`` / ``curve -bezier`` shapes as bezierCurve."""
    if getattr(ob, "type", None) == 'CURVE' and ob.data is not None and ob.data.get(_co.BEZIER_PROP):
        return "bezierCurve"
    return _ORIG["shape_type"](ob)


# --- polyToCurve -------------------------------------------------------------------------------------------------

def _edge_chain(ob, ids):
    """Vertex indices along the named edges (one chain), and whether it closes. Starts at the first named edge's
    first vertex and runs towards its second."""
    me = ob.data
    adj = {}
    for i in ids:
        a, b = me.edges[i].vertices
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    if not adj:
        return [], False
    ends = [v for v, n in adj.items() if len(n) == 1]
    first = me.edges[ids[0]].vertices
    start = ends[0] if ends else first[0]
    chain, prev = [start], None
    if not ends:
        chain.append(first[1])
        prev = start
    while True:
        cur = chain[-1]
        nxt = [v for v in adj[cur] if v != (prev if prev is not None else -1) and (v not in chain or
                                                                                  (v == chain[0] and not ends))]
        if not nxt or nxt[0] == chain[0]:
            break
        prev = cur
        chain.append(nxt[0])
    return chain, not ends


def polyToCurve(*args, **kwargs):
    """``polyToCurve pCyl.e[0:7] -form 2 -degree 3``: Modify > Convert > Polygon Edges to Curve: a curve through the
    vertices of the edge chain (a closed loop: periodic uniform, ``-form 0`` open / 1 periodic / 2 best guess;
    degree 1 = through them as CVs). New polyToCurveN; returns [curve, polyEdgeToCurveN]."""
    _co._object_mode()
    from ..operators import surfaces_math as sm
    f = _Flags("polyToCurve", kwargs)
    ch, name = _common(f)
    form = int(f.get("form", "f", 2))
    degree = int(f.get("degree", "d", 3))
    for flags in (("conformToSmoothMeshPreview", "csm"), ("usm", "usm"), ("addUnderTransform", "ut")):
        f.get(*flags)
    f.done()
    picks = {}
    for n in _flatten(args):
        m = _EDGES.match(str(n))
        if m is None:
            raise RuntimeError(f"polyToCurve: {n} is not a polygon edge")
        ob = _shim._object(m.group("ob"))
        n_e = len(ob.data.edges)
        ids = range(n_e) if m.group("a") == "*" else range(int(m.group("a")), int(m.group("b") or m.group("a")) + 1)
        picks.setdefault(ob, []).extend(ids)
    made = []
    for ob, ids in picks.items():
        chain, closed = _edge_chain(ob, ids)
        if len(chain) < 2:
            continue
        mw = ob.matrix_world
        pts = [tuple(mw @ ob.data.vertices[v].co) for v in chain]
        periodic = closed and form != 0
        if not periodic and closed:
            pts.append(pts[0])
        if degree == 1 or len(pts) < 3:
            c = _co._mc(pts + (pts[:1] if periodic else []),
                        [float(i) for i in range(len(pts) + (1 if periodic else 0))], 1)
        elif periodic:
            n = len(pts)
            knots = [float(i - 2) for i in range(n + 5)]
            c = _co._mc(sm._interp_periodic(pts, knots), knots, 3, None, True)
        else:
            params = [0.0]
            for p, q in zip(pts, pts[1:]):
                params.append(params[-1] + (Vector(q) - Vector(p)).length)
            params = [x / params[-1] * (len(pts) - 1) for x in params]
            knots = [params[0]] * 3 + params[1:-1] + [params[-1]] * 3
            c = _co._mc(sm._interp_open(pts, params, knots), knots, 3)
        made.append(_co._new_curve("polyToCurve", c))
    if not made:
        raise RuntimeError("polyToCurve: give polygon edges")
    if name and len(made) == 1:
        _shim.set_name(made[0], str(name))
    _co._select(made)
    return [o.name for o in made] + ([_co._node("polyEdgeToCurve")] if ch else [])


# --- duplicateSurface --------------------------------------------------------------------------------------------

def _span_range(knots, degree, index):
    """Parameter range of span ``index`` (Maya's ``sf[i]`` numbering over distinct knots in the domain)."""
    lo, hi = knots[degree - 1], knots[len(knots) - degree]
    k = sorted({x for x in knots if lo - 1e-12 <= x <= hi + 1e-12})
    if not 0 <= index < len(k) - 1:
        raise RuntimeError(f"duplicateSurface: no patch {index}")
    return k[index], k[index + 1]


def _indices(text, count):
    if text in ("*", ""):
        return list(range(count))
    lo, _c, hi = text.partition(":")
    return list(range(int(lo), int(hi or lo) + 1))


def duplicateSurface(*args, **kwargs):
    """``duplicateSurface srf.sf[0][0] -ch 1``: Surfaces > Duplicate NURBS Patches: each named patch as a new
    duplicatedSurfaceN (original parameters kept). Returns [surfaces..., subSurfaceN]."""
    _prepare()
    sm = _ops()[3]
    f = _Flags("duplicateSurface", kwargs)
    ch, name = _common(f)
    for flags in (("local", "l"), ("mergeItems", "mi")):
        f.get(*flags)
    f.done()
    made = []
    for n in _flatten(args):
        m = _PATCH.match(_co._cos(str(n)).rsplit("|", 1)[-1])
        if m is None:
            ob = _shim._object(str(n))
            made.append(_co._new_surface("duplicatedSurface", _co._surf(ob), select=False))
            continue
        ob = _shim._object(m.group("ob"))
        s = _co._surf(ob)
        nu = len({x for x in s.knots_u}) - 1
        nv = len({x for x in s.knots_v}) - 1
        for i in _indices(m.group("a"), nu):
            for j in _indices(m.group("b"), nv):
                u0, u1 = _span_range(s.knots_u, s.degree_u, i)
                v0, v1 = _span_range(s.knots_v, s.degree_v, j)
                made.append(_co._new_surface("duplicatedSurface", sm.sub_patch(s, u0, u1, v0, v1), select=False))
    if name and len(made) == 1:
        _shim.set_name(made[0], str(name))
    _co._select(made)
    return [o.name for o in made] + ([_co._node("subSurface")] if ch else [])


# --- attachSurface / detachSurface / closeSurface ----------------------------------------------------------------

def attachSurface(*args, **kwargs):
    """``attachSurface a b -m 0|1 -bb 0.5 -rpo 1``: Surfaces > Attach on the nearest edges: Connect (``-m 0``, Maya's
    default; the shared edge kept at full multiplicity) or Blend (``-m 1``). ``-rpo 1``: the result replaces ``a``,
    else a new <a>attachedSurfaceN. Returns [result, b(, attachSurfaceN)]."""
    _co._object_mode()
    sm = _ops()[3]
    f = _Flags("attachSurface", kwargs)
    ch, _name = _common(f)
    rpo = _co._rpo(f, False)
    method = int(f.get("method", "m", 0))
    bias = float(f.get("blendBias", "bb", 0.5))
    for flags in (("blendKnotInsertion", "bki"), ("directionU", "du"), ("keepMultipleKnots", "kmk"),
                  ("parameter", "p"), ("reverse1", "rv1"), ("reverse2", "rv2"), ("swap1", "sw1"),
                  ("swap2", "sw2"), ("twist", "tw")):
        f.get(*flags)
    f.done()
    obs = _co._objects(args, 'SURFACE')
    if len(obs) != 2:
        raise RuntimeError("attachSurface: give two surfaces")
    _prepare()
    try:
        s = sm.attach(_co._surf(obs[0]), _co._surf(obs[1]), "BLEND" if method == 1 else "CONNECT", bias)
    except ValueError as ex:
        raise RuntimeError(f"attachSurface: {ex}") from None
    if rpo:
        target = obs[0]
        _co._set_surface(target, s)
    else:
        target = _co._new_surface(f"{obs[0].name}attachedSurface", s, select=False)
    _co._select([obs[1]])
    return [target.name, obs[1].name] + ([_co._node("attachSurface")] if ch else [])


def detachSurface(*args, **kwargs):
    """``detachSurface srf.u[0.5] [-d 0|1 -p t] -rpo 1``: Surfaces > Detach at the isoparms: the first piece stays in
    ``srf`` (``-rpo 1``; else a new detachedSurfaceN), the others are new detachedSurfaceN. A periodic direction is
    opened there instead. Returns [new pieces..., srf (rpo), detachSurfaceN]."""
    _prepare()
    sm = _ops()[3]
    f = _Flags("detachSurface", kwargs)
    ch, _name = _common(f)
    rpo = _co._rpo(f, False)
    direction = int(f.get("direction", "d", 1))
    plist = f.get("parameter", "p")
    keep = f.get("keep", "k")
    f.done()
    items = _co._items(args)
    obs = []
    for ob, *_r in items:
        if ob not in obs:
            obs.append(ob)
    out, made = [], []
    for ob in obs:
        s = _co._surf(ob)
        picks = [(kind.upper(), float(a)) for o, kind, a, _b in items if o == ob and kind in ("u", "v")]
        if plist is not None:
            picks += [("U" if direction == 0 else "V", float(x)) for x in _flatten([plist])]
        if not picks:
            raise RuntimeError("detachSurface: give an isoparm (srf.u[0.5])")
        dname = picks[0][0]
        d0, d1 = s.domain_u() if dname == "U" else s.domain_v()
        ts = sorted({round(t, 9) for d, t in picks if d == dname and d0 + 1e-9 < t < d1 - 1e-9})
        pieces, cur = [], s
        for t in reversed(ts):
            a, b = sm.detach(cur, dname, t)
            if b is None:
                cur = a
                continue
            pieces.insert(0, b)
            cur = a
        pieces.insert(0, cur)
        flags = [bool(k) for k in _flatten([keep])] if keep is not None else [True] * len(pieces)
        new = []
        if rpo:
            _co._set_surface(ob, pieces[0])
        elif flags[0]:
            new.append(_co._new_surface("detachedSurface", pieces[0], select=False))
        for p, k in zip(pieces[1:], flags[1:] + [True] * len(pieces)):
            if k:
                new.append(_co._new_surface("detachedSurface", p, select=False))
        made += new
        out += [o.name for o in new] + ([ob.name] if rpo else [])
    _co._select(made)
    return out + ([_co._node("detachSurface")] if ch else [])


def _close_lines(lines, knots, degree, ps):
    """Close every CV line (all with ``knots``): ps 0 = periodic over its CVs (uniform knots), else Maya's
    preserve shape (curves_math.close_preserve). Returns (lines, knots)."""
    cm = _ops()[2]
    out, new_knots = [], None
    for line in lines:
        if ps and len(line) > degree:
            cvs, new_knots = cm.close_preserve(line, knots, degree)
        else:
            cvs = list(line)
            if len(cvs) > 2 and (Vector(cvs[0]) - Vector(cvs[-1])).length < 1e-9:
                cvs = cvs[:-1]
            cvs = cvs + cvs[:degree]
            new_knots = [float(i - degree + 1) for i in range(len(cvs) + degree - 1)]
        out.append(cvs)
    return out, new_knots


def closeSurface(*args, **kwargs):
    """``closeSurface srf -d 0|1|2 -ps 0|1 -rpo 1``: Surfaces > Open/Close in U (0), V (1) or both (2): an open
    direction becomes periodic (``-ps 0`` over the CVs as they are, uniform knots; ``-ps 1`` Maya's preserve shape),
    a periodic one opens. ``-rpo 0`` makes <srf>closedSurfaceN. Returns [surface, closeSurfaceN]."""
    _co._object_mode()
    sm = _ops()[3]
    from ..operators.surfaces_math_base import _along, _from_lines_u
    f = _Flags("closeSurface", kwargs)
    ch, _name = _common(f)
    rpo = _co._rpo(f, False)
    d = int(f.get("direction", "d", 0))
    ps = int(f.get("preserveShape", "ps", 1))
    for flags in (("blendBias", "bb"), ("blendKnotInsertion", "bki"), ("parameter", "p")):
        f.get(*flags)
    f.done()
    out = []
    obs = _co._objects(args, 'SURFACE')
    _prepare()
    for ob in obs:
        s = _co._surf(ob)
        for dname in {0: ("U",), 1: ("V",), 2: ("U", "V")}.get(d, ("U",)):
            w, back = _along(s, dname)
            if w.periodic_u:
                s = sm.open_periodic(s, dname)
                continue
            lines, knots = _close_lines(w.lines_u(), w.knots_u, w.degree_u, ps)
            s = back(_from_lines_u(lines, knots, w, periodic_u=True))
        target = ob if rpo else _co._copy_object(ob, f"{ob.name}closedSurface")
        _co._set_surface(target, s)
        out.append(target)
    _co._select(out)
    return [o.name for o in out] + ([_co._node("closeSurface")] if ch else [])


# --- bevelPlus ---------------------------------------------------------------------------------------------------

# Maya's default Bevel Plus (bevel both sides, width / depth 0.1, extrude 0.25, Straight Out outer style, 6 samples
# per span): the profile rings as (outward offset, height) in Maya units, front bevel, extrusion (2 segments), back
# bevel. Offsets as measured at the curve's span ends (Maya's outer style curve is a fit: 0.0977 for width 0.1).
_BEVEL_PROFILE = ((0.0, 0.0), (0.022587, 0.023125), (0.045173, 0.04625), (0.071422, 0.073125),
                  (0.097672, 0.1), (0.097672, 0.225), (0.097672, 0.35), (0.071422, 0.376875),
                  (0.045173, 0.40375), (0.022587, 0.426875), (0.0, 0.45))
_BEVEL_SAMPLES = 6


def _bevel_solid(c, k):
    """(verts, faces) of the bevelled solid of closed MCurve ``c`` (world Blender space, Maya unit ``k``)."""
    cm = _ops()[2]
    lo, hi = _co._domain(c)
    brk = sorted({x for x in c.knots if lo - 1e-12 <= x <= hi + 1e-12})
    us = [a + (b - a) * i / _BEVEL_SAMPLES for a, b in zip(brk, brk[1:]) for i in range(_BEVEL_SAMPLES)]
    pts = [Vector(cm.evaluate(c.cvs, c.knots, c.degree, u, c.weights)) for u in us]
    n = len(pts)
    normal = Vector()
    for p, q in zip(pts, pts[1:] + pts[:1]):
        normal += p.cross(q)
    normal = normal.normalized() if normal.length > 1e-12 else Vector((0.0, 0.0, 1.0))
    centre = sum(pts, Vector()) / n
    outs = []
    for i, p in enumerate(pts):
        t = (pts[(i + 1) % n] - pts[i - 1]).normalized()
        o = t.cross(normal).normalized()
        if o.dot(p - centre) < 0:
            o = -o
        outs.append(o)
    verts = [tuple(p + o * (w * k) + normal * (h * k)) for w, h in _BEVEL_PROFILE for p, o in zip(pts, outs)]
    faces = [list(reversed(range(n)))]
    for r in range(len(_BEVEL_PROFILE) - 1):
        a, b = r * n, (r + 1) * n
        faces += [[a + i, a + (i + 1) % n, b + (i + 1) % n, b + i] for i in range(n)]
    last = (len(_BEVEL_PROFILE) - 1) * n
    faces.append(list(range(last, last + n)))
    return verts, faces


def bevelPlus(*args, **kwargs):
    """``bevelPlus crv -ch 1``: Surfaces > Bevel Plus (default options) on a closed planar curve: a polygon solid
    bevelPolygonN (front cap, bevel, extrusion, back bevel, back cap; 6 samples per span, the cap n-gons kept),
    the curve kept. Returns [bevelPolygonN, bevelPlusN]."""
    _co._object_mode()
    from ..operators import naming, prim_history, scene_axes
    f = _Flags("bevelPlus", kwargs)
    ch, name = _common(f)
    for flags in (("width", "w"), ("depth", "d"), ("extrudeDepth", "ed"), ("capSides", "cap"),
                  ("bevelInside", "bin"), ("joinSurfaces", "js"), ("numberOfSides", "ns"),
                  ("outerStyle", "os"), ("innerStyle", "is"), ("polygon", "po"), ("tolerance", "tol"),
                  ("normalsOutwards", "no"), ("range", "rn")):
        f.get(*flags)
    f.done()
    obs = _co._objects(args, 'CURVE')
    made = []
    node = None
    for ob in obs:
        c = _co._curve(ob)
        verts, faces = _bevel_solid(c, _co._k())
        me = bpy.data.meshes.new("bevelPolygonShape")
        me.from_pydata(verts, [], faces)
        me.update()
        new = bpy.data.objects.new("bevelPolygon", me)
        scene_axes.new_object(new)
        (bpy.context.collection or bpy.context.scene.collection).objects.link(new)
        naming.apply_maya_name(new, "bevelPolygon")
        if ch:
            node = node or prim_history.any_node_name("bevelPlus")
            # Maya: bevelPlus1 reads the curve (its history upstream) and its outer style curve
            style = "outerStyleCurve%d" % naming.next_number("outerStyleCurve", prim_history.upstream_names())
            prim_history.set_input_node(me, node, "bevelPlus", [{"source": ob.name},
                                                                {"name": style, "type": "styleCurve"}])
        made.append(new)
    if name and len(made) == 1:
        _shim.set_name(made[0], str(name))
    _co._select(made)
    return [o.name for o in made] + ([node] if node else [])


def _extend_shim():
    old = _shim.shape_type
    _ORIG["shape_type"] = old
    shape_type.__wrapped__ = old
    _shim.shape_type = shape_type


__all__ = ["duplicateCurve", "hardenPointCurve", "curveIntersect", "nurbsCurveToBezier", "polyToCurve",
           "duplicateSurface", "attachSurface", "detachSurface", "closeSurface", "bevelPlus"]
