# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Maya's Surfaces menu editing tools and curves on surfaces (parity round 9), on the kit's
NURBS maths (``operators/surfaces_math_tools``; surfaces read / written through ``surfaces_maya``).

- ``extendSurface`` (``-ed`` 0 U / 1 V / 2 both, ``-es`` 0 end / 1 start / 2 both, ``-d``, ``-et`` 1 extrapolate),
  ``offsetSurface -d`` (surface1 / offsetNurbsSurfaceN), ``bevel`` (beveledSurfaceN: front bevel, extrusion, back
  bevel), ``alignSurface srf.u[t] srf.v[t]`` (positional continuity: ``-pct`` 1 moves the first surface, 2 the
  second, 3 both halfway), ``globalStitch`` (new <name>globalStitchedSurfaceN copies, edges within ``-ms`` met
  halfway), ``stitchSurfacePoints srf.cv[i][j] ...`` (the CVs met at their average), ``circularFillet`` (two planar
  surfaces: circularFilletSurfaceN group > _1), ``freeFormFillet srf.u[t] srf.u[t]`` (freeformFilletSurfaceN).
- Curves on surfaces: ``intersect`` (intersectionCurveN group under the first surface; under both without ``-fs``),
  ``projectCurve`` (projectionCurveN group; ``-d`` direction or ``-un`` surface normal), ``offsetCurveOnSurface``
  (offsetNurbsCosN), ``extendCurve -cos 1``, ``projectTangent``, ``trim`` / ``untrim`` (the kit draws surfaces
  untrimmed: ``trim`` records the trim and renames the shape <name>trimmedSurfaceShapeN like Maya, ``untrim``
  drops it). Maya keeps a curve on surface under the surface *shape* (``srfShape->curve1``); the kit's is a 3D curve
  parented to the surface object and tagged ``COS_PROP``, its CVs the surface points of the UV CVs. ``ls`` names
  such a curve's shape ``<surface shape>->`` like Maya; ``curveOnSurface`` tags its curve.

Loaded by cmds_shim.py (``__all__`` are new commands or wrappers of the ones registered before, ``_extend_shim``)."""

import json

import bpy

from . import cmds_shim as _shim
from . import cmds_curve_ops as _cops
from .cmds_shim import _Flags, _flatten

COS_PROP = "allset_cos_surface"      # object ID prop: name of the surface a curve-on-surface (or its group) lies on
TRIM_PROP = "allset_trim"            # surface object ID prop: the recorded trim (JSON)
GROUP_PROP = "allset_var_group"      # group object ID prop: Maya's node type (curveVarGroup / surfaceVarGroup)
_BASE = {}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in ("ls", "nodeType", "extendCurve", "curveOnSurface"):
        _BASE.setdefault(name, getattr(_shim, name))


def _tools():
    from ..operators import surfaces_math_tools
    return surfaces_math_tools


def _surf(ob):
    return _cops._surf(ob)


def _set_surface(ob, s):
    _cops._set_surface(ob, s)


def _common(f):
    ch, name = _cops._common(f)
    return ch, name


def _pop(f, *pairs):
    for pair in pairs:
        f.get(*pair)


def _unique_data(name):
    if name not in bpy.data.curves:
        return name
    from ..operators import naming
    base = naming.base_name(name)
    n = 1
    while f"{base}{n}" in bpy.data.curves:
        n += 1
    return f"{base}{n}"


def _number(base, taken):
    n = 1
    while f"{base}{n}" in taken:
        n += 1
    return n


def _isoparm_item(item):
    """(object, "U" / "V", t) of ``srf.u[t]`` / ``srf.v[t]``."""
    ob, kind, a, _b = item
    if kind not in ("u", "v") or ob.type != 'SURFACE':
        raise RuntimeError(f"{ob.name}: give a surface isoparm (srf.u[t] / srf.v[t])")
    return ob, kind.upper(), float(a)


def _shape(ob):
    return _shim.shape_of(ob) or ob.name


# --- curves on surfaces ----------------------------------------------------------------------------------------

def _cos_group(base, srf):
    """An empty transform ``base``N under ``srf`` (Maya: under the surface shape), tagged as on ``srf``."""
    from .cmds_nurbs_ops import _group
    n = _number(base, {o.name for o in bpy.data.objects})
    grp = _group(f"{base}{n}")
    grp.parent = srf
    grp.matrix_parent_inverse = srf.matrix_world.inverted()
    grp[COS_PROP] = srf.name
    grp[GROUP_PROP] = "curveVarGroup"
    return grp


def _cos_curve(srf, parent, name, shape, cvs, knots, degree, closed=False):
    """A curve on ``srf`` (world CVs) named ``name`` / ``shape``, parented to ``parent`` (the surface or a group)."""
    ob = _cops._new_curve("curve", _cops._mc(cvs, knots, degree), closed=closed)
    ob.name = _shim.unique_name(name, exclude=ob)
    ob.data.name = _unique_data(shape)
    ob.parent = parent
    ob.matrix_parent_inverse = parent.matrix_world.inverted()
    ob[COS_PROP] = srf.name
    return ob


def _cos_surface(ob):
    """The surface object a curve on surface lies on (its tag, else a surface parent), or None."""
    name = ob.get(COS_PROP) if hasattr(ob, "get") else None
    srf = bpy.data.objects.get(name) if isinstance(name, str) else None
    if srf is None and ob.parent is not None and ob.parent.type == 'SURFACE':
        srf = ob.parent
    return srf


def ls(*args, **kwargs):
    """``ls``: the shape of a curve on surface is listed as Maya's ``<surface shape>-><curve shape>``."""
    out = _BASE["ls"](*args, **kwargs)
    if not isinstance(out, list) or not out:
        return out
    shapes = {}
    for ob in bpy.data.objects:
        if ob.type == 'CURVE' and ob.get(COS_PROP) and ob.data is not None:
            srf = _cos_surface(ob)
            if srf is not None:
                shapes[ob.data.name] = f"{_shape(srf)}->{ob.data.name}"
    if not shapes:
        return out
    return [shapes.get(n, n) if isinstance(n, str) else n for n in out]


def nodeType(*args, **kwargs):
    """``nodeType``: a curve-on-surface group is a curveVarGroup, a fillet group a surfaceVarGroup."""
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs:
        ob = bpy.data.objects.get(str(names[0]).rsplit("->", 1)[-1].rsplit("|", 1)[-1])
        if ob is not None and isinstance(ob.get(GROUP_PROP), str):
            return ob[GROUP_PROP]
    return _BASE["nodeType"](*args, **kwargs)


def curveOnSurface(*args, **kwargs):
    """``curveOnSurface`` (cmds_curve_ops) with its curve tagged as a curve on the surface."""
    out = _BASE["curveOnSurface"](*args, **kwargs)
    if isinstance(out, str) and "->" in out:
        srf_name, crv = out.split("->", 1)
        ob, srf = bpy.data.objects.get(crv), bpy.data.objects.get(srf_name)
        if ob is not None and srf is not None:
            ob[COS_PROP] = srf.name
    return out


def intersect(*args, **kwargs):
    """``intersect srfA srfB [-fs 1]``: Surfaces > Intersect: the intersection curves as curves on the first surface
    (``-fs 1``) or on both: an intersectionCurveN group under each surface holding intersectionCurveN_1 ... (shapes
    intersectionCurveN_Shape1 ...), each curve running along n_b x n_a. Exact when the intersection is an isoparm of
    either surface (its Bezier spans, Maya's result); otherwise one surface must be planar (sampled crossing points
    fitted). Returns ['srfA->intersectionCurveN', ..., intersectSurfaceN]."""
    t = _tools()
    f = _Flags("intersect", kwargs)
    ch, _name = _common(f)
    fs = bool(f.get("firstSurface", "fs", False))
    _pop(f, ("curveOnSurface", "cos"))
    f.done()
    obs = _cops._objects(args, 'SURFACE')
    if len(obs) < 2:
        raise RuntimeError("intersect: select two NURBS surfaces")
    a, b = obs[0], obs[1]
    sa, sb = _surf(a), _surf(b)
    curves = t.isoparm_intersections(sa, sb)
    if not curves:
        try:
            curves = t.plane_intersections(sa, sb)
        except ValueError as e:
            raise RuntimeError(f"intersect: {e}")
    if not curves:
        raise RuntimeError("intersect: the surfaces don't intersect")
    curves = [t.orient_intersection(c, sa, sb) for c in curves]
    out, groups = [], []
    for srf, s in ((a, sa), (b, sb))[:1 if fs else 2]:
        made = []
        for c in curves:
            cvs, knots, closed = t.curve_on(s, c)
            u, v = t.closest_uv(s, cvs[len(cvs) // 2])
            made.append(((round(v, 6), round(u, 6)), cvs, knots, c.degree, closed))
        made.sort(key=lambda m: m[0])
        grp = _cos_group("intersectionCurve", srf)
        for k, (_key, cvs, knots, deg, closed) in enumerate(made, 1):
            _cos_curve(srf, grp, f"{grp.name}_{k}", f"{grp.name}_Shape{k}", cvs, knots, deg, closed)
        groups.append(grp)
        out.append(f"{srf.name}->{grp.name}")
    _cops._select(groups)
    return out + ([_cops._node("intersectSurface")] if ch else [])


def projectCurve(*args, **kwargs):
    """``projectCurve crv srf -d x y z [-un 1]``: Surfaces > Project Curve on Surface: the curve's Bezier spans with
    every CV projected along the direction (``-un 1``: to the closest point, the surface normal) — exact on a flat
    surface. A projectionCurveN group under the surface with projectionCurveN_1 (shape projectionCurveN_Shape1).
    Returns ['srf->projectionCurveN', projectCurveN]."""
    t = _tools()
    f = _Flags("projectCurve", kwargs)
    ch, _name = _common(f)
    d = f.get("direction", "d", (0.0, 0.0, 1.0))
    dx, dy, dz = f.get("directionX", "dx"), f.get("directionY", "dy"), f.get("directionZ", "dz")
    d = [float(x) if x is not None else float(y) for x, y in zip((dx, dy, dz), d)]
    un = bool(f.get("useNormal", "un", False))
    f.done()
    obs = _cops._objects(args)
    curves = [o for o in obs if o.type == 'CURVE']
    srfs = [o for o in obs if o.type == 'SURFACE']
    if not curves or not srfs:
        raise RuntimeError("projectCurve: give a curve and a NURBS surface")
    direction = None if un else _cops._from_maya_dir(d)
    out = []
    groups = []
    for srf in srfs:
        s = _surf(srf)
        grp = _cos_group("projectionCurve", srf)
        for k, cob in enumerate(curves, 1):
            c = _cops._crv(cob)
            cvs, knots, closed = t.project_curve(s, c, direction)
            _cos_curve(srf, grp, f"{grp.name}_{k}", f"{grp.name}_Shape{k}", cvs, knots, c.degree, closed)
        groups.append(grp)
        out.append(f"{srf.name}->{grp.name}")
    _cops._select(groups)
    return out + ([_cops._node("projectCurve")] if ch else [])


def offsetCurveOnSurface(*args, **kwargs):
    """``offsetCurveOnSurface srf->curve1 -d 0.3``: Curves > Offset > Offset Curve On Surface: a new curve on the
    surface offset in the surface (towards n x tangent), offsetNurbsCosN; the surface is selected. Returns [surface,
    offsetCosN]."""
    t = _tools()
    f = _Flags("offsetCurveOnSurface", kwargs)
    ch, _name = _common(f)
    dist = float(f.get("distance", "d", 1.0)) * _cops._k()
    _pop(f, ("connectBreaks", "cb"), ("cutLoop", "cl"), ("stitch", "st"), ("subdivisionDensity", "sd"),
         ("checkPoints", "cp"), ("replaceOriginal", "rpo"))
    f.done()
    out = []
    srf = None
    for cob in _cops._objects(args, 'CURVE'):
        srf = _cos_surface(cob)
        if srf is None:
            raise RuntimeError(f"offsetCurveOnSurface: {cob.name} is not a curve on surface")
        c = _cops._crv(cob)
        cvs = t.offset_on_surface(_surf(srf), c, dist)
        ob = _cops._new_curve("offsetNurbsCos", _cops._mc(cvs, c.knots, c.degree))
        ob.parent = srf
        ob.matrix_parent_inverse = srf.matrix_world.inverted()
        ob[COS_PROP] = srf.name
        out.append(srf.name)
    if srf is not None:
        _cops._select([srf])
    return out + ([_cops._node("offsetCos")] if ch else [])


def _extend_uv(c, dist, et, at_start, cm):
    """Extend Curve's linear extension of a cubic in UV space (``dist`` in UV units, no unit scaling): a Bezier span
    along the end tangent joined with ``curves_math.bezier_join``; other cases go through Extend Curve's rule."""
    if et != 0 or c.degree != 3 or c.weights:
        return _cops._extend(c, dist * _cops._k(), et, at_start, cm)
    lo, hi = _cops._domain(c)
    u = lo if at_start else hi
    p = cm.evaluate(c.cvs, c.knots, 3, u)
    t = _tools()._unit(cm.evaluate(c.cvs, c.knots, 3, u, None, deriv=1))
    if at_start:
        t = tuple(-x for x in t)
    pts = [tuple(p[k] + t[k] * dist * i / 3.0 for k in range(3)) for i in range(4)]
    if at_start:
        cvs, knots, w = cm.bezier_join((pts[::-1], [lo - dist] * 3 + [lo] * 3), (c.cvs, c.knots, None), 3)
    else:
        cvs, knots, w = cm.bezier_join((c.cvs, c.knots, None), (pts, [hi] * 3 + [hi + dist] * 3), 3)
    return _cops._mc(cvs, knots, 3, w)


def extendCurve(*args, **kwargs):
    """``extendCurve`` (cmds_curve_ops); ``-cos 1`` (Extend Curve On Surface) extends a curve on surface in place,
    in the surface's UV space: the UV curve gets Extend Curve's extension (``-d`` in UV units, the same blend join),
    its CVs clamped to the surface's domain (Maya 2027: the start of a curve near a corner lands on the corner).
    Returns ['srf->curve'] then."""
    if not (kwargs.get("curveOnSurface") or kwargs.get("cos")):
        kwargs = {k: v for k, v in kwargs.items() if k not in ("curveOnSurface", "cos")}
        return _BASE["extendCurve"](*args, **kwargs)
    t = _tools()
    f = _Flags("extendCurve", kwargs)
    _pop(f, ("curveOnSurface", "cos"))
    _common(f)
    dist = float(f.get("distance", "d", 1.0))
    et = int(f.get("extensionType", "et", 0))
    f.get("extendMethod", "em")
    side = int(f.get("start", "s", 1))
    _pop(f, ("inputPoint", "ip"), ("join", "jn"), ("pointX", "px"), ("pointY", "py"), ("pointZ", "pz"),
         ("removeMultipleKnots", "rmk"), ("replaceOriginal", "rpo"))
    f.done()
    cm = _cops._ops()[2]
    out = []
    for cob in _cops._objects(args, 'CURVE'):
        srf = _cos_surface(cob)
        if srf is None:
            raise RuntimeError(f"extendCurve: {cob.name} is not a curve on surface")
        s = _surf(srf)
        c = _cops._curve(cob)
        uv = _cops._mc([(*t.closest_uv(s, p), 0.0) for p in c.cvs], c.knots, c.degree, c.weights)
        for at_start in ((True,) if side == 1 else (False,) if side == 0 else (True, False)):
            uv = _extend_uv(uv, dist, et, at_start, cm)
        (a, b), (lo, hi) = s.domain_u(), s.domain_v()
        cvs = [s.point(min(max(p[0], a), b), min(max(p[1], lo), hi)) for p in uv.cvs]
        _cops._set_curve(cob, _cops._mc(cvs, uv.knots, uv.degree, uv.weights))
        out.append(f"{srf.name}->{cob.name}")
    _cops._select([])
    return out


def projectTangent(*args, **kwargs):
    """``projectTangent crv srf [-td 1|2|3] [-ts s] [-ro deg] [-rt 1]``: Curves > Project Tangent: the curve end
    on the surface takes the surface's tangent there (1 = along the U isoparm, 2 = the V isoparm, 3 = normal),
    length kept. Edits the curve; returns [curve, surface, projectTangentN]."""
    t = _tools()
    f = _Flags("projectTangent", kwargs)
    ch, _name = _common(f)
    td = int(f.get("tangentDirection", "td", 1))
    ts = float(f.get("tangentScale", "ts", 1.0))
    ro = float(f.get("rotate", "ro", 0.0))
    rt = bool(f.get("reverseTangent", "rt", False))
    _pop(f, ("curvature", "c"), ("curvatureScale", "cs"), ("ignoreEdges", "ie"), ("replaceOriginal", "rpo"))
    f.done()
    obs = _cops._objects(args)
    curves = [o for o in obs if o.type == 'CURVE']
    srfs = [o for o in obs if o.type == 'SURFACE']
    if not curves or not srfs:
        raise RuntimeError("projectTangent: give a curve and a NURBS surface")
    cob, srf = curves[0], srfs[0]
    c = _cops._curve(cob)
    cvs = t.project_tangent(c.cvs, _surf(srf), td, ts, ro, rt)
    _cops._set_curve(cob, _cops._mc(cvs, c.knots, c.degree, c.weights, c.periodic))
    _shim._view_layer()
    return [cob.name, srf.name] + ([_cops._node("projectTangent")] if ch else [])


def trim(*args, **kwargs):
    """``trim srf -lu u -lv v``: Surfaces > Trim Tool: the kit draws NURBS surfaces untrimmed, so the trim is
    recorded (the curves on the surface, hidden as in Maya; the kept point) and the shape renamed
    <name>trimmedSurfaceShapeN (Maya's trimmed surface). Returns [surface, trimN]."""
    f = _Flags("trim", kwargs)
    ch, _name = _common(f)
    lu = f.get("locatorU", "lu", 0.5)
    lv = f.get("locatorV", "lv", 0.5)
    sel = int(f.get("selected", "sl", 0))
    _pop(f, ("shrink", "sh"), ("replaceOriginal", "rpo"))
    f.done()
    srf = _cops._objects(args, 'SURFACE')[0]
    curves = [o.name for o in bpy.data.objects if o.type == 'CURVE' and _cos_surface(o) is srf]
    lus = lu if isinstance(lu, (list, tuple)) else [lu]
    lvs = lv if isinstance(lv, (list, tuple)) else [lv]
    for n in curves:
        _shim.setAttr(f"{n}.visibility", False)       # Maya hides the trim curves
    srf[TRIM_PROP] = json.dumps({"curves": curves, "locator": [[float(u), float(v)] for u, v in zip(lus, lvs)],
                                 "keep": not sel})
    if srf.data is not None and srf.data.users == 1:
        taken = {d.name for d in bpy.data.curves if d is not srf.data}
        srf.data.name = f"{srf.name}trimmedSurfaceShape{_number(srf.name + 'trimmedSurfaceShape', taken)}"
    _shim._view_layer()
    return [srf.name] + ([_cops._node("trim")] if ch else [])


def untrim(*args, **kwargs):
    """``untrim srf``: Surfaces > Untrim: drops the recorded trim (the shape keeps its trimmed-surface name, as in
    Maya). Returns [surface, untrimN]."""
    f = _Flags("untrim", kwargs)
    ch, _name = _common(f)
    _pop(f, ("untrimAll", "all"), ("curveOnSurface", "cos"), ("noChanges", "nc"), ("replaceOriginal", "rpo"))
    f.done()
    out = []
    for srf in _cops._objects(args, 'SURFACE'):
        if TRIM_PROP in srf:
            del srf[TRIM_PROP]
        out.append(srf.name)
    return out + ([_cops._node("untrim")] if ch else [])


# --- surface tools ---------------------------------------------------------------------------------------------

def extendSurface(*args, **kwargs):
    """``extendSurface srf -d 1 -ed 0|1|2 -es 0|1|2 [-et 1]``: Surfaces > Extend: a Bezier span along the end
    tangent (``-et 1``: extrapolated) on U (0), V (1) or both, at the end (``-es`` 0), start (1) or both (2); edits
    the surface (``-rpo 0``: a copy). Returns [surface, extendSurfaceN]."""
    t = _tools()
    f = _Flags("extendSurface", kwargs)
    ch, _name = _common(f)
    rpo = _cops._rpo(f, True)
    dist = float(f.get("distance", "d", 1.0)) * _cops._k()
    ed = int(f.get("extendDirection", "ed", 1))
    es = int(f.get("extendSide", "es", 1))
    et = int(f.get("extensionType", "et", 0))
    _pop(f, ("extendMethod", "em"), ("join", "jn"))
    f.done()
    direction = {0: "U", 1: "V"}.get(ed, "BOTH")
    out = []
    for ob in _cops._objects(args, 'SURFACE'):
        try:
            s = t.extend_surface(_surf(ob), direction, es, dist, extrapolate=et == 1)
        except ValueError as e:
            raise RuntimeError(f"extendSurface: {e}")
        target = ob if rpo else _cops._copy_object(ob, f"{ob.name}extendedSurface")
        _set_surface(target, s)
        out.append(target)
    _shim._view_layer()
    return [o.name for o in out] + ([_cops._node("extendSurface")] if ch else [])


def offsetSurface(*args, **kwargs):
    """``offsetSurface srf -d 1``: Surfaces > Offset: a new surface surfaceN (shape offsetNurbsSurfaceN) the
    distance along the normals (the offset points at the CVs' Greville parameters interpolated with the input's
    knots). Returns [surfaceN, offsetSurfaceN]."""
    t = _tools()
    f = _Flags("offsetSurface", kwargs)
    ch, name = _common(f)
    dist = float(f.get("distance", "d", 1.0)) * _cops._k()
    _pop(f, ("method", "m"), ("replaceOriginal", "rpo"))
    f.done()
    out = []
    for ob in _cops._objects(args, 'SURFACE'):
        new = _cops._new_surface("surface", t.offset_surface(_surf(ob), dist), name, select=False)
        new.data.name = _unique_data("offsetNurbsSurface1")
        out.append(new)
    _cops._select(out)
    return [o.name for o in out] + ([_cops._node("offsetSurface")] if ch else [])


def bevel(*args, **kwargs):
    """``bevel crv [-w 0.5 -d 0.5 -ed 1]``: Surfaces > Bevel: one surface beveledSurfaceN (front bevel, extrusion
    along the curve normal, back bevel). Returns [beveledSurfaceN, bevelN]."""
    t = _tools()
    f = _Flags("bevel", kwargs)
    ch, name = _common(f)
    k = _cops._k()
    w = float(f.get("width", "w", 0.5)) * k
    d = float(f.get("depth", "d", 0.5)) * k
    ed = float(f.get("extrudeDepth", "ed", 1.0)) * k
    _pop(f, ("bevelShapeType", "bst"), ("cornerType", "ct"), ("joinSurfaces", "js"), ("numberOfSides", "ns"))
    f.done()
    out = []
    for ob in _cops._objects(args, 'CURVE'):
        s = t.bevel(_cops._crv(ob), w, d, ed)
        out.append(_cops._new_surface("beveledSurface", s, name, select=False))
    _cops._select(out)
    return [o.name for o in out] + ([_cops._node("bevel")] if ch else [])


def alignSurface(*args, **kwargs):
    """``alignSurface srfA.u[1] srfB.u[0] [-pct 1|2|3]``: Surfaces > Align, positional continuity: the first
    surface moved so its isoparm meets the second's (2: the second moved, 3: both halfway); the second surface
    is selected. Returns [surfaceA, surfaceB, alignSurfaceN]."""
    t = _tools()
    f = _Flags("alignSurface", kwargs)
    ch, _name = _common(f)
    pct = int(f.get("positionalContinuityType", "pct", 1))
    _pop(f, ("positionalContinuity", "pc"), ("tangentContinuity", "tc"), ("tangentContinuityType", "tct"),
         ("curvatureContinuity", "cc"), ("curvatureScale1", "cs1"), ("curvatureScale2", "cs2"),
         ("tangentScale1", "ts1"), ("tangentScale2", "ts2"), ("reverse1", "rv1"), ("reverse2", "rv2"),
         ("swap1", "sw1"), ("swap2", "sw2"), ("twist", "tw"), ("attach", "at"), ("joinParameter", "jnp"),
         ("keepMultipleKnots", "kmk"), ("directionU", "du"), ("replaceOriginal", "rpo"))
    f.done()
    _shim._view_layer()
    items = _cops._items(args)
    if len(items) != 2:
        raise RuntimeError("alignSurface: give two surface isoparms")
    (a, da, ta), (b, db, tb) = (_isoparm_item(i) for i in items)
    sa, sb = _surf(a), _surf(b)
    off = t.align_offset(sa, da, ta, sb, db, tb)
    if pct == 2:
        _set_surface(b, t.translated(sb, tuple(-x for x in off)))
    elif pct == 3:
        _set_surface(a, t.translated(sa, tuple(0.5 * x for x in off)))
        _set_surface(b, t.translated(sb, tuple(-0.5 * x for x in off)))
    else:
        _set_surface(a, t.translated(sa, off))
    _cops._select([b])
    return [a.name, b.name] + ([_cops._node("alignSurface")] if ch else [])


def globalStitch(*args, **kwargs):
    """``globalStitch srfA srfB [-ms 0.1]``: Surfaces > Stitch > Global Stitch (positions): copies
    <name>globalStitchedSurfaceN of the surfaces (same transforms) whose boundary edges within the maximum separation
    meet halfway. Returns [copies..., globalStitchN]."""
    t = _tools()
    f = _Flags("globalStitch", kwargs)
    ch, _name = _common(f)
    ms = float(f.get("maxSeparation", "ms", 0.1)) * _cops._k()
    _pop(f, ("stitchCorners", "sc"), ("stitchEdges", "se"), ("stitchPartialEdges", "spe"),
         ("stitchSmoothness", "ss"), ("modificationResistance", "mr"), ("sampling", "sam"), ("lockSurface", "lk"),
         ("replaceOriginal", "rpo"))
    f.done()
    obs = _cops._objects(args, 'SURFACE')
    new = t.global_stitch([_surf(o) for o in obs], ms)
    out = []
    for ob, s in zip(obs, new):
        cp = _cops._copy_object(ob, f"{ob.name}globalStitchedSurface")
        _set_surface(cp, s)
        out.append(cp)
    _cops._select(out)
    return [o.name for o in out] + ([_cops._node("globalStitch")] if ch else [])


def stitchSurfacePoints(*args, **kwargs):
    """``stitchSurfacePoints srfA.cv[i][j] srfB.cv[k][l]``: Surfaces > Stitch > Stitch Surface Points: the CVs move
    to their average (``-ew 0``: weighted by ``-w0`` / ``-w1``); ``-rpo 1`` keeps the surfaces' names (returns the
    transforms), else their shapes are renamed <shape>stitchedSurfaceN (Maya's new shapes). Returns
    [surfaces..., avgNurbsSurfacePointsN, stitchSrfN ...]."""
    f = _Flags("stitchSurfacePoints", kwargs)
    ch, _name = _common(f)
    ew = bool(f.get("equalWeight", "ew", True))
    w0, w1 = float(f.get("weight0", "wt0", 0.5)), float(f.get("weight1", "wt1", 0.5))
    rpo = bool(f.get("replaceOriginal", "rpo", False))
    _pop(f, ("cascade", "c"), ("keepG0Continuity", "kg0"), ("keepG1Continuity", "kg1"), ("fixBoundary", "fb"),
         ("toggleTolerance", "tt"), ("bias", "b"))
    f.done()
    _shim._view_layer()
    items = _cops._items(args)
    pts = []
    for ob, kind, a, b in items:
        if kind != "cv" or ob.type != 'SURFACE' or b is None:
            raise RuntimeError("stitchSurfacePoints: give surface CVs (srf.cv[u][v])")
        pts.append((ob, int(a), int(b)))
    if len(pts) < 2:
        raise RuntimeError("stitchSurfacePoints: give two or more surface CVs")
    surfs = {}
    for ob, i, j in pts:
        if ob.name not in surfs:
            surfs[ob.name] = (ob, _surf(ob))
    ws = [1.0 / len(pts)] * len(pts) if ew or len(pts) != 2 else [w0 / (w0 + w1), w1 / (w0 + w1)]
    avg = (0.0, 0.0, 0.0)
    for (ob, i, j), w in zip(pts, ws):
        p = surfs[ob.name][1].cvs[i][j]
        avg = tuple(x + w * y for x, y in zip(avg, p))
    for name, (ob, s) in surfs.items():
        cvs = [list(r) for r in s.cvs]
        for o2, i, j in pts:
            if o2 is ob:
                cvs[i][j] = avg
        s.cvs = [[tuple(p) for p in r] for r in cvs]
        _set_surface(ob, s)
    out = []
    for name, (ob, _s) in surfs.items():
        if rpo:
            out.append(ob.name)
            continue
        base = f"{_shape(ob)}stitchedSurface"
        taken = {d.name for d in bpy.data.curves if d is not ob.data}
        ob.data.name = f"{base}{_number(base, taken)}"
        out.append(ob.data.name)
    _shim._view_layer()
    if ch:
        out.append(_cops._node("avgNurbsSurfacePoints"))
        _cops._node("stitchSrf")    # Maya makes one more stitchSrf first (left unconnected): stitchSrf2 ... returned
        out += [_cops._node("stitchSrf") for _ in surfs]
    return out


def circularFillet(*args, **kwargs):
    """``circularFillet srfA srfB -pr 0.5 -sr 0.5``: Surfaces > Surface Fillet > Circular Fillet of two planar
    surfaces: the rolling-ball surface on the normals' side (a cubic arc, one span each way) in a group
    circularFilletSurfaceN holding circularFilletSurfaceN_1. Returns [circularFilletSurfaceN, rbfSrfN]."""
    t = _tools()
    f = _Flags("circularFillet", kwargs)
    ch, _name = _common(f)
    k = _cops._k()
    pr = float(f.get("primaryRadius", "pr", 1.0)) * k
    sr = float(f.get("secondaryRadius", "sr", 1.0)) * k
    _pop(f, ("positionTolerance", "pt"), ("tangentTolerance", "tt"), ("curveOnSurface", "cos"))
    f.done()
    obs = _cops._objects(args, 'SURFACE')
    if len(obs) < 2:
        raise RuntimeError("circularFillet: select two NURBS surfaces")
    try:
        s = t.circular_fillet(_surf(obs[0]), _surf(obs[1]), pr, sr)
    except ValueError as e:
        raise RuntimeError(f"circularFillet: {e}")
    from .cmds_nurbs_ops import _group
    n = _number("circularFilletSurface", {o.name for o in bpy.data.objects})
    grp = _group(f"circularFilletSurface{n}")
    grp[GROUP_PROP] = "surfaceVarGroup"
    ob = _cops._new_surface("circularFilletSurface", s, select=False)
    ob.name = _shim.unique_name(f"{grp.name}_1", exclude=ob)
    ob.data.name = _unique_data(f"{grp.name}_Shape1")
    ob.parent = grp
    _cops._select([grp])
    return [grp.name] + ([_cops._node("rbfSrf")] if ch else [])


def freeFormFillet(*args, **kwargs):
    """``freeFormFillet srfA.u[1] srfB.u[0] [-d 0.5 -b 0]``: Surfaces > Surface Fillet > Freeform Fillet between two
    boundary isoparms: freeformFilletSurfaceN (a two-span cubic across, leaving the first surface and entering the
    second along their cross-boundary directions). Returns [freeformFilletSurfaceN, ffFilletSrfN]."""
    t = _tools()
    f = _Flags("freeFormFillet", kwargs)
    ch, name = _common(f)
    depth = float(f.get("depth", "d", 0.5))
    bias = float(f.get("bias", "b", 0.0))
    _pop(f, ("positionTolerance", "pt"), ("tangentTolerance", "tt"))
    f.done()
    _shim._view_layer()
    items = _cops._items(args)
    if len(items) != 2:
        raise RuntimeError("freeFormFillet: give two surface isoparms")
    edges = []
    for it in items:
        ob, direction, tt = _isoparm_item(it)
        e = t.edge_line(_surf(ob), direction, tt)
        if e is None:
            raise RuntimeError(f"freeFormFillet: {ob.name}.{direction.lower()}[{tt:g}] is not a boundary isoparm")
        edges.append(e)
    try:
        s = t.freeform_fillet(edges[0], edges[1], depth, bias)
    except ValueError as e:
        raise RuntimeError(f"freeFormFillet: {e}")
    ob = _cops._new_surface("freeformFilletSurface", s, name)
    return [ob.name] + ([_cops._node("ffFilletSrf")] if ch else [])


__all__ = ["ls", "nodeType", "curveOnSurface", "intersect", "projectCurve", "offsetCurveOnSurface", "extendCurve",
           "projectTangent", "trim", "untrim", "extendSurface", "offsetSurface", "bevel", "alignSurface",
           "globalStitch", "stitchSurfacePoints", "circularFillet", "freeFormFillet"]
