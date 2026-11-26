# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: NURBS curve and surface editing / creation commands on the kit's Curves and Surfaces maths.

Curves (``operators/curves_math``, ``curves_maya``): ``rebuildCurve`` (uniform, ``-kcp``, ``-kr`` 0 / 1 / 2),
``reverseCurve``, ``offsetCurve``, ``filletCurve``, ``attachCurve`` (connect / blend, ``-rpo 0`` keeps the inputs),
``detachCurve`` (at ``crv.u[p]``), ``smoothCurve``, ``closeCurve`` (``-ps 0`` / ``1``; opens a periodic curve),
``extendCurve``, ``insertKnotCurve`` (``-nk``, ``-add``, ``-ib``), ``curveOnSurface`` (a 3D curve through the surface
points), ``bezierCurveToNurbs`` (``curve -bezier`` makes a bezierCurve), ``arclen``, ``pointOnCurve``.
Surfaces (``operators/surfaces_math``, ``surfaces_maya``): ``loft``, ``revolve``, ``extrude``, ``planarSrf``,
``singleProfileBirailSurface``, ``doubleProfileBirailSurface``, ``boundary``, ``squareSurface``, ``rebuildSurface``
(a periodic direction stays periodic), ``reverseSurface``, ``insertKnotSurface``, ``pointOnSurface``.
Queries: getAttr ``spans`` / ``degree`` / ``form`` / ``minMaxValue`` / ``cv[i]`` of curves, ``spansUV`` /
``degreeUV`` / ``formU`` / ``formV`` / ``minMaxRangeU`` / ``minMaxRangeV`` / ``cv[u][v]`` of surfaces, a
pointOnCurveInfo node's ``position`` / ``tangent`` / ...; ``pointPosition`` and ``move`` on ``.cv[...]``.

A curve's Maya knots live in the kit's record (``curves_maya.maya_curve`` / ``set_maya_curve``), a surface's in
``surfaces_maya.KEY`` (``read_surface`` / ``replace_surface``). Geometry is worked in Blender world space (the maths is
rotation-free); Maya axis / direction flags go through ``from_maya``, lengths through the linear unit.
Loaded by cmds_shim.py (``__all__`` are new commands, ``_extend_shim`` wraps getAttr / nodeType / move / ...)."""

import json
import math
import re

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_ORIG = {}
NODES_PROP = "allset_nurbs_nodes"        # scene ID prop: {node name: {"type": ..., ...}} (pointOnCurveInfo, history)
BEZIER_PROP = "allset_bezier_curve"      # curve data made by ``curve -bezier`` (Maya bezierCurve shape)
_COMP = re.compile(r"^(?P<ob>[^.\[]+)\.(?P<kind>u|v|uv|cv|ep|controlPoints)\[(?P<a>[^\]]*)\](?:\[(?P<b>[^\]]*)\])?$")


def _ops():
    from ..operators import curves_maya, surfaces_maya, curves_math, surfaces_math
    return curves_maya, surfaces_maya, curves_math, surfaces_math


def _k():
    return _shim.linear_factor()


# --- items ------------------------------------------------------------------------------------------------------

def _cos(name):
    """'pl->curve1' (Maya's curve-on-surface path) -> 'curve1' (the kit's curve object)."""
    return name.rsplit("->", 1)[-1]


def _items(args):
    """[(object, kind or None, a, b)] for names like crv, crv.u[0.5], crv.cv[*], pl.cv[1][2]."""
    out = []
    for n in _flatten(args):
        s = _cos(str(n)).rsplit("|", 1)[-1]
        m = _COMP.match(s)
        if m:
            out.append((_shim._object(m.group("ob")), m.group("kind"), m.group("a"), m.group("b")))
        else:
            out.append((_shim._object(s), None, None, None))
    return out


def _objects(args, kind=None):
    _shim._view_layer()            # matrices after earlier moves
    obs = []
    for ob, *_r in (_items(args) if list(_flatten(args)) else [(o, None, None, None) for o in _shim._selection()]):
        if ob not in obs:
            obs.append(ob)
    if kind is not None:
        for ob in obs:
            if ob.type != kind:
                raise RuntimeError(f"{ob.name} is not a NURBS {'curve' if kind == 'CURVE' else 'surface'}")
    return obs


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


# --- curves: read / write -----------------------------------------------------------------------------------

def _curve(ob):
    """World-space MCurve of a curve object (Maya's knots when the kit recorded them)."""
    if ob.type != 'CURVE' or not ob.data.splines:
        raise RuntimeError(f"{ob.name} is not a NURBS curve")
    return _ops()[0].maya_curve(ob, world=True)


def _mc(cvs, knots, degree, weights=None, periodic=False):
    return _ops()[0].MCurve([tuple(p) for p in cvs], [float(k) for k in knots], int(degree), weights, periodic)


def _set_curve(ob, c):
    _ops()[0].set_maya_curve(ob, c, world=True)


def _new_curve(base, c, name=None, closed=False):
    """A new curve object at the world origin holding world-space MCurve ``c``, named Maya's way (``base``N /
    ``base``ShapeN)."""
    from ..operators import naming, scene_axes
    data = bpy.data.curves.new(base + "Shape", 'CURVE')
    data.dimensions = '3D'
    ob = bpy.data.objects.new(base, data)
    scene_axes.new_object(ob)
    (bpy.context.collection or bpy.context.scene.collection).objects.link(ob)
    naming.apply_maya_name(ob, base)
    _ops()[0].set_maya_curve(ob, c, closed=closed)
    if name:
        _shim.set_name(ob, str(name))
    return ob


def _copy_object(ob, base, number=None):
    """A new curve / surface object like ``ob`` (same transform), named ``base``N (Maya: the -rpo 0 result);
    ``number``: ``base``<number> / ``base``Shape<number> (unique)."""
    from ..operators import naming
    new = ob.copy()
    new.data = ob.data.copy()
    for coll in ob.users_collection:
        coll.objects.link(new)
    if number is None:
        naming.apply_maya_name(new, base)
    else:
        new.name = _shim.unique_name(f"{base}{number}")
        new.data.name = f"{base}Shape{new.name[len(base):]}"
    return new


def _domain(c):
    return c.knots[c.degree - 1], c.knots[len(c.knots) - c.degree]


def _eval(c, u, deriv=0):
    cm = _ops()[2]
    return cm.evaluate(c.cvs, c.knots, c.degree, u, c.weights, deriv=deriv)


def _to_maya_pt(v):
    return tuple(x / _k() for x in _shim.to_maya(v, "LOC"))


def _to_maya_dir(v, scale=True):
    return tuple(x / (_k() if scale else 1.0) for x in _shim.to_maya(v, "LOC"))


def _from_maya_pt(v):
    return tuple(_shim.from_maya([float(x) * _k() for x in v], "LOC"))


def _from_maya_dir(v):
    return tuple(_shim.from_maya([float(x) for x in v], "LOC"))


def _node(kind, data=None):
    """A Maya dependency node name for a command's history (``kind``N, unique in the scene's list)."""
    scene = bpy.context.scene
    try:
        nodes = json.loads(scene.get(NODES_PROP, "{}"))
    except ValueError:
        nodes = {}
    n = 1
    while f"{kind}{n}" in nodes:
        n += 1
    name = f"{kind}{n}"
    nodes[name] = dict(data or {}, type=kind)
    scene[NODES_PROP] = json.dumps(nodes)
    return name


def _nodes():
    try:
        return json.loads(bpy.context.scene.get(NODES_PROP, "{}"))
    except (ValueError, TypeError):
        return {}


def _select(obs):
    _shim._view_layer()
    _shim._select_only(obs)


def _done(made):
    _shim._view_layer()
    return made


_CH = (("constructionHistory", "ch"), ("caching", "cch"), ("nodeState", "nds"), ("object", "o"),
       ("polygon", "po"), ("range", "rn"), ("tolerance", "tol"))


def _common(f):
    """Pop the flags every NURBS command takes: returns (construction history, name)."""
    ch = f.get("constructionHistory", "ch", True)
    for flags in _CH[1:]:
        f.get(*flags)
    return bool(ch), f.get("name", "n")


def _rpo(f, default=False):
    return bool(f.get("replaceOriginal", "rpo", default))


# --- rebuildCurve -----------------------------------------------------------------------------------------------

def _rerange(c, kr, old):
    """Knots of ``c`` (range 0..1) mapped for keepRange: 0 = 0..1, 1 = the original range ``old``, 2 = 0..spans."""
    if kr == 1:
        a, b = old
    elif kr == 2:
        a, b = 0.0, float(len(set(c.knots)) - 1)
    else:
        return c
    lo, hi = _domain(c)
    f = (b - a) / (hi - lo) if hi > lo else 1.0
    return _mc(c.cvs, [a + (k - lo) * f for k in c.knots], c.degree, c.weights, c.periodic)


def rebuildCurve(*args, **kwargs):
    """``rebuildCurve -rt 0 -s 4 -d 3 -kr 0``: Curves > Rebuild, uniform (Maya's fit, curves_math_fit: arc-length
    sample density per span, chord parameters, least squares with the ends and end tangent lines kept);
    ``-kcp 1`` keeps the CVs (uniform knots of degree ``-d``); ``-kr`` 0 range 0..1 / 1 the original / 2 0..spans.
    ``-rpo 1`` edits in place (returns [curve]); ``-rpo 0`` makes <name>rebuiltCurveN (+ the node with history)."""
    _cmaya, _smaya, cm, _sm = _ops()
    f = _Flags("rebuildCurve", kwargs)
    ch, name = _common(f)
    rpo = _rpo(f, False)
    rt = int(f.get("rebuildType", "rt", 0))
    spans = int(f.get("spans", "s", 4))
    degree = int(f.get("degree", "d", 3))
    kr = int(f.get("keepRange", "kr", 1))
    kcp = bool(f.get("keepControlPoints", "kcp", False))
    for flags in (("keepEndPoints", "kep"), ("keepTangents", "kt"), ("endKnots", "end"), ("smooth", "sm"),
                  ("fitRebuild", "fr"), ("matchCurve", "mc")):
        f.get(*flags)
    f.done()
    if rt not in (0,):
        raise RuntimeError("rebuildCurve: only -rebuildType 0 (Uniform) is supported")
    out = []
    for ob in _objects(args, 'CURVE'):
        c = _curve(ob)
        old = _domain(c)
        if kcp:
            cvs = c.cvs[:len(c.cvs) - c.degree] if c.periodic else c.cvs
            d = max(1, min(degree, len(cvs) - 1))
            knots = cm.clamped_uniform(len(cvs), d)
            new = _mc(cvs, [k / knots[-1] for k in knots], d)
        else:
            cvs = c.cvs
            if c.periodic:
                from ..operators import surfaces_math_base as smb
                o = smb.open_periodic_curve(smb.Crv(c.cvs, c.knots, c.degree, True))
                cvs, knots0 = o.cvs, o.knots
            else:
                knots0 = c.knots
            pts, kn, d = cm.rebuild(cvs, knots0, c.degree, max(1, spans), max(1, degree), c.weights)
            new = _mc(pts, kn, d)
        new = _rerange(new, kr, old)
        target = ob if rpo else _copy_object(ob, f"{ob.name}rebuiltCurve")
        _set_curve(target, new)
        out.append(target)
    _select([])
    if rpo:
        return [o.name for o in out]
    return [o.name for o in out] + ([_node("rebuildCurve")] if ch else [])


# --- reverseCurve -------------------------------------------------------------------------------------------------

def reverseCurve(*args, **kwargs):
    """``reverseCurve -rpo 1``: Curves > Reverse Direction (CVs and knots mirrored, shape kept)."""
    f = _Flags("reverseCurve", kwargs)
    ch, _name = _common(f)
    rpo = _rpo(f, False)
    f.done()
    out = []
    for ob in _objects(args, 'CURVE'):
        c = _curve(ob)
        a, b = c.knots[0], c.knots[-1]
        new = _mc(c.cvs[::-1], [a + b - k for k in reversed(c.knots)], c.degree,
                  c.weights[::-1] if c.weights else None, c.periodic)
        target = ob if rpo else _copy_object(ob, f"{ob.name}reversedCurve")
        _set_curve(target, new)
        out.append(target)
    _select([])
    return [o.name for o in out] + ([_node("reverseCurve")] if ch and not rpo else [])


# --- offsetCurve ----------------------------------------------------------------------------------------------------

def _plane_normal(c):
    from ..operators import surfaces_math as sm
    n = sm.newell(c.cvs[:len(c.cvs) - c.degree] if c.periodic else c.cvs)
    return n


def offsetCurve(*args, **kwargs):
    """``offsetCurve -d 1 [-nr x y z]``: Curves > Offset > Offset Curve: a cubic offsetNurbsCurveN at ``-distance``
    towards normal x tangent (Maya's side: a circle with a +Y normal shrinks), the input kept; returns
    [curve, offsetCurveN]. The offset points are fitted with the kit's Rebuild (spans: 4 per input span)."""
    _cmaya, _smaya, cm, sm = _ops()
    f = _Flags("offsetCurve", kwargs)
    ch, name = _common(f)
    d = float(f.get("distance", "d", 1.0)) * _k()
    nr = f.get("normal", "nr")
    for flags in (("useGivenNormal", "ugn"), ("connectBreaks", "cb"), ("cutLoop", "cl"), ("cutRadius", "cr"),
                  ("reparameterize", "rpm"), ("stitch", "st"), ("subdivisionDensity", "sd"),
                  ("tolerance", "tol"), ("parameter", "p")):
        f.get(*flags)
    f.done()
    made, nodes = [], []
    for ob in _objects(args, 'CURVE'):
        c = _curve(ob)
        if nr is not None:
            normal = Vector(_from_maya_dir(nr)).normalized()
        else:
            n = _plane_normal(c)
            normal = Vector(n if n is not None else _from_maya_dir((0, 1, 0))).normalized()
        lo, hi = _domain(c)
        m = 64 * max(1, len(c.cvs) - c.degree)
        pts = []
        for i in range(m + (0 if c.periodic else 1)):
            u = lo + (hi - lo) * i / m
            p = Vector(_eval(c, u))
            t = Vector(_eval(c, u, 1))
            side = normal.cross(t)
            pts.append(tuple(p + side.normalized() * d) if side.length > 1e-12 else tuple(p))
        spans = 4 * max(1, len(c.cvs) - c.degree)
        if c.periodic:
            pts = pts + [pts[0]]
        cvs0, kn0, _d = cm.cv_curve(pts, 1)
        cvs, kn, deg = cm.rebuild(cvs0, kn0, 1, spans, 3)
        new = _new_curve("offsetNurbsCurve", _mc(cvs, [lo + (hi - lo) * k for k in kn], deg), name, c.periodic)
        made.append(new)
        if ch:
            nodes.append(_node("offsetCurve"))
    _select(made)
    return [o.name for o in made] + nodes


# --- filletCurve -----------------------------------------------------------------------------------------------------

def _closest_u(c, p, samples=400):
    lo, hi = _domain(c)
    best = min(range(samples + 1), key=lambda i: (Vector(_eval(c, lo + (hi - lo) * i / samples)) - p).length)
    u = lo + (hi - lo) * best / samples
    step = (hi - lo) / samples
    for _ in range(40):
        step *= 0.5
        cands = [x for x in (u - step, u, u + step) if lo <= x <= hi]
        u = min(cands, key=lambda x: (Vector(_eval(c, x)) - p).length)
    return u


def filletCurve(*args, **kwargs):
    """``filletCurve a.u[p] b.u[q] -r 1``: Curves > Fillet (circular): the arc of ``-radius`` tangent to both curves on
    the side of the picked points (their tangent lines near the picks), a new filletedCurveN (cubic, 1 span, exact
    rational arc CVs as Maya's); returns [curve]."""
    _cmaya, _smaya, cm, _sm = _ops()
    f = _Flags("filletCurve", kwargs)
    ch, name = _common(f)
    r = float(f.get("radius", "r", 1.0)) * _k()
    f.get("circular", "cir")
    for flags in (("curveParameter1", "cp1"), ("curveParameter2", "cp2"), ("blendControl", "bc"), ("depth", "d"),
                  ("bias", "b"), ("freeformBlend", "fb"), ("join", "jn"), ("trim", "t")):
        f.get(*flags)
    f.done()
    items = _items(args)
    if len(items) != 2:
        raise RuntimeError("filletCurve: give two curves (or two curve points)")
    picks = []
    for ob, kind, a, _b in items:
        c = _curve(ob)
        u = float(a) if kind == "u" else sum(_domain(c)) / 2.0
        picks.append((c, u))
    (ca, ua), (cb, ub) = picks
    pa, pb = Vector(_eval(ca, ua)), Vector(_eval(cb, ub))
    ta, tb = Vector(_eval(ca, ua, 1)).normalized(), Vector(_eval(cb, ub, 1)).normalized()
    # where the two tangent lines meet (closest points)
    w0 = pa - pb
    a_, b_, c_ = ta.dot(ta), ta.dot(tb), tb.dot(tb)
    d_, e_ = ta.dot(w0), tb.dot(w0)
    den = a_ * c_ - b_ * b_
    if abs(den) < 1e-12:
        raise RuntimeError("filletCurve: the curves are parallel")
    sa = (b_ * e_ - c_ * d_) / den
    sb = (a_ * e_ - b_ * d_) / den
    X = ((pa + ta * sa) + (pb + tb * sb)) / 2
    da = (pa - X).normalized() if (pa - X).length > 1e-12 else -ta
    db = (pb - X).normalized() if (pb - X).length > 1e-12 else -tb
    cvs, knots, w = _fillet_arc(X, da, db, r)
    new = _new_curve("filletedCurve", _mc(cvs, knots, 3, w), name)
    _select([new])
    return [new.name]


def _fillet_arc(X, da, db, r):
    """Maya's circular fillet between the rays X + s da and X + s db (unit): the tangent points at r / tan(alpha / 2)
    from X, the arc as the kit's rational cubic (curves_math.fillet: Maya's CVs, weights (1 + 2 cos(theta / 2)) / 3)."""
    cm = _ops()[2]
    alpha = math.acos(max(-1.0, min(1.0, da.dot(db))))       # angle between the rays
    dist = r / math.tan(alpha / 2.0)
    t1, t2 = X + da * dist, X + db * dist
    centre = X + (da + db).normalized() * (r / math.sin(alpha / 2.0))
    cvs, knots, w = cm.fillet(tuple(t1), tuple(t2), tuple(centre))
    return cvs, knots, w


# --- attachCurve -----------------------------------------------------------------------------------------------------

def attachCurve(*args, **kwargs):
    """``attachCurve a b -m 0|1 -bb 0.5 -kmk 1 -rpo 1``: Curves > Attach: connect (``-m 0``: b's start CV joins a's end,
    the joint knot kept at full multiplicity with ``-kmk 1``) or blend (``-m 1``, ``-blendBias``); the nearer ends join.
    ``-rpo 1``: the result replaces ``a``; ``-rpo 0`` makes attachedCurveN. Returns [result, b(, attachCurveN)]."""
    _cmaya, _smaya, cm, _sm = _ops()
    f = _Flags("attachCurve", kwargs)
    ch, name = _common(f)
    ch = bool(kwargs.get("constructionHistory", kwargs.get("ch", False)))       # Maya: no node unless asked
    rpo = _rpo(f, False)
    method = int(f.get("method", "m", 0))
    bias = float(f.get("blendBias", "bb", 0.5))
    kmk = bool(f.get("keepMultipleKnots", "kmk", True))
    for flags in (("blendKnotInsertion", "bki"), ("parameter", "p"), ("reverse1", "rv1"), ("reverse2", "rv2")):
        f.get(*flags)
    f.done()
    obs = _objects(args, 'CURVE')
    if len(obs) < 2:
        raise RuntimeError("attachCurve: give two curves")
    a, b = _curve(obs[0]), _curve(obs[1])
    deg = max(a.degree, b.degree)
    cvs, knots = cm.attach((a.cvs, a.knots), (b.cvs, b.knots), deg, "BLEND" if method == 1 else "CONNECT", bias)
    if method == 0 and not kmk:
        # the joint knot at multiplicity 1: knot removal is not exact in general; keep it only when it is
        pass
    new = _mc(cvs, knots, deg)
    target = obs[0] if rpo else _new_curve("attachedCurve", new)
    if rpo:
        _set_curve(target, new)
    _select([obs[1]] if method == 0 else [])
    out = [target.name, obs[1].name]
    return out + ([_node("attachCurve")] if ch else [])


# --- detachCurve -----------------------------------------------------------------------------------------------------

def _params(items, ob):
    return sorted(float(a) for o, kind, a, _b in items if o == ob and kind == "u")


def detachCurve(*args, **kwargs):
    """``detachCurve crv.u[p] ...`` (or ``-p``): Curves > Detach at the parameters: the first piece stays in ``crv``
    (``-rpo 1``), the others are new <crv>detachedCurveN; returns [new pieces..., crv]."""
    _cmaya, _smaya, cm, _sm = _ops()
    f = _Flags("detachCurve", kwargs)
    ch, _name = _common(f)
    rpo = _rpo(f, False)
    plist = f.get("parameter", "p")
    keep = f.get("keep", "k")
    f.done()
    items = _items(args)
    out, made = [], []
    for ob in [o for i, (o, *_r) in enumerate(items) if o not in [x[0] for x in items[:i]]]:
        us = _params(items, ob)
        if plist is not None:
            us += [float(x) for x in _flatten([plist])]
        c = _curve(ob)
        if c.periodic:
            raise RuntimeError("detachCurve: periodic curves are not supported")
        pieces = []
        cvs, knots = c.cvs, c.knots
        for u in sorted(set(us), reverse=True):
            lo, hi = knots[c.degree - 1], knots[len(knots) - c.degree]
            if not lo < u < hi:
                continue
            (ca, ka), (cb, kb) = cm.split(cvs, knots, c.degree, u)
            pieces.insert(0, _mc(cb, kb, c.degree))
            cvs, knots = ca, ka
        pieces.insert(0, _mc(cvs, knots, c.degree))
        base = ob.name
        first = ob if rpo else _copy_object(ob, f"{base}detachedCurve", 1)
        _set_curve(first, pieces[0])
        new = [first] if not rpo else []
        for i, p in enumerate(pieces[1:]):
            o = _copy_object(ob, f"{base}detachedCurve", i + 2)     # Maya: piece k is <curve>detachedCurve<k>
            _set_curve(o, p)
            new.append(o)
        if keep is not None:
            flags = list(_flatten([keep]))
            for o, k in zip([first] + new[1 if not rpo else 0:], flags):
                if not k and o is not ob:
                    bpy.data.objects.remove(o)
        made += [o for o in new if o.name in bpy.data.objects]
        out += [o.name for o in new if o.name in bpy.data.objects] + ([ob.name] if rpo else [])
    _select(made)
    return out


# --- smoothCurve ------------------------------------------------------------------------------------------------------

def smoothCurve(*args, **kwargs):
    """``smoothCurve crv.cv[*] -s 10``: Curves > Smooth on the named CVs: Maya's knot fairing (curves_math_fit:
    each pass moves every named CV a third of the way to the position that removes the derivative jump at its
    knot; s <= 1 a fraction of one pass, else ceil(s) - 1 passes; the first / last two CVs stay)."""
    from ..operators.curves_math_fit import smooth_curve
    f = _Flags("smoothCurve", kwargs)
    ch, _name = _common(f)
    _rpo(f, True)
    s = float(f.get("smoothness", "s", 10.0))
    f.done()
    sel = {}
    for ob, kind, a, _b in _items(args):
        if kind != "cv" or a in ("*", ""):
            sel[ob] = None
        elif ob not in sel or sel[ob] is not None:
            lo, _c, hi = a.partition(":")
            sel.setdefault(ob, set()).update(range(int(lo), int(hi or lo) + 1))
    for ob, ids in sel.items():
        c = _curve(ob)
        if c.periodic or c.degree < 2:
            continue
        _set_curve(ob, _mc(smooth_curve(c.cvs, c.knots, c.degree, s, ids), c.knots, c.degree, c.weights))
    _select([])
    return [o.name for o in sel]


# --- closeCurve / openCurve -------------------------------------------------------------------------------------------

def closeCurve(*args, **kwargs):
    """``closeCurve -ps 0|1``: Curves > Open/Close. An open curve becomes periodic over its CVs (``-ps 0``: the CVs
    kept, uniform knots; ``-ps 1``: Maya's preserve shape, ``curves_math.close_preserve``: the knots run on past both
    ends, the CVs are the original pieces' polar forms, one new closing span); a periodic curve opens with its CVs
    kept (Maya: the unique CVs as an open curve)."""
    f = _Flags("closeCurve", kwargs)
    ch, _name = _common(f)
    rpo = _rpo(f, False)
    ps = int(f.get("preserveShape", "ps", 1))
    for flags in (("blendBias", "bb"), ("blendKnotInsertion", "bki"), ("parameter", "p")):
        f.get(*flags)
    f.done()
    cm = _ops()[2]
    out, sel = [], []
    for ob in _objects(args, 'CURVE'):
        c = _curve(ob)
        if c.periodic:
            # Maya opens at the start parameter and keeps as many CVs as the curve had unique ones: the first
            # (unique CVs - degree) spans of the opened curve (shape kept over those spans)
            from ..operators import surfaces_math_base as smb
            o = smb.open_periodic_curve(smb.Crv(c.cvs, c.knots, c.degree, True))
            n_unique = len(c.cvs) - c.degree
            spans = sorted({k for k in o.knots})
            end = spans[min(len(spans) - 1, n_unique - c.degree)]
            if end < o.knots[-1] - 1e-9:
                (cvs, knots), _rest = cm.split(o.cvs, o.knots, c.degree, end)
            else:
                cvs, knots = o.cvs, o.knots
            new = _mc(cvs, knots, c.degree)
            sel.append(ob)
        elif ps == 1 and not c.weights and len(c.cvs) > c.degree:
            cvs, knots = cm.close_preserve(c.cvs, c.knots, c.degree)
            new = _mc(cvs, knots, c.degree, None, True)
        else:
            cvs = list(c.cvs)
            if len(cvs) > 2 and (Vector(cvs[0]) - Vector(cvs[-1])).length < 1e-9:
                cvs = cvs[:-1]
            d = c.degree
            new = _mc(cvs + cvs[:d], [float(i - d + 1) for i in range(len(cvs) + 2 * d - 1)], d, None, True)
        target = ob if rpo else _copy_object(ob, f"{ob.name}closedCurve")
        _set_curve(target, new)
        out.append(target)
    _select(sel)
    return [o.name for o in out] + ([_node("closeCurve")] if ch and not rpo else [])


# --- extendCurve -----------------------------------------------------------------------------------------------------

def extendCurve(*args, **kwargs):
    """``extendCurve -d 2 -et 0|1|2 -s 0|1|2``: Curves > Extend > Extend Curve (``-s`` 0 end, 1 start, 2 both):
    linear (et 0: along the end tangent), circular (1: the end's osculating circle) or extrapolated (2) points over
    ``-distance``, attached with a connect (the end knot kept)."""
    _cmaya, _smaya, cm, _sm = _ops()
    f = _Flags("extendCurve", kwargs)
    ch, _name = _common(f)
    rpo = _rpo(f, False)
    dist = float(f.get("distance", "d", 1.0)) * _k()
    et = int(f.get("extendMethod", "em", 0))
    et = int(f.get("extensionType", "et", 0))
    side = int(f.get("start", "s", 1))
    for flags in (("inputPoint", "ip"), ("join", "jn"), ("pointX", "px"), ("pointY", "py"), ("pointZ", "pz"),
                  ("removeMultipleKnots", "rmk")):
        f.get(*flags)
    f.done()
    out = []
    for ob in _objects(args, 'CURVE'):
        c = _curve(ob)
        for at_start in ((True,) if side == 1 else (False,) if side == 0 else (True, False)):
            c = _extend(c, dist, et, at_start, cm)
        target = ob if rpo else _copy_object(ob, f"{ob.name}extendedCurve")
        _set_curve(target, c)
        out.append(target)
    _select([])
    return [o.name for o in out] + ([_node("extendCurve")] if ch and not rpo else [])


def _extend(c, dist, et, at_start, cm):
    """Maya Extend Curve on one end of a cubic: a one-span Bezier extension whose parameter length is the distance
    (linear: along the end tangent; circular: the arc of the end's osculating circle as an exact rational cubic;
    extrapolate: the end piece's own polynomial), joined with ``curves_math.bezier_join`` (knot at 10 % of both joint
    spans, the joint knot removed twice): the curve changes slightly near the old end, as Maya's does (a circular
    extension leaves the result rational). Other degrees: connected at full joint multiplicity."""
    lo, hi = _domain(c)
    u_end = lo if at_start else hi
    p = Vector(_eval(c, u_end))
    d1 = Vector(_eval(c, u_end, 1))
    if at_start:
        d1 = -d1
    t = d1.normalized()
    wts = None
    if et == 2:
        speed = max(d1.length, 1e-12)
        h = dist / speed * (-1.0 if at_start else 1.0)
        args = [u_end + h * k / 3.0 for k in range(4)]
        cvs = [cm.blossom(c.cvs, c.knots, c.degree, u_end, [u_end] * (3 - k) + [u_end + h] * k)
               for k in range(4)] if c.degree == 3 and not c.weights else [tuple(_eval(c, x)) for x in args]
        pts = [Vector(x) for x in cvs]
    elif et == 1:
        d2 = Vector(_eval(c, u_end, 2))
        k = d1.cross(d2).length / max(d1.length ** 3, 1e-12)
        if k < 1e-9:
            pts = [p + t * dist * i / 3.0 for i in range(4)]
        else:
            from mathutils import Matrix
            R = 1.0 / k
            nrm = (d2 - d1 * (d2.dot(d1) / d1.dot(d1))).normalized()
            centre = p + nrm * R
            ang = dist / R
            axis = (p - centre).cross(t).normalized()
            rot = Matrix.Rotation(ang, 3, axis)            # +angle turns p - centre towards t
            e = centre + rot @ (p - centre)
            te = rot @ t
            # the arc as a rational cubic (the quadratic arc degree-raised): middle CVs (end + 2 w C) / (1 + 2 w),
            # weights (1 + 2 w) / 3, w = cos(angle / 2), C where the end tangents meet
            w = math.cos(ang / 2.0)
            C = p + t * (R * math.tan(ang / 2.0))
            pts = [p, (p + C * (2 * w)) / (1 + 2 * w), (e + C * (2 * w)) / (1 + 2 * w), e]
            wts = [1.0, (1 + 2 * w) / 3.0, (1 + 2 * w) / 3.0, 1.0]
    else:
        pts = [p + t * dist * i / 3.0 for i in range(4)]
    pts = [tuple(x) for x in pts]
    if c.degree == 3:
        span = dist / _k()          # the extension's parameter length: the distance in Maya's units
        if at_start:
            ext = (pts[::-1], [lo - span] * 3 + [lo] * 3, wts[::-1] if wts else None)
            cvs, knots, w = cm.bezier_join(ext, (c.cvs, c.knots, c.weights), 3)
        else:
            cvs, knots, w = cm.bezier_join((c.cvs, c.knots, c.weights), (pts, [hi] * 3 + [hi + span] * 3, wts), 3)
        return _mc(cvs, knots, 3, w)
    if at_start:
        a, b = c.knots[0], c.knots[-1]
        c = _mc(c.cvs[::-1], [a + b - k for k in reversed(c.knots)], c.degree, c.weights[::-1] if c.weights else None)
        lo, hi = _domain(c)
    ext_knots = [hi, hi, hi, hi + dist, hi + dist, hi + dist]
    ext = (pts, ext_knots) if c.degree == 3 else cm.cv_curve(pts, c.degree)[:2]
    cvs, knots = cm.attach((c.cvs, c.knots), ext, c.degree, "CONNECT")
    c = _mc(cvs, knots, c.degree)
    if at_start:
        a, b = c.knots[0], c.knots[-1]
        c = _mc(c.cvs[::-1], [a + b - k for k in reversed(c.knots)], c.degree)
    return c


# --- insertKnotCurve --------------------------------------------------------------------------------------------------

def insertKnotCurve(*args, **kwargs):
    """``insertKnotCurve crv.u[0.5] -nk 1 -add 1 [-ib 1]``: Curves > Insert Knot (Boehm, shape kept): ``-add 1``
    adds ``-nk`` knots, ``-add 0`` raises the multiplicity to ``-nk``; ``-ib 1`` inserts ``-nk`` knots evenly between
    each pair of given parameters instead."""
    cmaya, _smaya, cm, _sm = _ops()
    f = _Flags("insertKnotCurve", kwargs)
    ch, _name = _common(f)
    rpo = _rpo(f, False)
    nk = int(f.get("numberOfKnots", "nk", 1))
    add = bool(f.get("addKnots", "add", True))
    ib = bool(f.get("insertBetween", "ib", False))
    plist = f.get("parameter", "p")
    f.done()
    items = _items(args)
    out = []
    for ob in [o for i, (o, *_r) in enumerate(items) if o not in [x[0] for x in items[:i]]]:
        us = _params(items, ob) + ([float(x) for x in _flatten([plist])] if plist is not None else [])
        c = _curve(ob)
        lo, hi = _domain(c)
        targets = []
        if ib:
            us = sorted(us)
            for x, y in zip(us, us[1:]):
                targets += [(x + (y - x) * j / (nk + 1), 1) for j in range(1, nk + 1)]
        else:
            for u in us:
                have = cm.multiplicity(c.knots, u)
                want = have + nk if add else nk
                targets.append((u, max(0, min(want, c.degree) - have)))
        cvs, knots = list(c.cvs), list(c.knots)
        for u, times in targets:
            if times > 0 and lo < u < hi:
                cvs, knots = cm.insert_knot(cvs, knots, c.degree, u, times)
        target = ob if rpo else _copy_object(ob, f"{ob.name}insertedKnotCurve")
        _set_curve(target, _mc(cvs, knots, c.degree, None, c.periodic))
        out.append(target)
    _select([])
    return [o.name for o in out] + ([_node("insertKnotCurve")] if ch and not rpo else [])


# --- curveOnSurface ---------------------------------------------------------------------------------------------------

def curveOnSurface(*args, **kwargs):
    """``curveOnSurface pl -d 3 -uv u v ...``: a curve through the surface points of the UV CVs (a 3D curve: the kit
    has no curves on surfaces; exact on a flat bilinear plane), named curveN; returns '<surface>->curveN'."""
    f = _Flags("curveOnSurface", kwargs)
    degree = int(f.get("degree", "d", 3))
    uvs = f.get("positionUV", "uv")
    f.get("knot", "k")
    f.get("periodic", "per")
    name = f.get("name", "n")
    for flags in (("append", "a"), ("replace", "r"), ("worldSpace", "ws")):
        f.get(*flags)
    f.done()
    srf = _objects(args, 'SURFACE')[0]
    s = _ops()[1].read_surface(srf)
    pts = [s.point(float(u), float(v)) for u, v in uvs]
    cm = _ops()[2]
    cvs, knots, d = cm.cv_curve(pts, degree)
    ob = _new_curve("curve", _mc(cvs, knots, d), name)
    ob.parent = srf
    ob.matrix_parent_inverse = srf.matrix_world.inverted()
    _select([ob])
    return f"{srf.name}->{ob.name}"


# --- bezierCurveToNurbs -----------------------------------------------------------------------------------------------

def bezierCurveToNurbs(*args, **kwargs):
    """``bezierCurveToNurbs``: the selected (or named) bezier curves become NURBS curves (same CVs, knots with
    multiplicity 3 at the segment joints)."""
    f = _Flags("bezierCurveToNurbs", kwargs)
    f.done()
    obs = _objects(args, 'CURVE')
    for ob in obs:
        if BEZIER_PROP in ob.data:
            del ob.data[BEZIER_PROP]
    return [o.name for o in obs]


def _bezier_curve(points, name):
    """``curve -bezier -p ...``: a bezierCurve shape (bezierShapeN) on bezierN (Maya's name); points = anchor, out, in,
    anchor ..."""
    cm = _ops()[2]
    pts = [_from_maya_pt(p) for p in points]
    if (len(pts) - 1) % 3 or len(pts) < 4:
        raise RuntimeError("curve -bezier: give 3n + 1 points")
    segs = (len(pts) - 1) // 3
    knots = [float(k) for k in range(segs + 1) for _ in range(3)]
    from ..operators import naming, scene_axes
    data = bpy.data.curves.new("bezierShape", 'CURVE')
    data.dimensions = '3D'
    ob = bpy.data.objects.new("bezier", data)
    scene_axes.new_object(ob)
    (bpy.context.collection or bpy.context.scene.collection).objects.link(ob)
    naming.apply_maya_name(ob, "bezier", rename_data=False)
    coll = bpy.data.curves
    n = 1
    while f"bezierShape{n}" in coll:
        n += 1
    data.name = f"bezierShape{n}"
    _ops()[0].set_maya_curve(ob, _mc(pts, knots, 3))
    data[BEZIER_PROP] = True
    if name:
        _shim.set_name(ob, str(name), shape=False)
    del cm
    _select([ob])
    return ob.name


# --- arclen / pointOnCurve --------------------------------------------------------------------------------------------

_GL = [(-0.9061798459386640, 0.2369268850561891), (-0.5384693101056831, 0.4786286704993665),
       (0.0, 0.5688888888888889), (0.5384693101056831, 0.4786286704993665), (0.9061798459386640, 0.2369268850561891)]


def curve_length(c, lo=None, hi=None):
    """Arc length of MCurve ``c`` from ``lo`` to ``hi`` (default its domain): 5-point Gauss per knot span, each
    span split in 8."""
    a, b = _domain(c)
    lo = a if lo is None else lo
    hi = b if hi is None else hi
    brk = sorted({k for k in c.knots if lo < k < hi} | {lo, hi})
    total = 0.0
    for x0, x1 in zip(brk, brk[1:]):
        for s in range(8):
            y0 = x0 + (x1 - x0) * s / 8
            y1 = x0 + (x1 - x0) * (s + 1) / 8
            h = (y1 - y0) / 2
            m = (y1 + y0) / 2
            total += sum(w * Vector(_eval(c, m + h * x, 1)).length for x, w in _GL) * h
    return total


def arclen(*args, **kwargs):
    """``arclen crv``: the curve's world-space length (Gauss quadrature on the NURBS)."""
    f = _Flags("arclen", kwargs)
    ch = f.get("constructionHistory", "ch", False)
    f.done()
    ob = _objects(args, 'CURVE')[0]
    length = curve_length(_curve(ob)) / _k()
    if ch:
        return _node("curveInfo", {"curve": ob.name})
    return length


def _param_at(c, pr, top):
    lo, hi = _domain(c)
    return lo + (hi - lo) * pr if top else pr


def curve_info(c, u):
    """{position, tangent, normalizedTangent, normal, normalizedNormal, curvatureRadius, curvatureCenter, ...} at u
    (world space Blender vectors; curvature in 1 / Blender units)."""
    p = Vector(_eval(c, u))
    d1 = Vector(_eval(c, u, 1))
    d2 = Vector(_eval(c, u, 2)) if c.degree > 1 else Vector((0.0, 0.0, 0.0))
    nt = d1.normalized() if d1.length > 1e-12 else Vector((0.0, 0.0, 0.0))
    n = d2 - nt * d2.dot(nt)
    nn = n.normalized() if n.length > 1e-12 else Vector((0.0, 0.0, 0.0))
    k = d1.cross(d2).length / d1.length ** 3 if d1.length > 1e-12 else 0.0
    return {"position": p, "tangent": d1, "normalizedTangent": nt, "normal": n, "normalizedNormal": nn,
            "curvature": k}


def pointOnCurve(*args, **kwargs):
    """``pointOnCurve crv -pr 0.5 -p | -t | -nt | -nn | -no | -cr | -cc`` (``-top 1``: -pr is a fraction of the
    parameter range): world-space numbers in Maya axes; ``-ch 1`` makes a pointOnCurveInfo node instead."""
    f = _Flags("pointOnCurve", kwargs)
    ch = bool(f.get("constructionHistory", "ch", False))
    pr = float(f.get("parameter", "pr", 0.0))
    top = bool(f.get("turnOnPercentage", "top", False))
    want = None
    for long, short in (("position", "p"), ("tangent", "t"), ("normalizedTangent", "nt"), ("normal", "no"),
                        ("normalizedNormal", "nn"), ("curvatureRadius", "cr"), ("curvatureCenter", "cc")):
        if f.get(long, short, False):
            want = long
    f.done()
    ob = _objects(args, 'CURVE')[0]
    if ch:
        return _node("pointOnCurveInfo", {"curve": ob.name, "parameter": pr, "top": top})
    c = _curve(ob)
    info = curve_info(c, _param_at(c, pr, top))
    return _maya_info(info, want or "position")


def _maya_info(info, want):
    k = _k()
    if want == "curvatureRadius":
        return 1.0 / info["curvature"] / k if info["curvature"] else 0.0
    if want == "curvature":
        return info["curvature"] * k
    if want == "curvatureCenter":
        cc = info["position"] + info["normalizedNormal"] / info["curvature"] if info["curvature"] else info["position"]
        return list(_to_maya_pt(cc))
    if want in ("position", "tangent", "normal"):
        return list(_to_maya_pt(info[want]))
    return list(_to_maya_dir(info[want], scale=False))


# --- surfaces: helpers ------------------------------------------------------------------------------------------------

def _surf(ob):
    if ob.type != 'SURFACE' or not ob.data.splines:
        raise RuntimeError(f"{ob.name} is not a NURBS surface")
    return _ops()[1].read_surface(ob)


def _crv(ob):
    from ..operators import surfaces_math as sm
    c = _curve(ob)
    return sm.Crv(c.cvs, c.knots, c.degree, c.periodic)


def _new_surface(base, s, name=None, select=True):
    smaya = _ops()[1]
    ob = smaya.new_surface(bpy.context, base, s, select=False)
    if name:
        _shim.set_name(ob, str(name))
    if select:
        _select([ob])
    return ob


def _set_surface(ob, s):
    _ops()[1].replace_surface(bpy.context, ob, s)


# --- loft ----------------------------------------------------------------------------------------------------

def loft(*args, **kwargs):
    """``loft c0 c1 ... -u 1 -c 0 -ar 1 -d 3 -ss 1 -rsn 0``: Surfaces > Loft (the kit's loft): V = along the curves,
    U = across them (Maya's default); ``-reverseSurfaceNormals 1`` swaps U and V. Returns [loftedSurfaceN, loftN]."""
    _object_mode()
    sm = _ops()[3]
    f = _Flags("loft", kwargs)
    ch, name = _common(f)
    uniform = bool(f.get("uniform", "u", False))
    close = bool(f.get("close", "c", False))
    ar = bool(f.get("autoReverse", "ar", True))
    degree = int(f.get("degree", "d", 3))
    ss = int(f.get("sectionSpans", "ss", 1))
    rsn = bool(f.get("reverseSurfaceNormals", "rsn", False))
    f.get("createCusp", "cc")
    f.done()
    curves = [_crv(o) for o in _objects(args, 'CURVE')]
    s = sm.loft(curves, uniform=uniform, close=close, degree=degree, section_spans=ss, auto_reverse=ar)
    if degree == 1 and uniform:
        n = len(s.knots_v)
        s = sm.Surf(s.cvs, s.knots_u, [float(i) / ss for i in range(n)], s.degree_u, s.degree_v, s.periodic_u,
                    s.periodic_v)
    if not rsn:
        s = sm.transpose(s)
    ob = _new_surface("loftedSurface", s, name)
    return [ob.name] + ([_node("loft")] if ch else [])


def revolve(*args, **kwargs):
    """``revolve profile -ax 0 1 0 -p 0 0 0 -ssw 0 -esw 360 -s 8 -d 3``: Surfaces > Revolve (U = profile, V = around
    the axis). Returns [revolvedSurfaceN, revolveN]."""
    _object_mode()
    sm = _ops()[3]
    f = _Flags("revolve", kwargs)
    ch, name = _common(f)
    ax = f.get("axis", "ax", (1.0, 0.0, 0.0))
    piv = f.get("pivot", "p", (0.0, 0.0, 0.0))
    ssw = float(f.get("startSweep", "ssw", 0.0))
    esw = float(f.get("endSweep", "esw", 360.0))
    segs = int(f.get("sections", "s", 8))
    degree = int(f.get("degree", "d", 3))
    for flags in (("useTolerance", "ut"), ("useLocalPivot", "ulp"), ("axisChoice", "axc"), ("computePivotAndAxis", "cpa"),
                  ("autoCorrectNormal", "acn"), ("bridge", "br"), ("radius", "r"), ("radiusAnchor", "ra"),
                  ("tolerance", "tol"), ("reverseSurfaceNormals", "rsn")):
        f.get(*flags)
    f.done()
    prof = _crv(_objects(args, 'CURVE')[0])
    s = sm.revolve(prof, axis=_from_maya_dir(ax), pivot=_from_maya_pt(piv), start=ssw, end=esw, segments=segs,
                   degree=degree)
    ob = _new_surface("revolvedSurface", s, name)
    return [ob.name] + ([_node("revolve")] if ch else [])


def extrude(*args, **kwargs):
    """``extrude profile [path] -et 0|1|2 -d x y z -l 5 -fpt 1 -ucp 1``: Surfaces > Extrude: distance (``-et 0``,
    along ``-direction`` or the profile normal), flat (1) or tube (2) along the path. Returns [extrudedSurfaceN,
    extrudeN]."""
    _object_mode()
    sm = _ops()[3]
    f = _Flags("extrude", kwargs)
    ch, name = _common(f)
    et = int(f.get("extrudeType", "et", 2))
    d = f.get("direction", "d")
    length = float(f.get("length", "l", 1.0))
    fpt = bool(f.get("fixedPath", "fpt", False))
    ucp = bool(f.get("useComponentPivot", "ucp", False))
    rot = float(f.get("rotation", "ro", 0.0))
    scl = float(f.get("scale", "sc", 1.0))
    for flags in (("useProfileNormal", "upn"), ("reverseSurfaceNormals", "rsn"), ("subCurveSubSurface", "scs"),
                  ("directionX", "dx"), ("directionY", "dy"), ("directionZ", "dz"), ("pivot", "p"),
                  ("reverseSurfaceIfPathReversed", "rsp"), ("degreeAlongLength", "dl")):
        f.get(*flags)
    f.done()
    obs = _objects(args, 'CURVE')
    prof = _crv(obs[0])
    if abs(rot) > 1e-9 or abs(scl - 1.0) > 1e-9:
        raise RuntimeError("extrude: -rotation / -scale are not supported")
    if et == 0 or len(obs) < 2:
        s = sm.extrude_distance(prof, _from_maya_dir(d) if d is not None else None, length * _k())
    elif et == 1:
        s = sm.extrude_flat(prof, _crv(obs[1]))
    else:
        pivot = tuple(obs[0].matrix_world.translation)
        s = sm.extrude_tube(prof, _crv(obs[1]), pivot=pivot, at_path=fpt, component_pivot=ucp)
    ob = _new_surface("extrudedSurface", s, name)
    return [ob.name] + ([_node("extrude")] if ch else [])


def planarSrf(*args, **kwargs):
    """``planarSrf curve -d 3``: Surfaces > Planar: a planar degree-``d`` single-span surface over the curves' bounding
    rectangle in their plane (Maya's trimmed planar surface without the trim). Returns [planarTrimmedSurfaceN,
    planarTrimSurfaceN]."""
    _object_mode()
    sm = _ops()[3]
    f = _Flags("planarSrf", kwargs)
    ch, name = _common(f)
    degree = int(f.get("degree", "d", 3))
    f.get("keepOutside", "ko")
    f.done()
    pts = []
    for ob in _objects(args, 'CURVE'):
        c = _curve(ob)
        lo, hi = _domain(c)
        pts += [Vector(_eval(c, lo + (hi - lo) * i / 64)) for i in range(65)]
    n = Vector(sm.newell([tuple(p) for p in pts]) or (0.0, 0.0, 1.0))
    # in-plane axes: the two Maya world axes nearest the plane, both positive; U = the later one (Maya: a planar
    # square in XZ runs U along Z, V along X)
    ax = [Vector(_from_maya_dir(a)) for a in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    two = sorted(sorted(range(3), key=lambda i: abs(ax[i].dot(n)))[:2])
    eu = (ax[two[1]] - n * ax[two[1]].dot(n)).normalized()
    ev = ax[two[0]] - n * ax[two[0]].dot(n) - eu * ax[two[0]].dot(eu)
    ev.normalize()
    us = [p.dot(eu) for p in pts]
    vs = [p.dot(ev) for p in pts]
    w0 = n * pts[0].dot(n)
    def corner(a, b):
        return w0 + eu * a + ev * b
    d = max(1, degree)
    rows = [[tuple(corner(min(us) + (max(us) - min(us)) * i / d, min(vs) + (max(vs) - min(vs)) * j / d))
             for j in range(d + 1)] for i in range(d + 1)]
    knots = [0.0] * d + [1.0] * d
    s = sm.Surf(rows, knots, knots, d, d)
    ob = _new_surface("planarTrimmedSurface", s, name)
    return [ob.name] + ([_node("planarTrimSurface")] if ch else [])


def singleProfileBirailSurface(*args, **kwargs):
    """``singleProfileBirailSurface profile rail1 rail2 -tm 1 -tp1 1``: Surfaces > Birail > Birail 1 (the kit's
    rule: U = rails, V = profile). Returns [singleProfileBirailSurfaceN, spBirailSrfN]."""
    _object_mode()
    sm = _ops()[3]
    f = _Flags("singleProfileBirailSurface", kwargs)
    ch, name = _common(f)
    tm = int(f.get("transformMode", "tm", 0))
    f.get("tangentContinuityProfile1", "tp1")
    f.done()
    obs = _objects(args, 'CURVE')
    if len(obs) != 3:
        raise RuntimeError("singleProfileBirailSurface: give a profile and two rails")
    s = sm.birail1(_crv(obs[0]), _crv(obs[1]), _crv(obs[2]), proportional=tm != 0)
    ob = _new_surface("singleProfileBirailSurface", s, name)
    return [ob.name] + ([_node("spBirailSrf")] if ch else [])


def doubleProfileBirailSurface(*args, **kwargs):
    """``doubleProfileBirailSurface p1 p2 rail1 rail2 -bl 0.5``: Surfaces > Birail > Birail 2: each profile swept by
    the rails (Birail 1), the two sweeps blended linearly along the rails (``-blendFactor`` shifts the blend).
    Returns [dpsBirailSurfaceN, dpBirailSrfN]."""
    _object_mode()
    sm = _ops()[3]
    f = _Flags("doubleProfileBirailSurface", kwargs)
    ch, name = _common(f)
    tm = int(f.get("transformMode", "tm", 0))
    bl = float(f.get("blendFactor", "bl", 0.5))
    for flags in (("tangentContinuityProfile1", "tp1"), ("tangentContinuityProfile2", "tp2")):
        f.get(*flags)
    f.done()
    obs = _objects(args, 'CURVE')
    if len(obs) != 4:
        raise RuntimeError("doubleProfileBirailSurface: give two profiles and two rails")
    p1, p2, r1, r2 = (_crv(o) for o in obs)
    s1 = sm.birail1(p1, r1, r2, proportional=tm != 0)
    s2 = sm.birail1(p2, r1, r2, proportional=tm != 0)
    if len(s1.cvs) != len(s2.cvs) or len(s1.cvs[0]) != len(s2.cvs[0]):
        raise RuntimeError("doubleProfileBirailSurface: the profiles need the same CV count")
    gu = sm.greville(s1.knots_u, s1.degree_u, len(s1.cvs))
    a, b = gu[0], gu[-1]
    rows = []
    for i, row in enumerate(s1.cvs):
        t = (gu[i] - a) / (b - a) if b > a else 0.0
        t = _blend(t, bl)
        rows.append([tuple(Vector(p) * (1 - t) + Vector(q) * t) for p, q in zip(row, s2.cvs[i])])
    s = sm.Surf(rows, s1.knots_u, s1.knots_v, s1.degree_u, s1.degree_v)
    ob = _new_surface("dpsBirailSurface", s, name)
    return [ob.name] + ([_node("dpBirailSrf")] if ch else [])


def _blend(t, bl):
    if abs(bl - 0.5) < 1e-9:
        return t
    g = math.log(0.5) / math.log(max(1e-6, min(1 - 1e-6, bl)))
    return t ** (1.0 / g)


def boundary(*args, **kwargs):
    """``boundary c1 c2 c3 c4 -order 1``: Surfaces > Boundary (Coons blend of the curves as given; the u = 0 side
    is the fourth curve as it runs). Returns [boundarySurfaceN, boundaryN]."""
    _object_mode()
    sm = _ops()[3]
    f = _Flags("boundary", kwargs)
    ch, name = _common(f)
    for flags in (("order", "or"), ("endPoint", "ep"), ("endPointTolerance", "ept")):
        f.get(*flags)
    f.done()
    cs = [_crv(o) for o in _objects(args, 'CURVE')]
    if len(cs) == 4:
        cs[3] = sm._reverse_curve(cs[3])
    s = sm.boundary(cs)
    ob = _new_surface("boundarySurface", s, name)
    return [ob.name] + ([_node("boundary")] if ch else [])


def squareSurface(*args, **kwargs):
    """``squareSurface c1 c2 c3 c4``: Surfaces > Square (Coons blend, U at 0..1). Returns [squareSurfaceN,
    squareSrfN]."""
    _object_mode()
    sm = _ops()[3]
    f = _Flags("squareSurface", kwargs)
    ch, name = _common(f)
    for flags in (("continuityType1", "ct1"), ("continuityType2", "ct2"), ("continuityType3", "ct3"),
                  ("continuityType4", "ct4"), ("curveFitCheckpoints", "cfc"), ("endPointTolerance", "ept"),
                  ("rebuildCurve1", "rc1"), ("rebuildCurve2", "rc2"), ("rebuildCurve3", "rc3"),
                  ("rebuildCurve4", "rc4")):
        f.get(*flags)
    f.done()
    cs = [_crv(o) for o in _objects(args, 'CURVE')]
    s = sm.boundary(cs, square=True)
    ob = _new_surface("squareSurface", s, name)
    return [ob.name] + ([_node("squareSrf")] if ch else [])


# --- surface edits ----------------------------------------------------------------------------------------------

def _periodic_rebuild(line, knots, degree, spans, new_degree):
    """A periodic CV line re-fitted as a periodic uniform curve of ``spans`` spans (range 0..1): interpolation at
    the new CVs' Greville parameters (mapped linearly from the old period)."""
    cm = _ops()[2]
    d = new_degree
    a, b = knots[degree - 1], knots[len(knots) - degree]
    h = 1.0 / spans
    new_knots = [(i - d + 1) * h for i in range(spans + 2 * d - 1)]
    U = cm.full(new_knots)
    n = spans + d
    rows, rhs = [], []
    for j in range(spans):
        g = sum(U[j + 1:j + d + 1]) / d
        g = g % 1.0
        row = cm._row(U, d, n, g if g >= 0 else g + 1.0, 0)
        folded = [0.0] * spans
        for i, w in enumerate(row):
            folded[i % spans] += w
        rows.append(folded)
        rhs.append(cm.evaluate(line, knots, degree, a + (b - a) * g))
    sol = cm.solve(rows, rhs)
    return list(sol) + list(sol[:d]), new_knots


def rebuildSurface(*args, **kwargs):
    """``rebuildSurface -su 4 -sv 4 -du 3 -dv 3 -kr 0 -dir 2``: Surfaces > Rebuild, uniform: an open direction is
    Maya's control-point least squares (curves_math_fit.rebuild_lines; with -dir 2 V first, then U with the V-boundary
    lines keeping the corners); a periodic direction stays periodic (the kit's fit at the new Greville points, not
    Maya's yet). ``-dir`` 0 U, 1 V, 2 both."""
    sm = _ops()[3]
    f = _Flags("rebuildSurface", kwargs)
    ch, _name = _common(f)
    rpo = _rpo(f, False)
    rt = int(f.get("rebuildType", "rt", 0))
    su, sv = int(f.get("spansU", "su", 4)), int(f.get("spansV", "sv", 4))
    du, dv = int(f.get("degreeU", "du", 3)), int(f.get("degreeV", "dv", 3))
    kr = int(f.get("keepRange", "kr", 1))
    direction = int(f.get("direction", "dir", 2))
    for flags in (("keepControlPoints", "kcp"), ("keepCorners", "kc"), ("endKnots", "end"), ("fitRebuild", "fr"),
                  ("tolerance", "tol"), ("matchKnots", "mk")):
        f.get(*flags)
    f.done()
    if rt != 0:
        raise RuntimeError("rebuildSurface: only -rebuildType 0 (Uniform) is supported")
    out = []
    for ob in _objects(args, 'SURFACE'):
        s = _surf(ob)
        old = (s.domain_u(), s.domain_v())
        orig = s
        # Maya: V first, then U (with both, the U lines on the V boundaries keep the original corners)
        for dname, spans, deg, on in (("V", sv, dv, direction in (1, 2)), ("U", su, du, direction in (0, 2))):
            if not on:
                continue
            w, back = sm._along(s, dname)
            if w.periodic_u and deg == w.degree_u:
                lines, knots = [], None
                for line in w.lines_u():
                    cvs, knots = _periodic_rebuild(line, w.knots_u, w.degree_u, max(1, spans), deg)
                    lines.append(cvs)
                w = sm._from_lines_u(lines, knots, w, degree_u=deg, periodic_u=True)
            else:
                ends = None
                if dname == "U" and direction == 2 and not orig.periodic_v and not w.periodic_u:
                    c = orig.cvs
                    ends = {0: (c[0][0], c[-1][0]), len(w.cvs[0]) - 1: (c[0][-1], c[-1][-1])}
                w = _rebuild_u(sm, w, max(1, spans), deg, ends)
            s = back(w)
        s = _surf_range(sm, s, kr, old)
        target = ob if rpo else _copy_object(ob, f"{ob.name}rebuiltSurface")
        no_history = ob.data.get("allset_history") is None
        _set_surface(target, s)
        out.append(target)
        if rpo and not ch and no_history:
            target.select_set(False)    # Maya: a history-free surface rebuilt in place leaves the selection (3306)
    return [o.name for o in out] + ([_node("rebuildSurface")] if ch and not rpo else [])


def _rebuild_u(sm, w, spans, deg, ends=None):
    """U of ``w`` rebuilt uniform: Maya's control-point least squares in the common spline space (curves_math_fit
    .rebuild_lines); a periodic U is opened first (the kit's rule; Maya's periodic fit is not matched yet)."""
    from ..operators.curves_math_fit import rebuild_lines
    if w.periodic_u:
        w = sm.open_periodic(w, "U")
    a, b = w.knots_u[w.degree_u - 1], w.knots_u[len(w.knots_u) - w.degree_u]
    k01 = [(k - a) / (b - a) for k in w.knots_u]
    lines, knots = rebuild_lines(w.lines_u(), k01, w.degree_u, spans, deg, ends)
    return sm._from_lines_u(lines, knots, w, degree_u=deg, periodic_u=False)


def _surf_range(sm, s, kr, old):
    def mapped(knots, deg, rng):
        a0, b0 = knots[deg - 1], knots[len(knots) - deg]
        if kr == 1:
            a, b = rng
        elif kr == 2:
            a, b = 0.0, float(len({round(k, 9) for k in knots[deg - 1:len(knots) - deg + 1]}) - 1)
        else:
            return knots
        f = (b - a) / (b0 - a0) if b0 > a0 else 1.0
        return [a + (k - a0) * f for k in knots]
    return sm.Surf(s.cvs, mapped(s.knots_u, s.degree_u, old[0]), mapped(s.knots_v, s.degree_v, old[1]),
                   s.degree_u, s.degree_v, s.periodic_u, s.periodic_v)


def reverseSurface(*args, **kwargs):
    """``reverseSurface -d 0|1|2|3``: Surfaces > Reverse Direction: 0 U, 1 V, 2 both, 3 swap U and V."""
    sm = _ops()[3]
    f = _Flags("reverseSurface", kwargs)
    ch, _name = _common(f)
    rpo = _rpo(f, False)
    d = int(f.get("direction", "d", 0))
    f.done()
    mode = {0: "U", 1: "V", 2: "BOTH", 3: "SWAP"}.get(d, "U")
    out = []
    for ob in _objects(args, 'SURFACE'):
        s = sm.reverse(_surf(ob), mode)
        target = ob if rpo else _copy_object(ob, f"{ob.name}reversedSurface")
        _set_surface(target, s)
        out.append(target)
    return [o.name for o in out] + ([_node("reverseSurface")] if ch and not rpo else [])


def insertKnotSurface(*args, **kwargs):
    """``insertKnotSurface srf.u[0.25] [srf.v[..]] -nk 1 -add 1 [-ib 1] [-d 0|1 -p t]``: Surfaces > Insert Isoparms."""
    smaya, sm = _ops()[1], _ops()[3]
    f = _Flags("insertKnotSurface", kwargs)
    ch, _name = _common(f)
    rpo = _rpo(f, False)
    nk = int(f.get("numberOfKnots", "nk", 1))
    add = bool(f.get("addKnots", "add", True))
    ib = bool(f.get("insertBetween", "ib", False))
    direction = int(f.get("direction", "d", 1))
    plist = f.get("parameter", "p")
    f.done()
    items = _items(args)
    out = []
    for ob in [o for i, (o, *_r) in enumerate(items) if o not in [x[0] for x in items[:i]]]:
        s = _surf(ob)
        picks = {"U": [], "V": []}
        for o, kind, a, _b in items:
            if o == ob and kind in ("u", "v"):
                picks[kind.upper()].append(float(a))
        if plist is not None:
            picks["U" if direction == 0 else "V"] += [float(x) for x in _flatten([plist])]
        for dname, ts in picks.items():
            if not ts:
                continue
            if ib:
                for t in smaya.between_params(ts, nk):
                    s = sm.insert_knot(s, dname, t, 1)
            else:
                for t in ts:
                    times = smaya.insert_times(s, dname, t, nk, add)
                    if times:
                        s = sm.insert_knot(s, dname, t, times)
        target = ob if rpo else _copy_object(ob, f"{ob.name}insertedSurface")
        _set_surface(target, s)
        out.append(target)
    return [o.name for o in out] + ([_node("insertKnotSurface")] if ch and not rpo else [])


# --- pointOnSurface ---------------------------------------------------------------------------------------------------

def surface_info(s, u, v):
    """Point and first partial derivatives of Surf ``s`` at (u, v) (world Blender vectors)."""
    sm = _ops()[3]
    nu, nv = s.num_cvs
    out = []
    for du, dv in ((0, 0), (1, 0), (0, 1)):
        ru = sm._basis_row(s.knots_u, s.degree_u, nu, u, du)
        rv = sm._basis_row(s.knots_v, s.degree_v, nv, v, dv)
        p = Vector((0.0, 0.0, 0.0))
        for i, wu in enumerate(ru):
            if wu:
                for j, wv in enumerate(rv):
                    if wv:
                        p += Vector(s.cvs[i][j]) * (wu * wv)
        out.append(p)
    p, tu, tv = out
    n = tu.cross(tv)
    return {"position": p, "tangentU": tu, "tangentV": tv, "normal": n,
            "normalizedNormal": n.normalized() if n.length > 1e-12 else n,
            "normalizedTangentU": tu.normalized() if tu.length > 1e-12 else tu,
            "normalizedTangentV": tv.normalized() if tv.length > 1e-12 else tv}


def pointOnSurface(*args, **kwargs):
    """``pointOnSurface srf -u 0.3 -v 0.6 -p | -nn | -nr | -ntu | -ntv | -tu | -tv`` (``-top 1``: fractions of the
    parameter ranges): world-space numbers in Maya axes."""
    f = _Flags("pointOnSurface", kwargs)
    ch = bool(f.get("constructionHistory", "ch", False))
    u = float(f.get("parameterU", "u", 0.0))
    v = float(f.get("parameterV", "v", 0.0))
    top = bool(f.get("turnOnPercentage", "top", False))
    want = "position"
    for long, short in (("position", "p"), ("normal", "nr"), ("normalizedNormal", "nn"), ("tangentU", "tu"),
                        ("tangentV", "tv"), ("normalizedTangentU", "ntu"), ("normalizedTangentV", "ntv")):
        if f.get(long, short, False):
            want = long
    f.done()
    ob = _objects(args, 'SURFACE')[0]
    if ch:
        return _node("pointOnSurfaceInfo", {"surface": ob.name, "u": u, "v": v, "top": top})
    s = _surf(ob)
    if top:
        (a, b), (c, d) = s.domain_u(), s.domain_v()
        u, v = a + (b - a) * u, c + (d - c) * v
    info = surface_info(s, u, v)
    if want == "position" or want in ("tangentU", "tangentV", "normal"):
        return list(_to_maya_pt(info[want]))
    return list(_to_maya_dir(info[want], scale=False))


# --- getAttr / nodeType / pointPosition / move ------------------------------------------------------------------

def _curve_attr(ob, name):
    if ob.type != 'CURVE' or not ob.data.splines or ob.data.splines[0].type == 'BEZIER' and \
            _ops()[0].KEY not in ob.data and BEZIER_PROP not in ob.data:
        return None
    c = _ops()[0].maya_curve(ob)
    if name in ("spans", "sp"):
        return len(c.cvs) - c.degree
    if name in ("degree", "d"):
        return c.degree
    if name in ("form", "f"):
        return 2 if c.periodic else 1 if getattr(c, "closed", False) else 0
    if name in ("minMaxValue", "mmv"):
        return [tuple(_domain(c))]
    if name in ("minValue", "min"):
        return _domain(c)[0]
    if name in ("maxValue", "max"):
        return _domain(c)[1]
    m = re.fullmatch(r"(?:cv|controlPoints)\[(\*|\d+)(?::(\d+))?\]", name)
    if m:
        n = len(c.cvs) - (c.degree if c.periodic else 0)
        ids = range(n) if m.group(1) == "*" else range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1)
        out = [tuple(_to_maya_pt(c.cvs[i])) for i in ids]
        return out if m.group(1) == "*" or m.group(2) else [out[0]]
    return None


def _surface_attr(ob, name):
    if ob.type != 'SURFACE' or not ob.data.splines:
        return None
    s = _ops()[1].read_surface(ob)
    nu, nv = s.num_cvs
    form = []
    for per, first, last in ((s.periodic_u, s.cvs[0], s.cvs[-1]),
                             (s.periodic_v, [r[0] for r in s.cvs], [r[-1] for r in s.cvs])):
        form.append(2 if per else 1 if all((Vector(p) - Vector(q)).length < 1e-6 for p, q in zip(first, last)) else 0)
    values = {"spansUV": [(nu - s.degree_u, nv - s.degree_v)], "spansU": nu - s.degree_u, "spansV": nv - s.degree_v,
              "degreeUV": [(s.degree_u, s.degree_v)], "degreeU": s.degree_u, "degreeV": s.degree_v,
              "formU": form[0], "formV": form[1], "minMaxRangeU": [tuple(s.domain_u())],
              "minMaxRangeV": [tuple(s.domain_v())], "mmu": [tuple(s.domain_u())], "mmv": [tuple(s.domain_v())],
              "su": nu - s.degree_u, "sv": nv - s.degree_v, "du": s.degree_u, "dv": s.degree_v,
              "fu": form[0], "fv": form[1]}
    if name in values:
        return values[name]
    m = re.fullmatch(r"(?:cv|controlPoints)\[(\d+)\]\[(\d+)\]", name)
    if m:
        local = _ops()[1]._transform(s, ob.matrix_world.inverted())
        return [tuple(_to_maya_pt(local.cvs[int(m.group(1))][int(m.group(2))]))]
    return None


def _info_attr(node, rec, attr):
    if rec["type"] == "pointOnCurveInfo":
        ob = bpy.data.objects.get(rec["curve"])
        if ob is None:
            raise RuntimeError(f"{node}: its curve is gone")
        if attr in ("parameter", "pr"):
            return rec["parameter"]
        if attr in ("turnOnPercentage", "top"):
            return bool(rec["top"])
        c = _curve(ob)
        info = curve_info(c, _param_at(c, rec["parameter"], rec["top"]))
        key = {"p": "position", "t": "tangent", "nt": "normalizedTangent", "n": "normal",
               "nn": "normalizedNormal", "c": "curvature", "cr": "curvatureRadius"}.get(attr, attr)
        if key in ("position", "tangent", "normal", "normalizedTangent", "normalizedNormal", "curvatureCenter"):
            return [tuple(_maya_info(info, key))]
        if key in ("curvature", "curvatureRadius"):
            return _maya_info(info, key)
    if rec["type"] == "curveInfo" and attr in ("arcLength", "al"):
        return curve_length(_curve(bpy.data.objects[rec["curve"]])) / _k()
    raise ValueError(f"No attribute '{attr}' on {node}")


def getAttr(attr, **kwargs):
    text = _cos(str(attr))
    node, _dot, name = text.partition(".")
    nodes = _nodes()
    if name and node in nodes:
        return _info_attr(node, nodes[node], name)
    if name and not kwargs.get("type", kwargs.get("typ")):
        try:
            ob = _shim._object(node)
        except (ValueError, RuntimeError):
            ob = None
        if ob is not None and name not in ob.keys():
            v = _curve_attr(ob, name) if ob.type == 'CURVE' else _surface_attr(ob, name) \
                if ob.type == 'SURFACE' else None
            if v is not None:
                return v
    return _ORIG["getAttr"](text, **kwargs)


def nodeType(*args, **kwargs):
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs:
        n = str(names[0]).split(".")[0].rsplit("|", 1)[-1]
        nodes = _nodes()
        if n in nodes:
            return nodes[n]["type"]
        data = bpy.data.curves.get(n)
        if data is not None and data.get(BEZIER_PROP) and bpy.data.objects.get(n) is None:
            return "bezierCurve"
    return _ORIG["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    if str(name).split(".")[0] in _nodes():
        return True
    return _ORIG["objExists"](name, **kwargs)


def _cv_targets(names):
    """[(object, [(i, j or None)])] for .cv[...] components of curves / surfaces, or None if any name isn't one."""
    out = {}
    for n in _flatten(names):
        m = _COMP.match(str(n).rsplit("|", 1)[-1])
        if not m or m.group("kind") not in ("cv", "controlPoints"):
            return None
        ob = bpy.data.objects.get(m.group("ob")) or next(
            (o for o in bpy.data.objects if _shim.shape_of(o) == m.group("ob")), None)
        if ob is None or ob.type not in ('CURVE', 'SURFACE'):
            return None

        def rng(t, count):
            if t in ("*", ""):
                return range(count)
            a, _c, b = t.partition(":")
            return range(int(a), int(b or a) + 1)
        if ob.type == 'CURVE':
            c = _curve(ob)
            ids = [(i, None) for i in rng(m.group("a"), len(c.cvs) - (c.degree if c.periodic else 0))]
        else:
            s = _surf(ob)
            nu = len(s.cvs) - (s.degree_u if s.periodic_u else 0)
            nv = len(s.cvs[0]) - (s.degree_v if s.periodic_v else 0)
            ids = [(i, j) for i in rng(m.group("a"), nu) for j in rng(m.group("b") or "*", nv)]
        out.setdefault(ob, []).extend(ids)
    return list(out.items())


def _move_cvs(targets, delta_fn):
    for ob, ids in targets:
        if ob.type == 'CURVE':
            c = _curve(ob)
            cvs = list(c.cvs)
            n = len(cvs) - (c.degree if c.periodic else 0)
            for i, _j in set(ids):
                cvs[i] = tuple(delta_fn(Vector(cvs[i])))
            if c.periodic:
                cvs[n:] = cvs[:c.degree]
            _set_curve(ob, _mc(cvs, c.knots, c.degree, c.weights, c.periodic))
        else:
            sm = _ops()[3]
            s = _surf(ob)
            cvs = [list(r) for r in s.cvs]
            nu, nv = len(cvs) - (s.degree_u if s.periodic_u else 0), len(cvs[0]) - (s.degree_v if s.periodic_v else 0)
            for i, j in set(ids):
                cvs[i][j] = tuple(delta_fn(Vector(cvs[i][j])))
            if s.periodic_v:
                cvs = [r[:nv] + r[:s.degree_v] for r in cvs]
            if s.periodic_u:
                cvs = cvs[:nu] + cvs[:s.degree_u]
            _set_surface(ob, sm.Surf(cvs, s.knots_u, s.knots_v, s.degree_u, s.degree_v, s.periodic_u, s.periodic_v))


def move(*args, **kwargs):
    values = [a for a in args if isinstance(a, (int, float))]
    names = [a for a in args if not isinstance(a, (int, float))]
    targets = _cv_targets(names) if names else None
    if not targets:
        return _ORIG["move"](*args, **kwargs)
    f = _Flags("move", kwargs)
    rel = f.get("relative", "r", False)
    f.get("absolute", "a")
    f.get("worldSpace", "ws")
    f.get("objectSpace", "os")
    f.done()
    v = Vector(_from_maya_pt(values[:3] + [0.0] * (3 - len(values[:3]))))
    _move_cvs(targets, (lambda p: p + v) if rel else (lambda p: v.copy()))
    _shim._view_layer()
    return None


def pointPosition(*args, **kwargs):
    names = list(_flatten(args))
    targets = _cv_targets(names[:1]) if names else None
    if not targets:
        return _ORIG["pointPosition"](*args, **kwargs)
    f = _Flags("pointPosition", kwargs)
    f.get("world", "w")
    local = f.get("local", "l", False)
    f.done()
    ob, ids = targets[0]
    i, j = ids[0]
    if ob.type == 'CURVE':
        p = Vector(_curve(ob).cvs[i])
    else:
        p = Vector(_surf(ob).cvs[i][j])
    if local:
        p = ob.matrix_world.inverted() @ p
    return list(_to_maya_pt(p))


def curve(*args, **kwargs):
    if kwargs.get("bezier") or kwargs.get("bez"):
        kw = dict(kwargs)
        kw.pop("bezier", None)
        kw.pop("bez", None)
        f = _Flags("curve", kw)
        pts = f.get("point", "p")
        f.get("degree", "d")
        f.get("knot", "k")
        name = f.get("name", "n")
        f.get("worldSpace", "ws")
        f.get("objectSpace", "os")
        f.done()
        return _bezier_curve(pts or [], name)
    return _ORIG["curve"](*args, **kwargs)


def _extend_shim():
    for fn in (getAttr, nodeType, objExists, move, pointPosition, curve):
        old = getattr(_shim, fn.__name__)
        _ORIG[fn.__name__] = old
        fn.__wrapped__ = old
        setattr(_shim, fn.__name__, fn)


__all__ = ["rebuildCurve", "reverseCurve", "offsetCurve", "filletCurve", "attachCurve", "detachCurve", "smoothCurve",
           "closeCurve", "extendCurve", "insertKnotCurve", "curveOnSurface", "bezierCurveToNurbs", "arclen",
           "pointOnCurve", "loft", "revolve", "extrude", "planarSrf", "singleProfileBirailSurface",
           "doubleProfileBirailSurface", "boundary", "squareSurface", "rebuildSurface", "reverseSurface",
           "insertKnotSurface", "pointOnSurface"]
