# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's deformer maths as Geometry Nodes where Blender's own modifier gives other positions: the lattice (ffd),
softMod, shrinkWrap, wrap and deltaMush.

- **ffd** (Maya's lattice): a point at lattice-box parameters (s, t, u) in 0..1 goes to the Bezier (Bernstein) sum
  of the lattice points, Σ B(S-1, i, s) B(T-1, j, t) B(U-1, k, u) P_ijk over the whole lattice (Blender's Lattice
  modifier interpolates locally with B-splines). Geometry Nodes can't read a lattice object's points, so the kit's
  ``ffd1`` stays Blender's Lattice modifier (its lattice object, envelope = strength, weights, editing the points all
  work as before) with linear interpolation, between two hidden Geometry Nodes parts: ``ffd1Grid`` before it keeps
  each point's position and adds one point at every rest lattice point (weight 1); the Lattice modifier moves those
  exactly onto the lattice's points (× envelope); ``ffd1Bernstein`` after it puts each point at the Bernstein sum
  of them from its kept position (× its weight; only points inside the lattice box, Maya's outsideLattice 0) and
  removes the added points. The S / T / U point counts follow the lattice's through drivers.
- **softMod**: weight w = envelope · point weight · (1 + cos(π d / r)) / 2 (d = distance to the falloff centre, r =
  falloff radius, 0 beyond) and the point moves by the handle's change since creation with w times its translate,
  w times its rotate (XYZ) and 1 + w (scale - 1), about the handle (Maya blends the transform, not the positions).
- **shrinkWrap**: projection 0 / 1 (Toward Inner Object / Toward Center, Maya's default) casts a ray from each point
  toward the target's bounding-box centre (its pivot with boundingBoxCenter off) and moves the point to the first
  hit; 2 casts along the enabled axes, 3 along the vertex normal (inward), 4 takes the closest surface point;
  reverse / bidirectional flip / double the ray, closestIfNoIntersection falls back to the closest point, offset
  backs off along the ray, targetInflation pushes along the hit normal.
- **wrap** (exclusive bind, Maya's default): at bind each point is tied to the nearest triangle of the driver (quads
  split along their corner 1 - 3 diagonal) by barycentric weights + its offset in the triangle's frame (point
  attributes), all in the driver's own space; the point then moves by (that point on the driver now) - (on the
  driver's base copy), each through its object's transform (a moved / scaled driver carries the offsets too).
- **deltaMush**: the rest shape (the mesh's points when the node is made) and the input are each smoothed by
  smoothingIterations Jacobi passes p += 0.9 smoothingStep (mean of the edge neighbours - p) (border points pinned
  with pinBorderVertices); each point's detail (rest - smoothed rest) is kept in the smoothed rest's frame (n = Maya's
  corner normal, t = toward the next corner of the point's first face) and put back in the smoothed input's frame
  (× displacement).
"""

import math

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from . import tension_solidify_sculpt_nodes as tsn

VERSION_PROP = "allset_maya_deform_version"
VERSION = 2          # 2: shrinkWrap Inner Object
GROUPS = {"ffd_grid": ".Allset FFD Grid", "ffd": ".Allset FFD", "softMod": ".Allset Soft Mod",
          "shrinkWrap": ".Allset Shrink Wrap", "wrap": ".Allset Wrap", "deltaMush": ".Allset Delta Mush"}
FFD_GRID, FFD_POST = "Grid", "Bernstein"         # ffd1Grid / ffd1Bernstein: the hidden parts of ffd1

FFD_GRID_INPUTS = (("Lattice", 'NodeSocketObject', None), ("Points U", 'NodeSocketInt', 2),
                   ("Points V", 'NodeSocketInt', 2), ("Points W", 'NodeSocketInt', 2),
                   ("Group", 'NodeSocketString', ""), ("Rest", 'NodeSocketString', ""))
FFD_INPUTS = (("Lattice", 'NodeSocketObject', None), ("Points U", 'NodeSocketInt', 2),
              ("Points V", 'NodeSocketInt', 2), ("Points W", 'NodeSocketInt', 2), ("Weight", 'NodeSocketFloat', 1.0),
              ("Rest", 'NodeSocketString', ""), ("Outside Lattice", 'NodeSocketInt', 0))
SOFT_MOD_INPUTS = (("Handle", 'NodeSocketObject', None), ("Weight", 'NodeSocketFloat', 1.0),
                   ("Envelope", 'NodeSocketFloat', 1.0), ("Falloff Radius", 'NodeSocketFloat', 5.0),
                   ("Falloff Center", 'NodeSocketVector', None), ("Bind Location", 'NodeSocketVector', None),
                   ("Bind Rotation", 'NodeSocketVector', None), ("Bind Scale", 'NodeSocketVector', (1.0, 1.0, 1.0)))
SHRINK_WRAP_INPUTS = (("Target", 'NodeSocketObject', None), ("Weight", 'NodeSocketFloat', 1.0),
                      ("Envelope", 'NodeSocketFloat', 1.0), ("Projection", 'NodeSocketInt', 0),
                      ("Reverse", 'NodeSocketBool', False), ("Bidirectional", 'NodeSocketBool', False),
                      ("Closest If No Intersection", 'NodeSocketBool', False),
                      ("Bounding Box Center", 'NodeSocketBool', True), ("Along X", 'NodeSocketBool', False),
                      ("Along Y", 'NodeSocketBool', False), ("Along Z", 'NodeSocketBool', False),
                      ("Offset", 'NodeSocketFloat', 0.0), ("Target Inflation", 'NodeSocketFloat', 0.0),
                      ("Inner Object", 'NodeSocketObject', None), ("Use Inner Object", 'NodeSocketBool', False))
WRAP_INPUTS = (("Driver", 'NodeSocketObject', None), ("Base", 'NodeSocketObject', None),
               ("Weight", 'NodeSocketFloat', 1.0), ("Envelope", 'NodeSocketFloat', 1.0),
               ("Bind", 'NodeSocketString', ""))

DELTA_MUSH_INPUTS = (("Weight", 'NodeSocketFloat', 1.0), ("Envelope", 'NodeSocketFloat', 1.0),
                     ("Smoothing Iterations", 'NodeSocketInt', 10), ("Smoothing Step", 'NodeSocketFloat', 0.5),
                     ("Pin Border Vertices", 'NodeSocketBool', True), ("Displacement", 'NodeSocketFloat', 1.0),
                     ("Rest", 'NodeSocketString', ""))
DM_STEP = 0.9          # Maya's smoothingStep s moves a point 0.9 s of the way to its neighbours' mean (575 / 576)

_B = tsn._B
_BIG = 1.0e6


def _new_group(kind, inputs):
    ng = bpy.data.node_groups.new(GROUPS[kind], 'GeometryNodeTree')
    ng[VERSION_PROP] = VERSION
    ng.interface.new_socket("Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
    for sname, stype, default in inputs:
        s = ng.interface.new_socket(sname, in_out='INPUT', socket_type=stype)
        if default is not None:
            s.default_value = default
    ng.interface.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    b = _B(ng)
    gin, gout = b.node("NodeGroupInput"), b.node("NodeGroupOutput")
    return ng, b, gin.outputs, gout


def _object_info(b, obj):
    info = b.node("GeometryNodeObjectInfo", transform_space='RELATIVE')
    b.link(obj, info.inputs["Object"])
    return info.outputs


def _transform_point(b, v, matrix):
    n = b.node("FunctionNodeTransformPoint")
    b._in(n.inputs["Vector"], v)
    b._in(n.inputs["Transform"], matrix)
    return n.outputs[0]


def _invert(b, matrix):
    n = b.node("FunctionNodeInvertMatrix")
    b._in(n.inputs[0], matrix)
    return n.outputs["Matrix"]


def _domain_size(b, geo):
    n = b.node("GeometryNodeAttributeDomainSize", component='MESH')
    b.link(geo, n.inputs["Geometry"])
    return n.outputs["Point Count"]


def _grid_ijk(b, g, nu, nv):
    """(i, j, k) of lattice point ``g`` (u fastest, then v, then w: Blender's lattice point order)."""
    i = b.math('FLOORED_MODULO', g, nu)
    j = b.math('FLOORED_MODULO', b.math('FLOOR', b.math('DIVIDE', g, nu)), nv)
    k = b.math('FLOOR', b.math('DIVIDE', g, b.math('MULTIPLY', nu, nv)))
    return i, j, k


def _rest_coord(b, i, n):
    """A lattice's rest coordinate of point i of n along an axis: -0.5 .. 0.5 (0 for one point)."""
    return b.math('SUBTRACT', b.math('DIVIDE', i, b.math('MAXIMUM', b.math('SUBTRACT', n, 1.0), 1.0)),
                  b.math('MULTIPLY', 0.5, b.math('GREATER_THAN', n, 1.5)))


# --- ffd -----------------------------------------------------------------------------------------------------------

def build_ffd_grid():
    ng, b, I, gout = _new_group("ffd_grid", FFD_GRID_INPUTS)
    geo = I["Geometry"]
    m = _object_info(b, I["Lattice"])["Transform"]
    nu, nv, nw = I["Points U"], I["Points V"], I["Points W"]
    count = _domain_size(b, geo)
    kept = b.store(geo, I["Rest"], b.position(), 'FLOAT_VECTOR')
    n = b.math('MULTIPLY', b.math('MULTIPLY', nu, nv), nw)
    pts = b.node("GeometryNodePoints")
    b._in(pts.inputs["Count"], n)
    i, j, k = _grid_ijk(b, b.index(), nu, nv)
    local = b.combine(_rest_coord(b, i, nu), _rest_coord(b, j, nv), _rest_coord(b, k, nw))
    b._in(pts.inputs["Position"], _transform_point(b, local, m))
    verts = b.node("GeometryNodePointsToVertices")
    b.link(pts.outputs[0], verts.inputs["Points"])
    join = b.node("GeometryNodeJoinGeometry")
    # the mesh first, the added points after its own (a multi-input joins its last made link first)
    b.link(verts.outputs[0], join.inputs[0])
    b.link(kept, join.inputs[0])
    st = b.node("GeometryNodeStoreNamedAttribute", data_type='FLOAT', domain='POINT')
    b.link(join.outputs[0], st.inputs["Geometry"])
    b._in(st.inputs["Name"], I["Group"])
    b._in(st.inputs["Value"], 1.0)
    b._in(st.inputs["Selection"], b.math('GREATER_THAN', b.index(), b.math('SUBTRACT', count, 0.5)))
    b.link(st.outputs[0], gout.inputs[0])
    return ng


def _binomial(b, n, i):
    """C(n, i) as a single value: Π_{m=1..i} (n - i + m) / m (a repeat zone)."""
    ri, ro = b.node("GeometryNodeRepeatInput"), b.node("GeometryNodeRepeatOutput")
    ri.pair_with_output(ro)
    ro.repeat_items.clear()
    ro.repeat_items.new('FLOAT', "C")
    b._in(ri.inputs["Iterations"], i)
    ri.inputs["C"].default_value = 1.0
    m = b.math('ADD', ri.outputs["Iteration"], 1.0)
    c = b.math('MULTIPLY', ri.outputs["C"], b.math('DIVIDE', b.math('ADD', b.math('SUBTRACT', n, i), m), m))
    b.link(c, ro.inputs["C"])
    return ro.outputs["C"]


def _bernstein(b, n, i, t):
    """C(n, i) t^i (1 - t)^(n - i)."""
    return b.math('MULTIPLY', _binomial(b, n, i),
                  b.math('MULTIPLY', b.math('POWER', t, i), b.math('POWER', b.math('SUBTRACT', 1.0, t),
                                                                    b.math('SUBTRACT', n, i))))


def build_ffd():
    ng, b, I, gout = _new_group("ffd", FFD_INPUTS)
    acc_name = ".allset_ffd_sum"
    geo = I["Geometry"]
    nu, nv, nw = I["Points U"], I["Points V"], I["Points W"]
    n = b.math('MULTIPLY', b.math('MULTIPLY', nu, nv), nw)
    first = b.math('SUBTRACT', _domain_size(b, geo), n)          # the added lattice points: first .. end
    minv = _invert(b, _object_info(b, I["Lattice"])["Transform"])
    rest = b.named(I["Rest"], 'FLOAT_VECTOR')
    t = b.vmath('ADD', _transform_point(b, rest, minv), (0.5, 0.5, 0.5))
    g0 = b.store(geo, acc_name, (0.0, 0.0, 0.0), 'FLOAT_VECTOR')
    ri, ro = b.node("GeometryNodeRepeatInput"), b.node("GeometryNodeRepeatOutput")
    ri.pair_with_output(ro)
    b._in(ri.inputs["Iterations"], n)
    b.link(g0, ri.inputs["Geometry"])
    g = ri.outputs["Iteration"]
    zgeo = ri.outputs["Geometry"]
    i, j, k = _grid_ijk(b, g, nu, nv)
    tx, ty, tz = b.separate(t)
    w = b.math('MULTIPLY', b.math('MULTIPLY', _bernstein(b, b.math('SUBTRACT', nu, 1.0), i, tx),
                                  _bernstein(b, b.math('SUBTRACT', nv, 1.0), j, ty)),
               _bernstein(b, b.math('SUBTRACT', nw, 1.0), k, tz))
    p = b.sample_index(zgeo, b.position(), b.math('ADD', first, g), domain='POINT')
    acc = b.vmath('ADD', b.named(acc_name, 'FLOAT_VECTOR'), b.vmath('SCALE', p, scale=w))
    b.link(b.store(zgeo, acc_name, acc, 'FLOAT_VECTOR'), ro.inputs["Geometry"])
    out = ro.outputs["Geometry"]
    # Maya outsideLattice 0: only the points inside the lattice box (1: all)
    eps = 1.0e-4
    tx, ty, tz = b.separate(t)
    inside = 1.0
    for c in (tx, ty, tz):
        inside = b.math('MULTIPLY', inside, b.math('MULTIPLY', b.math('GREATER_THAN', c, -eps),
                                                    b.math('LESS_THAN', c, 1.0 + eps)))
    inside = b.math('MAXIMUM', inside, b.math('GREATER_THAN', I["Outside Lattice"], 0.5))
    wt = b.math('MULTIPLY', I["Weight"], inside)
    new = b.vmath('ADD', rest, b.vmath('SCALE', b.vmath('SUBTRACT', b.named(acc_name, 'FLOAT_VECTOR'), rest),
                                       scale=wt))
    out = b.set_position(out, position=new)
    dl = b.node("GeometryNodeDeleteGeometry", domain='POINT')
    b.link(out, dl.inputs["Geometry"])
    b._in(dl.inputs["Selection"], b.math('GREATER_THAN', b.index(), b.math('SUBTRACT', first, 0.5)))
    out = dl.outputs[0]
    for name in (acc_name, I["Rest"]):
        rm = b.node("GeometryNodeRemoveAttribute")
        b.link(out, rm.inputs["Geometry"])
        b._in(rm.inputs["Name"], name)
        out = rm.outputs[0]
    b.link(out, gout.inputs[0])
    return ng


# --- softMod -------------------------------------------------------------------------------------------------------

def build_soft_mod():
    ng, b, I, gout = _new_group("softMod", SOFT_MOD_INPUTS)
    p = b.position()
    d = b.vlen(b.vmath('SUBTRACT', p, I["Falloff Center"]))
    x = b.math('DIVIDE', d, b.math('MAXIMUM', I["Falloff Radius"], 1.0e-12))
    fall = b.math('MULTIPLY', b.math('ADD', 1.0, b.math('COSINE', b.math('MULTIPLY', math.pi, x))), 0.5)
    fall = b.math('MULTIPLY', fall, b.math('LESS_THAN', x, 1.0))
    w = b.math('MULTIPLY', b.math('MULTIPLY', fall, I["Weight"]), I["Envelope"])
    # bind frame of the handle (in this object's space) and the handle's change since then in that frame
    e2r = b.node("FunctionNodeEulerToRotation")
    b._in(e2r.inputs[0], I["Bind Rotation"])
    ct = b.node("FunctionNodeCombineTransform")
    b._in(ct.inputs["Translation"], I["Bind Location"])
    b.link(e2r.outputs[0], ct.inputs["Rotation"])
    b._in(ct.inputs["Scale"], I["Bind Scale"])
    h0 = ct.outputs[0]
    h = _object_info(b, I["Handle"])["Transform"]
    mul = b.node("FunctionNodeMatrixMultiply")
    b.link(_invert(b, h0), mul.inputs[0])
    b.link(h, mul.inputs[1])
    sep = b.node("FunctionNodeSeparateTransform")
    b.link(mul.outputs[0], sep.inputs[0])
    r2e = b.node("FunctionNodeRotationToEuler")
    b.link(sep.outputs["Rotation"], r2e.inputs[0])
    e2 = b.node("FunctionNodeEulerToRotation")
    b._in(e2.inputs[0], b.vmath('SCALE', r2e.outputs[0], scale=w))
    lw = b.node("FunctionNodeCombineTransform")
    b._in(lw.inputs["Translation"], b.vmath('SCALE', sep.outputs["Translation"], scale=w))
    b.link(e2.outputs[0], lw.inputs["Rotation"])
    b._in(lw.inputs["Scale"], b.vmath('ADD', (1.0, 1.0, 1.0), b.vmath('SCALE', b.vmath(
        'SUBTRACT', sep.outputs["Scale"], (1.0, 1.0, 1.0)), scale=w)))
    q = _transform_point(b, p, _invert(b, h0))
    q = _transform_point(b, q, lw.outputs[0])
    new = _transform_point(b, q, h0)
    b.link(b.set_position(I["Geometry"], position=new), gout.inputs[0])
    return ng


# --- shrinkWrap ----------------------------------------------------------------------------------------------------

def _raycast(b, target, src, direction):
    n = b.node("GeometryNodeRaycast")
    b.link(target, n.inputs["Target Geometry"])
    b._in(n.inputs["Source Position"], src)
    b._in(n.inputs["Ray Direction"], direction)
    b._in(n.inputs["Ray Length"], _BIG)
    return n.outputs


def build_shrink_wrap():
    ng, b, I, gout = _new_group("shrinkWrap", SHRINK_WRAP_INPUTS)
    info = _object_info(b, I["Target"])
    tgt = info["Geometry"]
    bb = b.node("GeometryNodeBoundBox")
    b.link(tgt, bb.inputs["Geometry"])
    box_c = b.vmath('SCALE', b.vmath('ADD', bb.outputs["Min"], bb.outputs["Max"]), scale=0.5)
    centre = b.switch('VECTOR', I["Bounding Box Center"], info["Location"], box_c)
    p = b.position()
    proj = I["Projection"]
    to_c = b.vmath('SUBTRACT', centre, p)
    mask = b.combine(I["Along X"], I["Along Y"], I["Along Z"])
    axes = b.vmath('MULTIPLY', to_c, mask)
    normal = b.vmath('SCALE', b.node("GeometryNodeInputNormal").outputs[0], scale=-1.0)
    # Toward Inner Object with an inner object (Deform > ShrinkWrap > Set Inner Object): out from its centre
    inner = _object_info(b, I["Inner Object"])
    ibb = b.node("GeometryNodeBoundBox")
    b.link(inner["Geometry"], ibb.inputs["Geometry"])
    inner_c = b.vmath('SCALE', b.vmath('ADD', ibb.outputs["Min"], ibb.outputs["Max"]), scale=0.5)
    from_inner = b.math('MULTIPLY', I["Use Inner Object"], b.cmp(proj, 0.0, 0.25))
    to_c = b.switch('VECTOR', from_inner, to_c, b.vmath('SUBTRACT', p, inner_c))
    direction = b.switch('VECTOR', b.cmp(proj, 2.0, 0.25), to_c, axes)
    direction = b.switch('VECTOR', b.cmp(proj, 3.0, 0.25), direction, normal)
    direction = b.vmath('NORMALIZE', direction)
    direction = b.switch('VECTOR', I["Reverse"], direction, b.vmath('SCALE', direction, scale=-1.0))
    fwd = _raycast(b, tgt, p, direction)
    back = _raycast(b, tgt, p, b.vmath('SCALE', direction, scale=-1.0))
    # bidirectional: the nearer hit of both directions
    use_back = b.math('MULTIPLY', I["Bidirectional"], b.math('MULTIPLY', back["Is Hit"], b.math(
        'MAXIMUM', b.math('SUBTRACT', 1.0, fwd["Is Hit"]),
        b.math('LESS_THAN', back["Hit Distance"], fwd["Hit Distance"]))))
    hit = b.math('MAXIMUM', fwd["Is Hit"], use_back)
    hit_pos = b.switch('VECTOR', use_back, fwd["Hit Position"], back["Hit Position"])
    hit_n = b.switch('VECTOR', use_back, fwd["Hit Normal"], back["Hit Normal"])
    ray = b.switch('VECTOR', use_back, direction, b.vmath('SCALE', direction, scale=-1.0))
    prox = b.node("GeometryNodeProximity")
    b.link(tgt, prox.inputs["Geometry"] if "Geometry" in prox.inputs else prox.inputs[0])
    b._in(prox.inputs["Sample Position"], p)
    near = prox.outputs["Position"]
    near_n = b.vmath('NORMALIZE', b.vmath('SUBTRACT', p, near))
    closest = b.cmp(proj, 4.0, 0.25)
    fallback = b.math('MULTIPLY', b.math('SUBTRACT', 1.0, hit), I["Closest If No Intersection"])
    use_near = b.math('MAXIMUM', closest, fallback)
    moved = b.math('MAXIMUM', hit, use_near)
    # offset backs off along the ray (toward where the point came from), inflation along the surface normal
    at = b.vmath('ADD', hit_pos, b.vmath('SCALE', ray, scale=b.math('MULTIPLY', I["Offset"], -1.0)))
    at = b.vmath('ADD', at, b.vmath('SCALE', b.vmath('NORMALIZE', hit_n), scale=I["Target Inflation"]))
    at_near = b.vmath('ADD', near, b.vmath('SCALE', near_n, scale=b.math('ADD', I["Offset"], I["Target Inflation"])))
    target = b.switch('VECTOR', use_near, at, at_near)
    w = b.math('MULTIPLY', b.math('MULTIPLY', I["Weight"], I["Envelope"]), moved)
    out = b.set_position(I["Geometry"], offset=b.vmath('SCALE', b.vmath('SUBTRACT', target, p), scale=w))
    b.link(out, gout.inputs[0])
    return ng


# --- wrap ----------------------------------------------------------------------------------------------------------

def _wrap_point(b, geo, idx, bary, off):
    """The driver point a wrapped point follows: Σ bary_i · v_i + off in the triangle's frame."""
    ix, iy, iz = b.separate(idx)
    a, bb, c = (b.sample_index(geo, b.position(), k, domain='POINT') for k in (ix, iy, iz))
    lx, ly, lz = b.separate(bary)
    on = b.vmath('ADD', b.vmath('ADD', b.vmath('SCALE', a, scale=lx), b.vmath('SCALE', bb, scale=ly)),
                 b.vmath('SCALE', c, scale=lz))
    e1 = b.vmath('NORMALIZE', b.vmath('SUBTRACT', bb, a))
    nrm = b.vmath('NORMALIZE', b.vmath('CROSS_PRODUCT', b.vmath('SUBTRACT', bb, a), b.vmath('SUBTRACT', c, a)))
    e2 = b.vmath('CROSS_PRODUCT', nrm, e1)
    ox, oy, oz = b.separate(off)
    o = b.vmath('ADD', b.vmath('ADD', b.vmath('SCALE', e1, scale=ox), b.vmath('SCALE', e2, scale=oy)),
                b.vmath('SCALE', nrm, scale=oz))
    return b.vmath('ADD', on, o)


def _suffix(b, prefix, suffix):
    """``prefix`` + ``suffix`` (a Replace String on "#<suffix>": no multi-input link order question)."""
    n = b.node("FunctionNodeReplaceString")
    n.inputs["String"].default_value = "#" + suffix
    n.inputs["Find"].default_value = "#"
    b._in(n.inputs["Replace"], prefix)
    return n.outputs[0]


def build_wrap():
    ng, b, I, gout = _new_group("wrap", WRAP_INPUTS)
    idx = b.named(_suffix(b, I["Bind"], "_tri"), 'FLOAT_VECTOR')
    bary = b.named(_suffix(b, I["Bind"], "_bary"), 'FLOAT_VECTOR')
    off = b.named(_suffix(b, I["Bind"], "_off"), 'FLOAT_VECTOR')
    bound = b.named(_suffix(b, I["Bind"], "_on"), 'FLOAT')
    # in the driver's own space, then through its transform: a moved / scaled driver carries the offsets too
    pts = []
    for obj in (I["Driver"], I["Base"]):
        local = b.node("GeometryNodeObjectInfo", transform_space='ORIGINAL')
        b.link(obj, local.inputs["Object"])
        pts.append(_transform_point(b, _wrap_point(b, local.outputs["Geometry"], idx, bary, off),
                                    _object_info(b, obj)["Transform"]))
    now, then = pts
    w = b.math('MULTIPLY', b.math('MULTIPLY', I["Weight"], I["Envelope"]), bound)
    out = b.set_position(I["Geometry"], offset=b.vmath('SCALE', b.vmath('SUBTRACT', now, then), scale=w))
    b.link(out, gout.inputs[0])
    return ng


# --- deltaMush ---------------------------------------------------------------------------------------------------

def _mush(b, geo, iterations, step, free):
    """``iterations`` Jacobi passes p += 0.9 step (mean of the edge neighbours - p) (``free`` 0 = pinned)."""
    ri, ro = b.node("GeometryNodeRepeatInput"), b.node("GeometryNodeRepeatOutput")
    ri.pair_with_output(ro)
    b._in(ri.inputs["Iterations"], iterations)
    b.link(geo, ri.inputs["Geometry"])
    ev = b.node("GeometryNodeInputMeshEdgeVertices")
    ends = b.vmath('ADD', ev.outputs["Position 1"], ev.outputs["Position 2"])
    p = b.position()
    mean = b.vmath('SUBTRACT', b.on_domain(ends, 'EDGE', 'FLOAT_VECTOR'), p)     # point <- its edges: their mean
    lam = b.math('MULTIPLY', b.math('MULTIPLY', step, DM_STEP), free)
    b.link(b.set_position(ri.outputs["Geometry"], offset=b.vmath('SCALE', b.vmath('SUBTRACT', mean, p), scale=lam)),
           ro.inputs["Geometry"])
    return ro.outputs["Geometry"]


def _mush_frame(b):
    """(t, b, n) of each point of the current geometry: n = Maya's corner normal, t = toward the next corner of the
    point's first face, in the tangent plane."""
    n = tsn._maya_normal(b)
    cov = b.node("GeometryNodeCornersOfVertex")
    b._in(cov.inputs["Sort Index"], 0)
    off = b.node("GeometryNodeOffsetCornerInFace")
    b.link(cov.outputs["Corner Index"], off.inputs["Corner Index"])
    b._in(off.inputs["Offset"], 1)
    voc = b.node("GeometryNodeVertexOfCorner")
    b.link(off.outputs[0], voc.inputs["Corner Index"])
    p = b.position()
    t = b.vmath('SUBTRACT', b.at_index(b.position(), voc.outputs[0]), p)
    t = b.vmath('NORMALIZE', b.vmath('SUBTRACT', t, b.vmath('SCALE', n, scale=b.dot(t, n))))
    return t, b.vmath('CROSS_PRODUCT', n, t), n


def build_delta_mush():
    ng, b, I, gout = _new_group("deltaMush", DELTA_MUSH_INPUTS)
    g0 = I["Geometry"]
    fc = b.node("GeometryNodeInputMeshEdgeNeighbors").outputs["Face Count"]
    border = b.math('GREATER_THAN', b.on_domain(b.cmp(fc, 1.0, 0.25), 'EDGE'), 0.0)
    free = b.math('SUBTRACT', 1.0, b.math('MULTIPLY', border, I["Pin Border Vertices"]))
    free = b.store(g0, ".allset_dm_free", free)
    its, step, fr = I["Smoothing Iterations"], I["Smoothing Step"], b.named(".allset_dm_free")
    rest = b.named(I["Rest"], 'FLOAT_VECTOR')
    # the rest shape smoothed; each point's detail (rest - smoothed rest) in the smoothed rest's frame
    sr = _mush(b, b.set_position(free, position=rest), its, step, fr)
    t, bb, n = _mush_frame(b)
    d = b.vmath('SUBTRACT', b.named(I["Rest"], 'FLOAT_VECTOR'), b.position())
    sr = b.store(sr, ".allset_dm_c", b.combine(b.dot(d, t), b.dot(d, bb), b.dot(d, n)), 'FLOAT_VECTOR')
    c = b.sample_index(sr, b.named(".allset_dm_c", 'FLOAT_VECTOR'), b.index(), domain='POINT')
    # the input smoothed, the detail put back in its frame
    sd = _mush(b, free, its, step, fr)
    sd = b.store(sd, ".allset_dm_c", c, 'FLOAT_VECTOR')
    t, bb, n = _mush_frame(b)
    cx, cy, cz = b.separate(b.vmath('SCALE', b.named(".allset_dm_c", 'FLOAT_VECTOR'), scale=I["Displacement"]))
    out = b.vmath('ADD', b.position(), b.vmath('ADD', b.vmath('ADD', b.vmath('SCALE', t, scale=cx),
                                                                  b.vmath('SCALE', bb, scale=cy)),
                                                 b.vmath('SCALE', n, scale=cz)))
    target = b.sample_index(sd, out, b.index(), domain='POINT')
    w = b.math('MULTIPLY', I["Weight"], I["Envelope"])
    res = b.set_position(g0, offset=b.vmath('SCALE', b.vmath('SUBTRACT', target, b.position()), scale=w))
    b.link(res, gout.inputs[0])
    return ng


def add_delta_mush(ob, name, group_name, iterations, step, pin_border):
    """Kit deltaMush ``name`` on mesh ``ob``: rest = the mesh's own points now (Maya's Orig shape), kept in the point
    attribute ``.allset_dm_<name>``."""
    me = ob.data
    aname = f".allset_dm_{name}"
    att = me.attributes.get(aname) or me.attributes.new(aname, 'FLOAT_VECTOR', 'POINT')
    att.data.foreach_set("vector", [c for v in me.vertices for c in v.co])
    md = _new(ob, name, "deltaMush")
    _weight_input(md, group_name)
    set_(md, "Rest", aname)
    set_(md, "Smoothing Iterations", int(iterations))
    set_(md, "Smoothing Step", float(step))
    set_(md, "Pin Border Vertices", bool(pin_border))
    return md


BUILDERS = {"ffd_grid": build_ffd_grid, "ffd": build_ffd, "softMod": build_soft_mod,
            "shrinkWrap": build_shrink_wrap, "wrap": build_wrap, "deltaMush": build_delta_mush}


def group(kind):
    ng = bpy.data.node_groups.get(GROUPS[kind])
    if ng is not None and ng.bl_idname == 'GeometryNodeTree' and ng.get(VERSION_PROP) == VERSION:
        return ng
    if ng is not None:
        ng.name = GROUPS[kind] + ".old"
    return BUILDERS[kind]()


def kind_of(md):
    """"ffd_grid" / "ffd" / "softMod" / "shrinkWrap" / "wrap" for a modifier on this module's groups, else None."""
    if getattr(md, "type", None) != 'NODES' or md.node_group is None:
        return None
    for kind, name in GROUPS.items():
        if md.node_group.name == name or md.node_group.name.startswith(name + "."):
            return kind
    return None


# --- modifier inputs -------------------------------------------------------------------------------------------------

def ident(md, name):
    item = md.node_group.interface.items_tree.get(name) if md.node_group is not None else None
    return item.identifier if item is not None else None


def get(md, name):
    from .. import compat
    key = ident(md, name)
    return compat.gn_input_get(md, key) if key is not None else None


def set_(md, name, value):
    from .. import compat
    key = ident(md, name)
    if key is not None:
        compat.gn_input_set(md, key, value)
        md.id_data.update_tag()


def _weight_input(md, group_name):
    if group_name:
        from .. import compat
        compat.gn_input_attribute(md, ident(md, "Weight"), group_name)


def rename_group(md, old, new):
    """Inputs of Geometry Nodes modifier ``md`` that read vertex group ``old`` read ``new``."""
    from .. import compat
    if md.node_group is None:
        return
    for item in md.node_group.interface.items_tree:
        if getattr(item, "in_out", None) != 'INPUT' or item.item_type != 'SOCKET':
            continue
        key = item.identifier
        if compat.GN_INPUT_STRUCT:
            inp = getattr(md.properties.inputs, key, None)
            if inp is not None and getattr(inp, "type", None) == 'ATTRIBUTE' and inp.attribute_name == old:
                inp.attribute_name = new
        elif md.get(f"{key}_attribute_name") == old:
            md[f"{key}_attribute_name"] = new


def input_path(md, name):
    from .. import compat
    return f'modifiers["{bpy.utils.escape_identifier(md.name)}"].' + compat.gn_input_path(ident(md, name))


def _new(ob, name, kind):
    md = ob.modifiers.new(name, 'NODES')
    md.node_group = group(kind)
    return md


# --- ffd parts -----------------------------------------------------------------------------------------------------

def ffd_parts(ob, name):
    """(ffdNGrid, ffdNBernstein) of lattice node ``name`` on ``ob`` (None where missing)."""
    return ob.modifiers.get(name + FFD_GRID), ob.modifiers.get(name + FFD_POST)


def _drive_points(ob, md, lat):
    """The point counts of ``md`` follow the lattice data's (S / T / U Divisions edits)."""
    for sock, prop in (("Points U", "points_u"), ("Points V", "points_v"), ("Points W", "points_w")):
        fc = ob.driver_add(input_path(md, sock))
        drv = fc.driver
        drv.type = 'SCRIPTED'
        var = drv.variables.new()
        var.name = "n"
        var.type = 'SINGLE_PROP'
        var.targets[0].id_type = 'LATTICE'
        var.targets[0].id = lat
        var.targets[0].data_path = prop
        drv.expression = "n"


def add_ffd_parts(ob, lattice_md, lob, group_name):
    """Wrap kit Lattice modifier ``lattice_md`` (lattice object ``lob``) into Maya's Bernstein lattice: the lattice
    interpolates linearly, ``<ffd>Grid`` goes right before it and ``<ffd>Bernstein`` right after it."""
    lat = lob.data
    lat.interpolation_type_u = lat.interpolation_type_v = lat.interpolation_type_w = 'KEY_LINEAR'
    name = lattice_md.name
    rest = f".allset_ffd_{name}"
    pre = _new(ob, name + FFD_GRID, "ffd_grid")
    post = _new(ob, name + FFD_POST, "ffd")
    for md in (pre, post):
        md.show_in_editmode = lattice_md.show_in_editmode
        set_(md, "Lattice", lob)
        set_(md, "Points U", lat.points_u)
        set_(md, "Points V", lat.points_v)
        set_(md, "Points W", lat.points_w)
        set_(md, "Rest", rest)
        _drive_points(ob, md, lat)
    set_(pre, "Group", group_name or "")
    _weight_input(post, group_name)
    at = ob.modifiers.find(name)
    with bpy.context.temp_override(object=ob, active_object=ob):
        bpy.ops.object.modifier_move_to_index(modifier=pre.name, index=at)
        bpy.ops.object.modifier_move_to_index(modifier=post.name, index=at + 2)
    return pre, post


def rename_ffd_parts(ob, old, new):
    """Lattice node ``old`` renamed ``new``: its parts follow (names, kept-position attribute)."""
    for suffix in (FFD_GRID, FFD_POST):
        md = ob.modifiers.get(old + suffix)
        if md is not None:
            md.name = new + suffix
            set_(md, "Rest", f".allset_ffd_{new}")
            if suffix == FFD_GRID and get(md, "Group") == old:
                set_(md, "Group", new)


def is_part(md):
    """A hidden part of a kit lattice (ffdNGrid / ffdNBernstein)."""
    return kind_of(md) in ("ffd_grid", "ffd")


def keep_parts_together(ob):
    """Put each kit lattice's parts back right around its Lattice modifier (after a reorder)."""
    for md in list(ob.modifiers):
        if md.type != 'LATTICE':
            continue
        pre, post = ffd_parts(ob, md.name)
        with bpy.context.temp_override(object=ob, active_object=ob):
            if pre is not None and ob.modifiers.find(pre.name) != ob.modifiers.find(md.name) - 1:
                at = ob.modifiers.find(md.name)
                bpy.ops.object.modifier_move_to_index(modifier=pre.name,
                                                      index=at if ob.modifiers.find(pre.name) > at else at - 1)
            if post is not None and ob.modifiers.find(post.name) != ob.modifiers.find(md.name) + 1:
                at = ob.modifiers.find(md.name)
                bpy.ops.object.modifier_move_to_index(modifier=post.name,
                                                      index=at + 1 if ob.modifiers.find(post.name) > at else at)


# --- softMod -------------------------------------------------------------------------------------------------------

def add_soft_mod(ob, name, handle, group_name, radius, centre_world):
    """Kit softMod ``name`` on ``ob`` driven by ``handle`` (bound where the handle is now)."""
    md = _new(ob, name, "softMod")
    _weight_input(md, group_name)
    set_(md, "Handle", handle)
    set_(md, "Falloff Radius", float(radius))
    bind_soft_mod(md, centre_world)
    return md


def bind_soft_mod(md, centre_world=None):
    """Take the handle's transform now as the softMod's rest (and the falloff centre, world, if given)."""
    ob = md.id_data
    handle = get(md, "Handle")
    inv = ob.matrix_world.inverted_safe()
    if handle is not None:
        loc, rot, scale = (inv @ handle.matrix_world).decompose()
        set_(md, "Bind Location", loc)
        set_(md, "Bind Rotation", rot.to_euler('XYZ'))
        set_(md, "Bind Scale", scale)
    if centre_world is not None:
        set_(md, "Falloff Center", inv @ Vector(centre_world))


def handle_of(md):
    """The handle / target object a modifier of this module takes, or None."""
    kind = kind_of(md)
    if kind == "softMod":
        return get(md, "Handle")
    if kind in ("ffd", "ffd_grid"):
        return get(md, "Lattice")
    return None


def target_of(md):
    """The target / driver mesh of a kit shrinkWrap / wrap (any form), or None."""
    kind = kind_of(md)
    if kind == "shrinkWrap":
        return get(md, "Target")
    if kind == "wrap":
        return get(md, "Driver")
    return getattr(md, "target", None)


def inner_of(md):
    """The inner object of a kit shrinkWrap (Set Inner Object), or None."""
    if kind_of(md) != "shrinkWrap" or not get(md, "Use Inner Object"):
        return None
    return get(md, "Inner Object")


def set_inner(md, ob):
    """Give a kit shrinkWrap the inner object ``ob`` (None: none)."""
    set_(md, "Inner Object", ob)
    set_(md, "Use Inner Object", ob is not None)


def set_target(md, ob):
    """Point a kit shrinkWrap / wrap (any form) at ``ob`` (None: no target)."""
    kind = kind_of(md)
    if kind == "shrinkWrap":
        set_(md, "Target", ob)
    elif kind == "wrap":
        set_(md, "Driver", ob)
        bind_wrap(md)
    else:
        md.target = ob


# --- shrinkWrap ----------------------------------------------------------------------------------------------------

def copy_shrink_wrap(model, ob, group_name):
    """Kit shrinkWrap ``model``'s node on one more surface ``ob`` (same settings)."""
    md = _new(ob, model.name, "shrinkWrap")
    for _sname, stype, _d in SHRINK_WRAP_INPUTS:
        if stype != 'NodeSocketFloat' or _sname != "Weight":
            set_(md, _sname, get(model, _sname))
    _weight_input(md, group_name)
    return md


PROJECTIONS = {"Toward Inner Object": 0, "Toward Center": 1, "Parallel To Axes": 2, "Vertex Normals": 3,
               "Closest": 4}


def add_shrink_wrap(ob, name, target, group_name, values):
    md = _new(ob, name, "shrinkWrap")
    _weight_input(md, group_name)
    set_(md, "Target", target)
    for key, sock in (("projection", "Projection"), ("reverse", "Reverse"), ("bidirectional", "Bidirectional"),
                      ("along_x", "Along X"), ("along_y", "Along Y"), ("along_z", "Along Z"), ("offset", "Offset")):
        if key in values:
            v = values[key]
            set_(md, sock, PROJECTIONS.get(v, 0) if key == "projection" and isinstance(v, str) else v)
    return md


# --- wrap ----------------------------------------------------------------------------------------------------------

def _triangles(me):
    """[(v0, v1, v2)] of mesh ``me``: each polygon fanned from its corner 1 (a quad split along corners 1 - 3)."""
    tris = []
    for poly in me.polygons:
        vs = list(poly.vertices)
        if len(vs) < 3:
            continue
        vs = vs[1:] + vs[:1]
        for k in range(1, len(vs) - 1):
            tris.append((vs[0], vs[k], vs[k + 1]))
    return tris


def _frame(a, b, c):
    e1 = (b - a).normalized()
    n = (b - a).cross(c - a).normalized()
    return e1, n.cross(e1), n


def _barycentric(p, a, b, c):
    v0, v1, v2 = b - a, c - a, p - a
    d00, d01, d11 = v0.dot(v0), v0.dot(v1), v1.dot(v1)
    d20, d21 = v2.dot(v0), v2.dot(v1)
    den = d00 * d11 - d01 * d01
    if abs(den) < 1e-20:
        return 1.0, 0.0, 0.0
    v = (d11 * d20 - d01 * d21) / den
    w = (d00 * d21 - d01 * d20) / den
    return 1.0 - v - w, v, w


def bind_wrap(md, depsgraph=None):
    """Tie every point of the wrapped mesh to its nearest driver triangle (Maya's exclusive bind): point attributes
    ``<bind>_tri`` (vertex indices), ``_bary`` (barycentric weights), ``_off`` (offset in the triangle's frame),
    ``_on`` (1 = bound)."""
    ob = md.id_data
    drv = get(md, "Driver")
    prefix = get(md, "Bind")
    me = ob.data
    n = len(me.vertices)
    tri_a, bary_a, off_a, on_a = [0.0] * 3 * n, [0.0] * 3 * n, [0.0] * 3 * n, [0.0] * n
    if drv is not None and drv.type == 'MESH':
        depsgraph = depsgraph or bpy.context.evaluated_depsgraph_get()
        dme = drv.evaluated_get(depsgraph).to_mesh()
        try:
            # the driver's own space (the wrap follows its transform: offsets scale with it, like Maya)
            m = drv.matrix_world.inverted_safe() @ ob.matrix_world
            co = [v.co.copy() for v in dme.vertices]
            tris = _triangles(dme)
            if tris:
                bvh = BVHTree.FromPolygons(co, tris, all_triangles=True)
                # the points as they are where the wrap is in the stack (the modifiers before it)
                pts = _points_before(ob, md, depsgraph)
                for i, p in enumerate(pts):
                    p = m @ p
                    hit = bvh.find_nearest(p)
                    if hit[2] is None:
                        continue
                    t = tris[hit[2]]
                    a, b, c = co[t[0]], co[t[1]], co[t[2]]
                    l0, l1, l2 = _barycentric(hit[0], a, b, c)
                    e1, e2, nn = _frame(a, b, c)
                    o = p - (a * l0 + b * l1 + c * l2)
                    tri_a[3 * i:3 * i + 3] = t
                    bary_a[3 * i:3 * i + 3] = (l0, l1, l2)
                    off_a[3 * i:3 * i + 3] = (o.dot(e1), o.dot(e2), o.dot(nn))
                    on_a[i] = 1.0
        finally:
            drv.evaluated_get(depsgraph).to_mesh_clear()
    for suffix, dtype, data in (("_tri", 'FLOAT_VECTOR', tri_a), ("_bary", 'FLOAT_VECTOR', bary_a),
                                ("_off", 'FLOAT_VECTOR', off_a), ("_on", 'FLOAT', on_a)):
        aname = prefix + suffix
        att = me.attributes.get(aname)
        if att is not None and (att.data_type != dtype or att.domain != 'POINT'):
            me.attributes.remove(att)
            att = None
        if att is None:
            att = me.attributes.new(aname, dtype, 'POINT')
        att.data.foreach_set("vector" if dtype == 'FLOAT_VECTOR' else "value", data)
    me.update()


def _points_before(ob, md, depsgraph):
    """``ob``'s points (object space) as the modifiers before ``md`` leave them."""
    after = [m for m in ob.modifiers[ob.modifiers.find(md.name):] if m.show_viewport]
    for m in after:
        m.show_viewport = False
    try:
        depsgraph.update()
        ev = ob.evaluated_get(depsgraph)
        me = ev.to_mesh()
        pts = [v.co.copy() for v in me.vertices] if len(me.vertices) == len(ob.data.vertices) \
            else [v.co.copy() for v in ob.data.vertices]
        ev.to_mesh_clear()
    finally:
        for m in after:
            m.show_viewport = True
        depsgraph.update()
    return pts


def add_wrap(ob, name, driver, base, group_name):
    """Kit wrap ``name`` on ``ob`` following ``driver`` against its base copy ``base`` (bound now)."""
    md = _new(ob, name, "wrap")
    _weight_input(md, group_name)
    set_(md, "Driver", driver)
    set_(md, "Base", base)
    set_(md, "Bind", f".allset_wrap_{name}")
    bind_wrap(md)
    return md


def drop_bind(md):
    """Remove the bind attributes of kit wrap ``md`` (the node is going)."""
    me = getattr(md.id_data, "data", None)
    prefix = get(md, "Bind") if kind_of(md) == "wrap" else None
    if not prefix or me is None:
        return
    for suffix in ("_tri", "_bary", "_off", "_on"):
        att = me.attributes.get(prefix + suffix)
        if att is not None:
            me.attributes.remove(att)
