# SPDX-License-Identifier: GPL-3.0-or-later
"""MASH networks (Maya's procedural instancing / motion graphics plug-in) on Blender Geometry Nodes.

A network is Maya's chain Waiter <- node ... <- Distribute; its points go to a Repro mesh or an Instancer.

- **Waiter** (``MASH1``): a Point Cloud object that is not linked to any scene (Maya: a DG node, no DAG object). It
  keeps the network (``allset_mash_waiter``: JSON with the node chain, the input objects, the output and the
  connections), every MASH node attribute an artist set (custom properties ``"<node>.<attr>"``, keyable: their
  F-Curves are the waiter's) and, as its points, the network's output at the current frame: position (Blender axes),
  ``mash_quat`` / ``mash_scale`` (Blender instance rotation / scale), ``mash_obj`` (object index), ``mash_vis`` and the
  Maya values ``mash_position`` / ``mash_rotation`` (degrees) / ``mash_scale_maya`` / ``mash_id`` / ``mash_frame`` /
  ``mash_color`` / ``cs_<colour set>`` (Color node).
- **Output**: ``MASH1_ReproMesh`` (a mesh object, Maya's MASH_Repro output) or ``MASH1_Instancer`` (a Point Cloud
  object, Maya's instancer) with a Geometry Nodes modifier (``MASH1_Repro`` / ``MASH1_Instancer`` node group): Object
  Info of the waiter -> Delete Geometry (hidden points) -> Instance on Points of the network's objects (Pick Instance
  by ``mash_obj``, rotation / scale from the attributes) -> Realize Instances for the Repro mesh.
- **Engine**: ``evaluate`` runs the chain in Maya's space (centimetres, Y up, degrees) with the rules measured in
  Maya 2027.3 (parity 3900-3969, ``tools/gen_mash.py``); ``update`` writes the waiter's points. A frame change, a
  changed input object (falloff, initial-state locator, distribution mesh, guide) or an attribute edit re-runs it.

Nodes: Distribute (Linear, Radial, Spherical, Grid, Initial State, Mesh: Vertex / Face Centre / Edge / Voxel /
Scatter / Random *, Volume), Offset, Transform, Signal (Trigonometry; the noise types use Python's own random),
Color, ID, Time, Visibility, Delay, Strength (pass-through at defaults), Replicator, Orient (Aim at Target),
Random, Falloff (Sphere / Cube). Maya's random streams (Random node, Spherical / Volume / Scatter distributions,
random ID / colour) are its own generator: the kit's values are seeded but differ.
"""

import json
import math
import random

import bpy
from bpy.app.handlers import persistent
from mathutils import Euler, Matrix, Vector

from . import mash_defaults

WAITER_PROP = "allset_mash_waiter"
OUTPUT_PROP = "allset_mash_output"         # output object: its waiter's name
FALLOFF_PROP = "allset_mash_falloff"       # falloff object: the node it weights
NODE_LOC_PROP = "allset_mash_node_object"  # a locator a node made (MASH1_Influence_loc)

MAYA_XYZ = 'XZY'                           # Maya's default rotate order xyz in Blender's axes
C = Matrix.Rotation(math.pi / 2, 4, 'X')   # Maya axes -> Blender axes
C3 = C.to_3x3()
C_INV = C.inverted()

# Maya node name suffixes (MASH1_<suffix>)
SUFFIX = {"MASH_Id": "ID"}
TIMED = {"MASH_Offset", "MASH_Signal", "MASH_Curve", "MASH_Id", "MASH_Time", "MASH_Delay", "MASH_Strength",
         "MASH_Replicator", "MASH_Orient", "MASH_Python", "MASH_Dynamics", "MASH_Noise", "MASH_Trig"}
NODE_TYPES = ("MASH_Random", "MASH_Offset", "MASH_Transform", "MASH_Signal", "MASH_Curve", "MASH_Color", "MASH_Id",
              "MASH_Time", "MASH_Visibility", "MASH_Delay", "MASH_Strength", "MASH_Replicator", "MASH_Orient",
              "MASH_Influence", "MASH_Python", "MASH_Breakout", "MASH_Noise", "MASH_Trig", "MASH_Dynamics")
# node types the kit evaluates; the others pass the points through (listed, editable, not computed yet)
EVALUATED = {"MASH_Distribute", "MASH_Random", "MASH_Offset", "MASH_Transform", "MASH_Signal", "MASH_Color",
             "MASH_Id", "MASH_Time", "MASH_Visibility", "MASH_Delay", "MASH_Strength", "MASH_Replicator",
             "MASH_Orient", "MASH_Symmetry"}
SIGNAL_AXES = (1.0, 0.7, 0.3)     # Signal Trigonometry: X / Y / Z phase rates (Maya 2027.3, parity 3935 probe)

_STATE = {"busy": False, "sigs": {}}


# --- network storage ----------------------------------------------------------------------------------------------

def waiter_objects():
    if not bpy.data.pointclouds:            # every waiter is a Point Cloud object: no scan without one
        return []
    return [ob for ob in bpy.data.objects if ob.type == 'POINTCLOUD' and ob.get(WAITER_PROP)]


def waiters():
    return [ob.name for ob in waiter_objects()]


def waiter_object(name):
    ob = bpy.data.objects.get(name)
    return ob if ob is not None and ob.get(WAITER_PROP) else None


def network(w):
    ob = waiter_object(w) if isinstance(w, str) else w
    return json.loads(ob[WAITER_PROP]) if ob is not None else None


def save(w, net):
    ob = waiter_object(w) if isinstance(w, str) else w
    ob[WAITER_PROP] = json.dumps(net)


def node_names(net):
    return [n["name"] for n in net["nodes"]]


def find(name):
    """(waiter object, kind, node dict) of a MASH node name: kind 'waiter' / 'node' / 'output' / 'falloff'."""
    if not isinstance(name, str):
        return None
    name = name.rsplit("|", 1)[-1]
    for ob in waiter_objects():
        if ob.name == name:
            return ob, "waiter", {"name": name, "type": "MASH_Waiter"}
        net = network(ob)
        for n in net["nodes"]:
            if n["name"] == name:
                return ob, "node", n
        if net.get("output") == name:
            return ob, "output", {"name": name, "type": "MASH_Repro" if net["geometry"] == "Repro" else "instancer"}
        for owner, fos in net.get("falloffs", {}).items():
            for fo in fos:
                if name == fo + "Shape":       # the transform is a plain transform (Maya nodeType transform)
                    return ob, "falloff", {"name": fo + "Shape", "type": "MASH_Falloff", "object": fo,
                                           "owner": owner}
    return None


def node_type(name):
    f = find(name)
    return f[2]["type"] if f else None


def all_nodes():
    """Every MASH node name (non-DAG: waiters, chain nodes, Repro nodes)."""
    out = []
    for ob in waiter_objects():
        net = network(ob)
        out.append(ob.name)
        out += node_names(net)
        if net["geometry"] == "Repro":
            out.append(net["output"])
    return out


def _key(node, attr):
    return "%s.%s" % (node, attr)


def default(ntype, attr):
    d = mash_defaults.DEFAULTS.get(ntype, {})
    if attr in d:
        return d[attr]
    kids = mash_defaults.VECTORS.get(ntype, {}).get(attr)
    if kids:
        return [d.get(k, 0.0) for k in kids]
    return None


def has_attr(ntype, attr):
    return attr in mash_defaults.DEFAULTS.get(ntype, {}) or attr in mash_defaults.VECTORS.get(ntype, {}) or \
        attr in ("time",)


def _fcurve(ob, path):
    ad = ob.animation_data
    if ad is None or ad.action is None:
        return None
    from .. import compat
    for fc in compat.id_fcurves(ob):
        if fc.data_path == path:
            return fc
    return None


def get(node, attr, t=None, w=None):
    """A MASH node attribute's value (at frame ``t``: its F-Curve when keyed)."""
    f = find(node) if w is None else (w, "node", {"name": node, "type": _type_in(w, node)})
    if f is None:
        raise KeyError(node)
    ob, _kind, nd = f
    ntype = nd["type"]
    kids = mash_defaults.VECTORS.get(ntype, {}).get(attr)
    if kids:
        return [get(node, k, t, ob) for k in kids]
    key = _key(node, attr)
    if t is not None:
        fc = _fcurve(ob, '["%s"]' % key)
        if fc is not None:
            v = fc.evaluate(t)
            d = default(ntype, attr)
            return int(round(v)) if isinstance(d, int) and not isinstance(d, bool) else (
                bool(v >= 0.5) if isinstance(d, bool) else v)
    if key in ob.keys():
        v = ob[key]
        return list(v) if hasattr(v, "to_list") or isinstance(v, (list, tuple)) else v
    return default(ntype, attr)


def _type_in(ob, node):
    for n in network(ob)["nodes"]:
        if n["name"] == node:
            return n["type"]
    return "MASH_Waiter"


def set_value(node, attr, value):
    f = find(node)
    if f is None:
        raise KeyError(node)
    ob, _kind, nd = f
    kids = mash_defaults.VECTORS.get(nd["type"], {}).get(attr)
    if kids:
        vals = list(value)
        for k, v in zip(kids, vals):
            set_value(node, k, v)
        return
    d = default(nd["type"], attr)
    if isinstance(d, bool):
        value = bool(value)
    elif isinstance(d, int):
        value = int(round(value))
    elif isinstance(d, float):
        value = float(value)
    ob[_key(node, attr)] = value
    request_update(ob)


def key_value(node, attr, frame, value=None):
    """Set Key on a MASH attribute (an F-Curve on the waiter's custom property)."""
    ob, _kind, nd = find(node)
    if value is not None:
        set_value(node, attr, value)
    key = _key(node, attr)
    if key not in ob.keys():
        ob[key] = default(nd["type"], attr)
    if isinstance(ob[key], bool):
        ob[key] = int(ob[key])
    ob.keyframe_insert('["%s"]' % key, frame=frame)
    request_update(ob)


def keyed_attrs(ob):
    """[(node, attr)] the waiter's F-Curves key."""
    from .. import compat
    out = []
    if ob.animation_data is None or ob.animation_data.action is None:
        return out
    for fc in compat.id_fcurves(ob):
        p = fc.data_path
        if p.startswith('["') and p.endswith('"]') and "." in p:
            node, attr = p[2:-2].split(".", 1)
            out.append((node, attr))
    return out


def links(net, node, plug=None):
    """{plug: source object} connections into ``node`` (``plug`` given: that plug's source or None)."""
    out = {k: v for k, v in net.get("links", {}).items() if k.split(".", 1)[0] == node}
    return out.get("%s.%s" % (node, plug)) if plug is not None else out


def indexed_links(net, node, attr):
    out = []
    for k, v in net.get("links", {}).items():
        n, a = k.split(".", 1)
        if n == node and a.startswith(attr + "["):
            out.append((int(a[len(attr) + 1:-1]), v))
    return [v for _i, v in sorted(out)]


# --- Maya space helpers -------------------------------------------------------------------------------------------

def _k():
    from ..command_line import cmds_shim
    return cmds_shim.linear_factor()


def maya_matrix(ob):
    """Maya world matrix of a Blender object (Maya axes, centimetres)."""
    from ..command_line import cmds_shim
    m = C_INV @ cmds_shim.maya_world(ob) @ C
    k = _k()
    m = m.copy()
    for i in range(3):
        m[i][3] /= k
    return m


def euler_xyz(m3):
    """Maya rotate order xyz (degrees) of a 3x3 rotation in Maya axes (column vectors, M = Rz Ry Rx): Maya's
    branch, Y in [-90, 90]; at gimbal lock Z = 0."""
    m = m3.normalized() if hasattr(m3, "normalized") else m3
    sb = max(-1.0, min(1.0, -m[2][0]))
    b = math.asin(sb)
    if abs(math.cos(b)) > 1e-6:
        a = math.atan2(m[2][1], m[2][2])
        c = math.atan2(m[1][0], m[0][0])
    else:
        c = 0.0
        a = math.atan2(-m[1][2], m[1][1])
    return Vector((math.degrees(a), math.degrees(b), math.degrees(c)))


def rot_matrix(deg):
    return Euler([math.radians(a) for a in deg], 'XYZ').to_matrix()


def _clamp01(x):
    return 0.0 if x < 0.0 else 1.0 if x > 1.0 else x


# --- falloffs -----------------------------------------------------------------------------------------------------

def falloff_weights(ob, net, node, pos, t):
    fos = net.get("falloffs", {}).get(node)
    if not fos:
        return None
    ws = [0.0] * len(pos)
    for fo in fos:
        fob = bpy.data.objects.get(fo)
        if fob is None:
            continue
        shape = fo + "Shape"
        m = maya_matrix(fob)
        try:
            inv = m.inverted()
        except ValueError:
            continue
        inner = float(_falloff_attr(ob, shape, "innerRadius", t))
        kind = int(_falloff_attr(ob, shape, "falloffShape", t))
        invert = bool(_falloff_attr(ob, shape, "invertFalloff", t))
        for i, p in enumerate(pos):
            lp = inv @ Vector(p)
            if kind == 2:       # Cube: the largest local coordinate, linear
                r = max(abs(lp.x), abs(lp.y), abs(lp.z))
            else:               # Sphere: squared distance
                r = lp.length_squared
            w = 1.0 if r <= inner else _clamp01(1.0 - (r - inner) / max(1e-9, 1.0 - inner))
            if invert:
                w = 1.0 - w
            ws[i] = max(ws[i], w)
    return ws


def _falloff_attr(ob, shape, attr, t):
    key = _key(shape, attr)
    if t is not None:
        fc = _fcurve(ob, '["%s"]' % key)
        if fc is not None:
            return fc.evaluate(t)
    if key in ob.keys():
        return ob[key]
    return mash_defaults.DEFAULTS["MASH_Falloff"].get(attr, 0.0)


# --- engine ---------------------------------------------------------------------------------------------------------

class Points:
    __slots__ = ("pos", "rot", "scale", "id", "vis", "obj", "color", "frame", "cs")

    def __init__(self, n):
        self.pos = [Vector((0.0, 0.0, 0.0)) for _ in range(n)]
        self.rot = [Vector((0.0, 0.0, 0.0)) for _ in range(n)]
        self.scale = [Vector((1.0, 1.0, 1.0)) for _ in range(n)]
        self.id = list(range(n))
        self.vis = [1.0] * n
        self.obj = [0] * n
        self.color = [Vector((0.0, 0.0, 0.0)) for _ in range(n)]
        self.frame = [0.0] * n
        self.cs = {}

    def __len__(self):
        return len(self.pos)

    def copy(self):
        p = Points(0)
        p.pos = [v.copy() for v in self.pos]
        p.rot = [v.copy() for v in self.rot]
        p.scale = [v.copy() for v in self.scale]
        p.id, p.vis, p.obj, p.frame = list(self.id), list(self.vis), list(self.obj), list(self.frame)
        p.color = [v.copy() for v in self.color]
        p.cs = {k: [v.copy() for v in vs] for k, vs in self.cs.items()}
        return p


def _mesh_data(ob):
    """(positions, angle-weighted vertex normals, faces, edges) of a mesh object in Maya world space."""
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        m = maya_matrix(ob)
        k = _k()
        mw = ob.matrix_world
        pts = [(C_INV @ (mw @ v.co)) / k for v in me.vertices]
        pts = [Vector(p) for p in pts]
        faces = [list(p.vertices) for p in me.polygons]
        edges = [tuple(e.vertices) for e in me.edges]
        layer = me.uv_layers.active
        uvs = [[tuple(layer.uv[li].vector) for li in p.loop_indices] for p in me.polygons] if layer else None
    finally:
        ev.to_mesh_clear()
    del m
    fn = []
    for f in faces:
        n = Vector((0.0, 0.0, 0.0))
        for i in range(len(f)):
            n += pts[f[i]].cross(pts[f[(i + 1) % len(f)]])
        fn.append(n.normalized() if n.length > 0 else Vector((0.0, 1.0, 0.0)))
    vn = [Vector((0.0, 0.0, 0.0)) for _ in pts]
    ef = {}
    for fi, f in enumerate(faces):
        for i, v in enumerate(f):
            a = pts[f[(i + 1) % len(f)]] - pts[v]
            b = pts[f[i - 1]] - pts[v]
            if a.length > 0 and b.length > 0:
                vn[v] += fn[fi] * a.angle(b)
            e = tuple(sorted((v, f[(i + 1) % len(f)])))
            ef.setdefault(e, []).append(fi)
    vn = [n.normalized() if n.length > 0 else Vector((0.0, 1.0, 0.0)) for n in vn]
    # Maya's surface tangents: the gradient of U at each face corner (from the corner's two edges), summed per
    # vertex and per face (parity 3914, 3916, 3994: exact to 1e-7)
    vt = [Vector((0.0, 0.0, 0.0)) for _ in pts]
    ft = [Vector((0.0, 0.0, 0.0)) for _ in faces]
    if uvs is not None:
        for fi, f in enumerate(faces):
            m = len(f)
            for k, v in enumerate(f):
                a = pts[f[(k + 1) % m]] - pts[v]
                b = pts[f[k - 1]] - pts[v]
                nn = a.cross(b)
                if nn.length < 1e-12:
                    continue
                da = uvs[fi][(k + 1) % m][0] - uvs[fi][k][0]
                db = uvs[fi][k - 1][0] - uvs[fi][k][0]
                try:
                    g = Matrix((a, b, nn)).inverted() @ Vector((da, db, 0.0))
                except ValueError:
                    continue
                vt[v] += g
                ft[fi] += g
    return pts, vn, faces, edges, fn, ef, vt, ft


def _perimeter_centre(vs):
    """Maya MASH's face centre: the centroid of the face's outline (edge midpoints weighted by edge length)."""
    c, total = Vector((0.0, 0.0, 0.0)), 0.0
    for i, a in enumerate(vs):
        b = vs[(i + 1) % len(vs)]
        ln = (b - a).length
        c += (a + b) / 2 * ln
        total += ln
    return c / total if total else sum(vs, Vector()) / len(vs)


def frame_from_normal(n, tangent=None, up=Vector((0.0, 1.0, 0.0))):
    """Maya MASH's frame on a surface point (rotate xyz degrees): Y = normal, Z = minus the U tangent (the summed
    gradient of U) made perpendicular to the normal, X = Y x Z. Without UVs: Z = normal x up."""
    y = n.normalized()
    z = None
    if tangent is not None and tangent.length > 1e-12:
        z = -(tangent - tangent.dot(y) * y)
        if z.length < 1e-9:
            z = None
    if z is None:
        z = y.cross(up)
        if z.length < 1e-6:
            z = y.cross(Vector((0.0, 0.0, -1.0)))
    z.normalize()
    x = y.cross(z)
    return euler_xyz(Matrix((x, y, z)).transposed())


def _distribute(ob, net, nd, t):
    name = nd["name"]

    def g(a):
        return get(name, a, t, ob)
    arr = int(g("arrangement"))
    n = max(0, int(g("pointCount")))
    rnd = random.Random(int(g("seed")))
    if arr == 6:              # Grid
        gx, gy, gz = (max(1, int(g(a))) for a in ("gridx", "gridy", "gridz"))
        ax, ay, az = (float(g(a)) for a in ("gridAmplitudeX", "gridAmplitudeY", "gridAmplitudeZ"))
        pts = Points(gx * gy * gz)
        i = 0
        for yi in range(gy):
            for zi in range(gz):
                for xi in range(gx):
                    x = -ax / 2 + (xi * ax / (gx - 1) if gx > 1 else ax / 2)
                    z = -az / 2 + (zi * az / (gz - 1) if gz > 1 else az / 2)
                    y = yi * ay / (gy - 1) if gy > 1 else 0.0
                    pts.pos[i] = Vector((x, y, z))
                    i += 1
        return pts
    if arr == 7:              # Initial State: the connected objects' world matrices, in turn
        mats = [bpy.data.objects.get(s) for s in indexed_links(net, name, "initialStateMatrix")]
        mats = [maya_matrix(o) for o in mats if o is not None]
        pts = Points(n)
        for i in range(n if mats else 0):
            m = mats[i % len(mats)]
            loc, rot, sca = m.decompose()
            pts.pos[i] = Vector(loc)
            pts.rot[i] = euler_xyz(rot.to_matrix())
            pts.scale[i] = Vector(sca)
        return pts
    if arr == 4:              # Mesh
        return _mesh_distribute(ob, net, name, g, n, rnd)
    pts = Points(n)
    if arr == 2:              # Radial
        rad, ang = float(g("radialRadius")), float(g("radialAngle"))
        for i in range(n):
            a = math.radians(ang * i / n) if n else 0.0
            pts.pos[i] = Vector((rad * math.sin(a), rad * math.cos(a), 0.0))
            pts.rot[i] = Vector((0.0, 0.0, -math.degrees(a)))
    elif arr == 3:            # Spherical (Maya's own random directions: seeded, values differ)
        rad = float(g("radialRadius"))
        for i in range(n):
            z = rnd.uniform(-1.0, 1.0)
            a = rnd.uniform(0.0, 2 * math.pi)
            r = math.sqrt(max(0.0, 1 - z * z))
            pts.pos[i] = Vector((rad * r * math.cos(a), rad * z, rad * r * math.sin(a)))
    elif arr == 9:            # Volume (random)
        size = float(g("volumeSize"))
        for i in range(n):
            pts.pos[i] = Vector([rnd.uniform(-size, size) for _ in range(3)])
    elif arr == 1:            # Linear
        amp = Vector((float(g("amplitudeX")), float(g("amplitudeY")), float(g("amplitudeZ"))))
        for i in range(n):
            ti = i / (n - 1) if n > 1 else 0.0
            pts.pos[i] = amp * ti - (amp / 2 if g("centerLinearDistribution") else Vector())
    else:                     # inPositionPP / Paint Effects: no source here
        return Points(0)
    if arr == 1:              # the Rotate / Scale amounts ramp Linear points only (Radial / Grid ignore them)
        _amounts(pts, g)
    return pts


def _amounts(pts, g):
    """Distribute's Rotate / Scale amounts, ramped over the points (first 0, last the full amount)."""
    rot = Vector((float(g("rotateX")), float(g("rotateY")), float(g("rotateZ"))))
    sca = Vector((float(g("scaleX")), float(g("scaleY")), float(g("scaleZ"))))
    n = len(pts)
    if rot.length == 0 and sca.length == 0:
        return
    for i in range(n):
        ti = i / (n - 1) if n > 1 else 0.0
        pts.rot[i] = pts.rot[i] + rot * ti
        pts.scale[i] = pts.scale[i] + sca * ti


def _mesh_distribute(ob, net, name, g, n, rnd):
    src = links(net, name, "inputMesh")
    mob = bpy.data.objects.get(src) if src else None
    if mob is None or mob.type != 'MESH':
        return Points(0)
    pts_w, vn, faces, edges, fn, ef, vt, ft = _mesh_data(mob)
    mode = int(g("meshType"))
    calc = bool(g("calcRotation"))
    if mode == 6:             # Voxel: cells of voxelDensity over the bounding box (x, then y, then z)
        size = float(g("voxelDensity"))
        lo = Vector([min(p[i] for p in pts_w) for i in range(3)])
        hi = Vector([max(p[i] for p in pts_w) for i in range(3)])
        cnt = [max(1, math.ceil((hi[i] - lo[i]) / size - 1e-6)) for i in range(3)]
        out = Points(cnt[0] * cnt[1] * cnt[2])
        i = 0
        for xi in range(cnt[0]):
            for yi in range(cnt[1]):
                for zi in range(cnt[2]):
                    out.pos[i] = lo + Vector(((xi + 0.5) * size, (yi + 0.5) * size, (zi + 0.5) * size))
                    i += 1
        return out
    out = Points(n)
    items = []
    if mode in (2, 3):        # Vertex / Random Vertex
        items = [(pts_w[v], (vn[v], vt[v])) for v in range(len(pts_w))]
    elif mode in (4, 5):      # Face Centre / Random Face Centre
        items = [(_perimeter_centre([pts_w[v] for v in f]), (fn[fi], ft[fi])) for fi, f in enumerate(faces)]
    elif mode in (8, 9):      # Edge / Random Edge: Y along the edge (second vertex to first), Z the surface normal
        for e in edges:
            a, b = pts_w[e[0]], pts_w[e[1]]
            fs = ef.get(tuple(sorted(e)), [])
            nrm = sum((fn[f] for f in fs), Vector())
            nrm = nrm.normalized() if nrm.length else Vector((0.0, 1.0, 0.0))
            y = (a - b).normalized()
            x = y.cross(nrm).normalized()
            z = x.cross(y)
            items.append(((a + b) / 2, Matrix((x, y, z)).transposed()))
    else:                     # Scatter / UV / selection set: random surface points (Maya's stream differs)
        tri = []
        for fi, f in enumerate(faces):
            for j in range(1, len(f) - 1):
                tri.append((f[0], f[j], f[j + 1], fi))
        for _ in range(n):
            a, b, c, fi = tri[rnd.randrange(len(tri))]
            u, v = rnd.random(), rnd.random()
            if u + v > 1:
                u, v = 1 - u, 1 - v
            items.append((pts_w[a] + (pts_w[b] - pts_w[a]) * u + (pts_w[c] - pts_w[a]) * v, fn[fi]))
    if not items:
        return Points(0)
    if mode in (2, 4, 8) and n > len(items):      # Maya: never more points than vertices / faces / edges
        n = len(items)
        out = Points(n)
    order = list(range(len(items)))
    if mode in (3, 5, 9):
        order = [rnd.randrange(len(items)) for _ in range(n)]
    for i in range(n):
        p, o = items[order[i % len(order)]]
        out.pos[i] = Vector(p)
        if calc:
            out.rot[i] = euler_xyz(o) if isinstance(o, Matrix) else frame_from_normal(*o) if isinstance(o, tuple) \
                else frame_from_normal(o)
    return out


def _apply(ob, net, nd, pts, t, prefix_eval):
    name, ntype = nd["name"], nd["type"]

    def g(a):
        return get(name, a, t, ob)
    if has_attr(ntype, "enable") and not g("enable"):
        return pts
    n = len(pts)
    w = falloff_weights(ob, net, name, pts.pos, t)
    ws = w if w is not None else [1.0] * n
    if ntype == "MASH_Offset":
        typ = int(g("offsetType"))
        po = Vector(g("positionOffset"))
        ro = Vector(g("rotationOffset"))
        so = Vector(g("scaleOffset"))
        for i in range(n):
            k = ws[i]
            if typ == 2:      # Multiply
                pts.pos[i] = Vector([a * (1 + (b - 1) * k) for a, b in zip(pts.pos[i], po)])
                pts.rot[i] = Vector([a * (1 + (b - 1) * k) for a, b in zip(pts.rot[i], ro)])
                pts.scale[i] = Vector([a * (1 + (b - 1) * k) for a, b in zip(pts.scale[i], so)])
            elif typ == 4:    # Overwrite
                pts.pos[i] = pts.pos[i].lerp(po, k)
                pts.rot[i] = pts.rot[i].lerp(ro, k)
                pts.scale[i] = pts.scale[i].lerp(so, k)
            else:             # Offset
                pts.pos[i] = pts.pos[i] + po * k
                pts.rot[i] = pts.rot[i] + ro * k
                pts.scale[i] = pts.scale[i] + so * k
    elif ntype == "MASH_Transform":
        tr = Vector(g("positionAmount"))
        rd = Vector(g("rotationAmount"))
        sc = Vector(g("scaleAmount"))
        rm = rot_matrix(rd)
        for i in range(n):
            k = ws[i]
            s = Vector((1, 1, 1)).lerp(sc, k)
            r = rot_matrix(rd * k) if k != 1 else rm
            p = pts.pos[i]
            pts.pos[i] = r @ Vector((p.x * s.x, p.y * s.y, p.z * s.z)) + tr * k
            pts.rot[i] = pts.rot[i] + rd * k
            pts.scale[i] = Vector((pts.scale[i].x * s.x, pts.scale[i].y * s.y, pts.scale[i].z * s.z))
    elif ntype == "MASH_Signal":
        _signal(pts, g, ws, t)
    elif ntype == "MASH_Random":
        rnd = random.Random(int(g("randomSeed")))
        amp_p = Vector((g("positionX"), g("positionY"), g("positionZ")))
        amp_r = Vector((g("rotationX"), g("rotationY"), g("rotationZ")))
        amp_s = Vector((g("scaleX"), g("scaleY"), g("scaleZ")))
        for i in range(n):
            k = ws[i]
            pts.pos[i] = pts.pos[i] + Vector([a * rnd.uniform(-1, 1) for a in amp_p]) * k
            pts.rot[i] = pts.rot[i] + Vector([a * rnd.uniform(-1, 1) for a in amp_r]) * k
            if g("uniformRandom"):
                s = rnd.uniform(-1, 1)
                pts.scale[i] = pts.scale[i] + amp_s * s * k
            else:
                pts.scale[i] = pts.scale[i] + Vector([a * rnd.uniform(-1, 1) for a in amp_s]) * k
    elif ntype == "MASH_Color":
        col = Vector(g("color"))
        cs = "cs_" + str(g("colorSetName") or "colorSet")
        arr = pts.cs.setdefault(cs, [Vector((0.0, 0.0, 0.0)) for _ in range(n)])
        for i in range(n):
            arr[i] = arr[i].lerp(col, ws[i])
    elif ntype == "MASH_Id":
        typ = int(g("idtype"))
        num = max(1, int(g("numObjects")))
        rnd = random.Random(int(g("time") or 0))
        for i in range(n):
            if typ == 5:
                pts.obj[i] = int(g("fixed"))
            elif typ == 1:
                pts.obj[i] = pts.id[i] % num
            else:
                pts.obj[i] = rnd.randrange(num)
    elif ntype == "MASH_Time":
        off = float(g("timeOffset"))
        for i in range(n):
            pts.frame[i] = float(t if t is not None else bpy.context.scene.frame_current) + off
    elif ntype == "MASH_Visibility":
        rev = bool(g("reverse"))
        for i in range(n):
            vis = ws[i] > 0.5
            if rev:
                vis = not vis
            pts.vis[i] = pts.vis[i] if vis else 0.0
    elif ntype == "MASH_Delay":
        step = float(g("timeStep"))
        off = float(g("offset"))
        cur = float(t if t is not None else bpy.context.scene.frame_current)
        cache = {}
        for i in range(n):
            ti = cur - (step * pts.id[i] + off) * ws[i]
            if abs(ti - cur) < 1e-9:
                continue
            src = cache.get(ti)
            if src is None:
                src = cache[ti] = prefix_eval(ti)
            if i < len(src):
                if g("enablePosition"):
                    pts.pos[i] = src.pos[i].copy()
                if g("enableRotation"):
                    pts.rot[i] = src.rot[i].copy()
                if g("enableScale"):
                    pts.scale[i] = src.scale[i].copy()
    elif ntype == "MASH_Replicator":
        reps = max(0, int(g("replicants")))
        op = Vector((g("offsetPositionX"), g("offsetPositionY"), g("offsetPositionZ")))
        orot = Vector((g("rotatePointsX"), g("rotatePointsY"), g("rotatePointsZ")))
        osc = Vector((g("scalePointsX"), g("scalePointsY"), g("scalePointsZ")))
        base = pts.copy()
        for k in range(1, reps + 1):
            # copy k: the points scaled and turned about the origin by k / replicants of the amounts, then moved
            f = k / reps
            rm = rot_matrix(orot * f)
            sc = Vector((1, 1, 1)) + osc * f
            for i in range(len(base)):
                p = base.pos[i]
                pts.pos.append(rm @ Vector((p.x * sc.x, p.y * sc.y, p.z * sc.z)) + op * k)
                pts.rot.append(base.rot[i] + orot * f)
                pts.scale.append(base.scale[i].copy())
                pts.vis.append(base.vis[i])
                pts.obj.append(base.obj[i])
                pts.color.append(base.color[i].copy())
                pts.frame.append(base.frame[i])
                for cs, vals in pts.cs.items():
                    vals.append(base.cs[cs][i].copy())
        pts.id = list(range(len(pts.pos)))
    elif ntype == "MASH_Strength":
        ps, rs, ss = Vector(g("positionStrength")), Vector(g("rotationStrength")), Vector(g("scaleStrength"))
        for i in range(n):
            pts.pos[i] = Vector([a * b for a, b in zip(pts.pos[i], ps)])
            pts.rot[i] = Vector([a * b for a, b in zip(pts.rot[i], rs)])
            pts.scale[i] = Vector([1 + (a - 1) * b for a, b in zip(pts.scale[i], ss)])
    elif ntype == "MASH_Symmetry":
        plane = links(net, name, "mirrorPlane")
        pob = bpy.data.objects.get(plane) if plane else None
        m = maya_matrix(pob) if pob is not None else Matrix()
        nrm = (m.to_3x3() @ Vector((0.0, 0.0, 1.0))).normalized()
        org = m.to_translation()
        base = pts.copy()
        for i in range(len(base)):
            p = base.pos[i]
            pts.pos.append(p - 2 * (p - org).dot(nrm) * nrm)
            r = base.rot[i]
            pts.rot.append(Vector((-r.x, -r.y, r.z)) if abs(nrm.z) > 0.999 else r.copy())
            pts.scale.append(base.scale[i].copy())
            pts.vis.append(base.vis[i])
            pts.obj.append(base.obj[i])
            pts.color.append(base.color[i].copy())
            pts.frame.append(base.frame[i])
            for cs, vals in pts.cs.items():
                vals.append(base.cs[cs][i].copy())
        pts.id = list(range(len(pts.pos)))
    elif ntype == "MASH_Orient":
        mode = int(g("orientMode"))
        if mode == 2:         # Aim at Target: Y at the target, X = up x aim
            tgt = Vector(g("targetInput"))
            up = Vector(g("upVector"))
            for i in range(n):
                aim = tgt - pts.pos[i]
                if aim.length < 1e-9:
                    continue
                y = aim.normalized()
                x = up.cross(y)
                if x.length < 1e-6:
                    rot = Vector((0.0, 0.0, 0.0)) if y.dot(up) > 0 else Vector((180.0, 0.0, 0.0))
                else:
                    x.normalize()
                    z = x.cross(y)
                    rot = euler_xyz(Matrix((x, y, z)).transposed())
                pts.rot[i] = pts.rot[i].lerp(rot, ws[i]) if ws[i] != 1 else rot
    return pts


def _signal(pts, g, ws, t):
    typ = int(g("signalType"))
    n = len(pts)
    cur = float(t if t is not None else bpy.context.scene.frame_current)
    amp_p = Vector((g("positionX"), g("positionY"), g("positionZ")))
    amp_r = Vector((g("rotationX"), g("rotationY"), g("rotationZ")))
    amp_s = Vector((g("scaleX"), g("scaleY"), g("scaleZ")))
    if typ != 4:
        # 4D / looping / fBm / curl noise: Maya's noise functions are its own (seeded stand-in values)
        rnd = random.Random(int(cur * 1000))
        vals = [[rnd.uniform(-1, 1) for _ in range(3)] for _ in range(n)]
    else:
        step = float(g("stepAmount")) if g("enableStep") else 0.0
        scale = float(g("signalScale"))
        base = 0.1 * float(g("timeScale")) * cur
        modes = [int(g(a)) for a in ("trigonometryModeX", "trigonometryModeY", "trigonometryModeZ")]
        fns = {1: math.sin, 2: math.cos, 3: math.tan}
        vals = []
        for i in range(n):
            row = []
            for ax in range(3):
                ph = step / 10.0 * SIGNAL_AXES[ax] * (pts.id[i] + 1) * scale + base
                row.append(fns.get(modes[ax], math.sin)(ph))
            vals.append(row)
    uni = bool(g("uniformScale"))
    for i in range(n):
        k = ws[i]
        v = Vector(vals[i])
        pts.pos[i] = pts.pos[i] + Vector((amp_p.x * v.x, amp_p.y * v.y, amp_p.z * v.z)) * k
        pts.rot[i] = pts.rot[i] + Vector((amp_r.x * v.x, amp_r.y * v.y, amp_r.z * v.z)) * k
        if uni:
            s = amp_s.x * v.x * k
            pts.scale[i] = pts.scale[i] + Vector((s, s, s))
        else:
            pts.scale[i] = pts.scale[i] + Vector((amp_s.x * v.x, amp_s.y * v.y, amp_s.z * v.z)) * k


def evaluate(w, frame=None):
    """The network's points at ``frame`` (Points, Maya space)."""
    ob = waiter_object(w) if isinstance(w, str) else w
    net = network(ob)
    t = float(frame if frame is not None else bpy.context.scene.frame_current + bpy.context.scene.frame_subframe)
    return _run(ob, net, len(net["nodes"]), t)


def _run(ob, net, upto, t):
    pts = Points(0)
    nodes = net["nodes"][:upto]
    for k, nd in enumerate(nodes):
        if nd["type"] == "MASH_Distribute":
            pts = _distribute(ob, net, nd, t)
            continue
        if nd["type"] not in EVALUATED:
            continue
        pts = _apply(ob, net, nd, pts, t, lambda tt, k=k: _run(ob, net, k, tt))
    return pts


# --- the waiter's points (what Geometry Nodes instances) ----------------------------------------------------------

def _set_attr(pc, name, kind, flat, key):
    a = pc.attributes.get(name)
    if a is not None and (a.data_type != kind or a.domain != 'POINT'):
        pc.attributes.remove(a)
        a = None
    if a is None:
        a = pc.attributes.new(name, kind, 'POINT')
    a.data.foreach_set(key, flat)


def write_points(ob, pts):
    pc = ob.data
    n = len(pts)
    if len(pc.points) != n:
        pc.resize(n)
    k = _k()
    pos_bl, quat, sca = [], [], []
    for i in range(n):
        p = C3 @ pts.pos[i] * k
        pos_bl += [p.x, p.y, p.z]
        r = C3 @ rot_matrix(pts.rot[i]) @ C3.inverted()
        q = r.to_quaternion()
        quat += [q.w, q.x, q.y, q.z]
        s = pts.scale[i]
        sca += [s.x, s.z, s.y]
    if n:
        pc.attributes["position"].data.foreach_set("vector", pos_bl)
        _set_attr(pc, "mash_quat", 'QUATERNION', quat, "value")
        _set_attr(pc, "mash_scale", 'FLOAT_VECTOR', sca, "vector")
        _set_attr(pc, "mash_obj", 'INT', list(pts.obj), "value")
        _set_attr(pc, "mash_vis", 'FLOAT', list(pts.vis), "value")
        _set_attr(pc, "mash_id", 'INT', list(pts.id), "value")
        _set_attr(pc, "mash_frame", 'FLOAT', list(pts.frame), "value")
        _set_attr(pc, "mash_position", 'FLOAT_VECTOR', [c for v in pts.pos for c in v], "vector")
        _set_attr(pc, "mash_rotation", 'FLOAT_VECTOR', [c for v in pts.rot for c in v], "vector")
        _set_attr(pc, "mash_scale_maya", 'FLOAT_VECTOR', [c for v in pts.scale for c in v], "vector")
        _set_attr(pc, "mash_color", 'FLOAT_VECTOR', [c for v in pts.color for c in v], "vector")
        for cs, vals in pts.cs.items():
            _set_attr(pc, cs, 'FLOAT_VECTOR', [c for v in vals for c in v], "vector")
    pc.update_tag()
    ob.update_tag()


def update(w=None):
    """Re-run the network(s) at the current frame and give Geometry Nodes the points."""
    if _STATE["busy"]:
        return
    _STATE["busy"] = True
    try:
        for ob in ([waiter_object(w)] if isinstance(w, str) else [w] if w is not None else waiter_objects()):
            if ob is None:
                continue
            write_points(ob, evaluate(ob))
            out = output_object(ob.name)
            if out is not None:
                out.update_tag()
    finally:
        _STATE["busy"] = False


def request_update(ob):
    update(ob)


def points(w, frame=None):
    """Maya values of the network's points at ``frame`` as the Geometry Nodes output carries them (the dump)."""
    ob = waiter_object(w)
    scene = bpy.context.scene
    if frame is not None and frame != scene.frame_current + scene.frame_subframe:
        scene.frame_set(int(frame), subframe=frame - int(frame))
    update(ob)
    pc = ob.data
    n = len(pc.points)

    def vec(name):
        a = pc.attributes.get(name)
        if a is None or not n:
            return [[0.0, 0.0, 0.0] for _ in range(n)]
        flat = [0.0] * (3 * n)
        a.data.foreach_get("vector", flat)
        return [flat[3 * i:3 * i + 3] for i in range(n)]

    def num(name, kind=float):
        a = pc.attributes.get(name)
        if a is None or not n:
            return [kind(0)] * n
        flat = [kind(0)] * n
        a.data.foreach_get("value", flat)
        return [float(x) for x in flat]
    out = {"position": vec("mash_position"), "rotation": vec("mash_rotation"), "scale": vec("mash_scale_maya"),
           "id": num("mash_id", int), "visibility": num("mash_vis"), "objectIndex": num("mash_obj", int),
           "frame": num("mash_frame"), "color": vec("mash_color")}
    for a in pc.attributes:
        if a.name.startswith("cs_"):
            out[a.name] = vec(a.name)
    return out


# --- output (Geometry Nodes) ------------------------------------------------------------------------------------------

def output_object(w):
    net = network(w)
    if net is None:
        return None
    return bpy.data.objects.get(net.get("output_object") or "")


def output_type(w):
    net = network(w)
    return "MASH_Repro" if net["geometry"] == "Repro" else "instancer"


def output_node(w):
    return network(w)["output"]


def build_tree(w):
    """(Re)build the output's Geometry Nodes group: waiter points -> visible -> Instance on Points -> (Realize)."""
    ob = waiter_object(w)
    net = network(ob)
    out = output_object(w)
    tree_name = net["output"]
    ng = bpy.data.node_groups.get(tree_name)
    if ng is None or ng.bl_idname != 'GeometryNodeTree':
        ng = bpy.data.node_groups.new(tree_name, 'GeometryNodeTree')
        ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
        ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    ng["allset_mash_tree"] = ob.name
    ng.nodes.clear()
    N, L = ng.nodes, ng.links
    gi = N.new('NodeGroupInput')
    gi.location = (-900, 0)
    go = N.new('NodeGroupOutput')
    go.location = (800, 0)
    info = N.new('GeometryNodeObjectInfo')
    info.name = info.label = "MASH Waiter"
    info.transform_space = 'ORIGINAL'
    info.inputs['Object'].default_value = ob
    info.location = (-700, 200)
    vis = N.new('GeometryNodeInputNamedAttribute')
    vis.data_type = 'FLOAT'
    vis.inputs['Name'].default_value = "mash_vis"
    vis.location = (-700, -100)
    cmp_ = N.new('FunctionNodeCompare')
    cmp_.data_type = 'FLOAT'
    cmp_.operation = 'LESS_THAN'
    cmp_.inputs[1].default_value = 0.5
    cmp_.location = (-500, -100)
    L.new(vis.outputs['Attribute'], cmp_.inputs[0])
    dele = N.new('GeometryNodeDeleteGeometry')
    dele.domain = 'POINT'
    dele.location = (-300, 200)
    L.new(info.outputs['Geometry'], dele.inputs['Geometry'])
    L.new(cmp_.outputs['Result'], dele.inputs['Selection'])
    g2i = N.new('GeometryNodeGeometryToInstance')
    g2i.location = (-300, -250)
    for k, name in enumerate(reversed(net["objects"])):      # multi-input links list the newest first
        src = bpy.data.objects.get(name)
        if src is None:
            continue
        oi = N.new('GeometryNodeObjectInfo')
        oi.name = oi.label = "MASH Object %s" % name
        oi.transform_space = 'ORIGINAL'
        oi.inputs['Object'].default_value = src
        oi.location = (-600, -300 - 150 * k)
        L.new(oi.outputs['Geometry'], g2i.inputs['Geometry'])
    iop = N.new('GeometryNodeInstanceOnPoints')
    iop.location = (0, 100)
    iop.inputs['Pick Instance'].default_value = True
    pts_out = dele.outputs['Geometry']
    if net["geometry"] == "Repro":
        # Maya's Repro mesh lists the copies object by object (object index order, then point order)
        oidx = N.new('GeometryNodeInputNamedAttribute')
        oidx.data_type = 'INT'
        oidx.inputs['Name'].default_value = "mash_obj"
        oidx.location = (-300, 350)
        bysrc = N.new('GeometryNodeSortElements')
        bysrc.domain = 'POINT'
        bysrc.location = (-150, 250)
        L.new(pts_out, bysrc.inputs['Geometry'])
        L.new(oidx.outputs['Attribute'], bysrc.inputs['Sort Weight'])
        pts_out = bysrc.outputs['Geometry']
    L.new(pts_out, iop.inputs['Points'])
    L.new(g2i.outputs['Instances'], iop.inputs['Instance'])
    for sock, attr, kind in (('Instance Index', "mash_obj", 'INT'), ('Rotation', "mash_quat", 'QUATERNION'),
                             ('Scale', "mash_scale", 'FLOAT_VECTOR')):
        na = N.new('GeometryNodeInputNamedAttribute')
        na.data_type = kind
        na.inputs['Name'].default_value = attr
        na.location = (-250, -500 - 120 * len(N))
        L.new(na.outputs['Attribute'], iop.inputs[sock])
    last = iop.outputs['Instances']
    if net["geometry"] == "Repro":
        rz = N.new('GeometryNodeRealizeInstances')
        rz.location = (350, 100)
        L.new(last, rz.inputs['Geometry'])
        # Maya's Repro mesh numbers its edges as its faces' corners meet them: sort the edges by their first corner
        idx = N.new('GeometryNodeInputIndex')
        idx.location = (350, -250)
        coe = N.new('GeometryNodeCornersOfEdge')
        coe.location = (500, -150)
        L.new(idx.outputs['Index'], coe.inputs['Weights'])
        srt = N.new('GeometryNodeSortElements')
        srt.domain = 'EDGE'
        srt.location = (550, 100)
        L.new(rz.outputs['Geometry'], srt.inputs['Geometry'])
        L.new(coe.outputs['Corner Index'], srt.inputs['Sort Weight'])
        last = srt.outputs['Geometry']
    L.new(last, go.inputs[0])
    md = out.modifiers.get(tree_name)
    if md is None:
        md = out.modifiers.new(tree_name, 'NODES')
    md.node_group = ng
    return ng


def _new_waiter(name):
    pc = bpy.data.pointclouds.new(name)
    pc.resize(0)
    ob = bpy.data.objects.new(name, pc)
    ob.use_fake_user = True          # not linked to a scene (Maya's waiter is no DAG object): kept with the file
    return ob


def unique(name):
    from ..command_line import cmds_nodes
    try:
        return cmds_nodes.unique_node_name(name)
    except Exception:
        base, i = name.rstrip("0123456789"), 1
        while bpy.data.objects.get(name) is not None or find(name) is not None:
            name = "%s%d" % (base, i)
            i += 1
        return name


def _taken(name):
    return bpy.data.objects.get(name) is not None or find(name) is not None or \
        bpy.data.meshes.get(name) is not None


def _unique(name):
    if not _taken(name):
        return name
    base = name.rstrip("0123456789")
    i = 1
    while _taken("%s%d" % (base, i)):
        i += 1
    return "%s%d" % (base, i)


def _network_name(name):
    """Maya: a network called 'MASH1' (or the default 'MASH Network') gets the first free MASH<n>."""
    if not name or name == "MASH Network" or " " in name:
        base = "MASH" if not name or name == "MASH Network" else name.replace(" ", "_")
        i = 1
        while _taken("%s%d" % (base, i)):
            i += 1
        return "%s%d" % (base, i)
    return _unique(name)


def create_network(objects, name=None, geometry="Repro", style=0):
    """Create MASH Network: waiter, Distribute and the Repro mesh / Instancer for ``objects`` (Maya: their
    transforms are hidden; several objects get an ID node and one point each)."""
    from ..command_line import cmds_shim
    wname = _network_name(name)
    if geometry not in ("Repro", "Instancer"):
        geometry = "Repro"
    ob = _new_waiter(wname)
    net = {"nodes": [{"name": wname + "_Distribute", "type": "MASH_Distribute"}], "objects": list(objects),
           "geometry": geometry, "links": {}, "falloffs": {}}
    if geometry == "Repro":
        net["output"] = wname + "_Repro"
        net["output_object"] = wname + "_ReproMesh"
        me = bpy.data.meshes.new(wname + "_ReproMeshShape")
        out = bpy.data.objects.new(wname + "_ReproMesh", me)
    else:
        net["output"] = net["output_object"] = wname + "_Instancer"
        out = bpy.data.objects.new(wname + "_Instancer", bpy.data.pointclouds.new(wname + "_InstancerData"))
        out["allset_no_shape"] = True
    out[OUTPUT_PROP] = wname
    out.rotation_mode = MAYA_XYZ
    bpy.context.scene.collection.objects.link(out)
    save(ob, net)
    if style:
        ob[_key(wname + "_Distribute", "arrangement")] = int(style)
    if len(objects) > 1:
        ob[_key(wname + "_Distribute", "pointCount")] = len(objects)
        idn = wname + "_ID"
        net["nodes"].append({"name": idn, "type": "MASH_Id"})
        save(ob, net)
        ob[_key(idn, "numObjects")] = len(objects)
    for name_ in objects:
        src = bpy.data.objects.get(name_)
        if src is not None:
            try:
                cmds_shim.setAttr(name_ + ".visibility", False)
            except Exception:
                src.hide_viewport = True
    build_tree(wname)
    update(ob)
    return wname


def add_node(w, ntype):
    ob = waiter_object(w)
    net = network(ob)
    suffix = SUFFIX.get(ntype, ntype[5:] if ntype.startswith("MASH_") else ntype)
    name = _unique("%s_%s" % (ob.name, suffix))
    net["nodes"].append({"name": name, "type": ntype})
    save(ob, net)
    if ntype == "MASH_Influence":       # Maya makes a first guide locator and connects it
        from ..command_line import cmds_shim
        loc = cmds_shim.spaceLocator(name=name + "_loc")[0]
        lob = bpy.data.objects.get(loc)
        if lob is not None:
            lob[NODE_LOC_PROP] = name
        net = network(ob)
        net["links"]["%s.guideMatrices[0]" % name] = loc
        save(ob, net)
    if ntype == "MASH_Id":
        ob[_key(name, "numObjects")] = max(1, len(net["objects"]))
    if ntype == "MASH_Symmetry":       # Maya makes a 10 x 10 mirror plane facing Z
        from ..command_line import cmds_shim
        plane = cmds_shim.polyPlane(name="mirrorPlane1", w=10, h=10, sx=1, sy=1, ax=(0, 0, 1))[0]
        pob = bpy.data.objects.get(plane)
        if pob is not None:
            pob[NODE_LOC_PROP] = name
        net = network(ob)
        net["links"]["%s.mirrorPlane" % name] = plane
        save(ob, net)
    update(ob)
    return name


def remove_node(node):
    """Delete a chain node (MASH Editor > Delete): its values, keys, links and falloffs go with it."""
    ob, _kind, nd = find(node)
    net = network(ob)
    net["nodes"] = [n for n in net["nodes"] if n["name"] != node]
    net["links"] = {k: v for k, v in net.get("links", {}).items() if k.split(".", 1)[0] != node}
    for fo in net.get("falloffs", {}).pop(node, []):
        f = bpy.data.objects.get(fo)
        if f is not None:
            bpy.data.objects.remove(f)
    for k in [k for k in ob.keys() if k.startswith(node + ".")]:
        del ob[k]
    from .. import compat
    if ob.animation_data is not None and ob.animation_data.action is not None:
        for fc in [fc for fc in compat.id_fcurves(ob) if fc.data_path.startswith('["%s.' % node)]:
            try:
                ob.animation_data.action.fcurves.remove(fc)
            except (AttributeError, RuntimeError):
                pass
    save(ob, net)
    update(ob)


def add_falloff(node):
    """Node.addFalloff: a Falloff_<node> transform (sphere, radius 1) weighting ``node``; returns its shape."""
    ob, _kind, nd = find(node)
    net = network(ob)
    name = _unique("Falloff_%s" % node)
    fo = bpy.data.objects.new(name, None)
    fo.empty_display_type = 'SPHERE'
    fo.empty_display_size = _k()
    fo[FALLOFF_PROP] = node
    fo["allset_shape_name"] = name + "Shape"
    fo["allset_shape_type"] = "MASH_Falloff"
    fo.rotation_mode = MAYA_XYZ
    bpy.context.scene.collection.objects.link(fo)
    net.setdefault("falloffs", {}).setdefault(node, []).append(name)
    save(ob, net)
    update(ob)
    return name + "Shape"


def falloffs_of(node):
    f = find(node)
    if f is None:
        return []
    return [fo + "Shape" for fo in network(f[0]).get("falloffs", {}).get(node, [])]


def connect(src_object, plug):
    """``src_object`` (a transform / shape name) drives the MASH plug ``node.attr[i]``."""
    node, attr = plug.split(".", 1)
    ob, _kind, nd = find(node)
    net = network(ob)
    net.setdefault("links", {})[plug] = src_object
    save(ob, net)
    update(ob)


def mesh_distribute(w, mesh, mode=1):
    ob = waiter_object(w)
    net = network(ob)
    d = net["nodes"][0]["name"]
    net.setdefault("links", {})["%s.inputMesh" % d] = mesh
    save(ob, net)
    ob[_key(d, "arrangement")] = 4
    ob[_key(d, "meshType")] = int(mode)
    update(ob)


def switch_geometry(w):
    """Utilities > Switch MASH Geometry Type: Repro <-> Instancer (a new output object, the old one removed)."""
    ob = waiter_object(w)
    net = network(ob)
    old = output_object(w)
    tree = bpy.data.node_groups.get(net["output"])
    if old is not None:
        data = old.data
        bpy.data.objects.remove(old)
        if data is not None and data.users == 0:
            if isinstance(data, bpy.types.Mesh):
                bpy.data.meshes.remove(data)
            else:
                bpy.data.pointclouds.remove(data)
    if tree is not None:
        bpy.data.node_groups.remove(tree)
    geo = "Instancer" if net["geometry"] == "Repro" else "Repro"
    net["geometry"] = geo
    if geo == "Repro":
        net["output"] = ob.name + "_Repro"
        net["output_object"] = ob.name + "_ReproMesh"
        out = bpy.data.objects.new(net["output_object"], bpy.data.meshes.new(ob.name + "_ReproMeshShape"))
    else:
        net["output"] = net["output_object"] = ob.name + "_Instancer"
        out = bpy.data.objects.new(net["output_object"], bpy.data.pointclouds.new(ob.name + "_InstancerData"))
        out["allset_no_shape"] = True
    out[OUTPUT_PROP] = ob.name
    out.rotation_mode = MAYA_XYZ
    bpy.context.scene.collection.objects.link(out)
    save(ob, net)
    build_tree(ob.name)
    update(ob)
    return net["output"]


def rename_network(w, prefix):
    """Network.rename: every node's ``<waiter>`` prefix becomes ``prefix`` (the waiter is ``prefix``)."""
    ob = waiter_object(w)
    net = network(ob)
    old = ob.name

    def rn(n):
        return prefix + n[len(old):] if n.startswith(old) else n
    vals = {k: ob[k] for k in list(ob.keys()) if "." in k and not k.startswith("_")}
    for k in vals:
        del ob[k]
    for k, v in vals.items():
        n, a = k.split(".", 1)
        ob[_key(rn(n), a)] = v
    for nd in net["nodes"]:
        nd["name"] = rn(nd["name"])
    net["links"] = {rn(k.split(".", 1)[0]) + "." + k.split(".", 1)[1]: v for k, v in net["links"].items()}
    net["falloffs"] = {rn(k): v for k, v in net.get("falloffs", {}).items()}
    out = output_object(w)
    tree = bpy.data.node_groups.get(net["output"])
    net["output"] = rn(net["output"])
    net["output_object"] = rn(net["output_object"])
    ob.name = prefix
    ob.data.name = prefix
    if out is not None:
        out.name = net["output_object"]
        out[OUTPUT_PROP] = prefix
        if out.type == 'MESH':
            out.data.name = net["output_object"] + "Shape"
        for md in out.modifiers:
            if md.name == (tree.name if tree else None):
                md.name = net["output"]
    if tree is not None:
        tree.name = net["output"]
    save(ob, net)
    return prefix


def delete_network(w):
    ob = waiter_object(w)
    if ob is None:
        return
    net = network(ob)
    out = output_object(w)
    if out is not None:
        bpy.data.objects.remove(out)
    tree = bpy.data.node_groups.get(net["output"])
    if tree is not None:
        bpy.data.node_groups.remove(tree)
    for fos in net.get("falloffs", {}).values():
        for fo in fos:
            f = bpy.data.objects.get(fo)
            if f is not None:
                bpy.data.objects.remove(f)
    pc = ob.data
    bpy.data.objects.remove(ob)
    if pc is not None and pc.users == 0:
        bpy.data.pointclouds.remove(pc)


def mesh_from_points(w):
    """Utilities > Create Mesh from MASH Points: a mesh of the network's visible points (meshFromPoints1)."""
    ob = waiter_object(w)
    pts = evaluate(ob)
    name = _unique("meshFromPoints1")
    me = bpy.data.meshes.new(_unique("meshFromPointsShape1"))
    k = _k()
    verts = [tuple(C3 @ pts.pos[i] * k) for i in range(len(pts)) if pts.vis[i]]
    # Maya: a strip of triangles through the points in order (i + 2, i + 1, i), UV set map1 without UVs
    faces = [(i + 2, i + 1, i) for i in range(len(verts) - 2)]
    edges, seen = [], set()
    for f in faces:
        for j in range(3):
            e = (f[j], f[(j + 1) % 3])
            if tuple(sorted(e)) not in seen:
                seen.add(tuple(sorted(e)))
                edges.append(e)
    me.from_pydata(verts, edges, faces)
    me.update()
    if faces:
        import bmesh
        from . import uv_modify
        me.uv_layers.new(name="map1", do_init=False)
        bm = bmesh.new()
        bm.from_mesh(me)
        uv_modify.mark_unmapped(bm, bm.loops.layers.uv["map1"], list(bm.faces))
        bm.to_mesh(me)
        bm.free()
    mob = bpy.data.objects.new(name, me)
    mob.rotation_mode = MAYA_XYZ
    bpy.context.scene.collection.objects.link(mob)
    return name


# --- selection ------------------------------------------------------------------------------------------------------

def select_mash(names, add=False):
    """Make the MASH nodes ``names`` (waiters are Blender objects outside the scene) Maya's selection."""
    from ..command_line import cmds_nodes, cmds_shim
    keep = list(cmds_nodes.extra_selection()) if add else []
    if not add:
        cmds_shim.select(clear=True)       # also drops hidden objects the kit keeps picked
    items = keep + [n for n in names if n not in keep]
    cmds_nodes._EXTRA["items"] = items
    cmds_nodes._EXTRA["sig"] = cmds_nodes._selection_signature()
    cmds_nodes._EXTRA["order"] = (list(items), list(items))


# --- history (Maya listHistory of the Repro mesh) -------------------------------------------------------------------

def chain_history(ob):
    """Maya's listHistory order for a Repro mesh: the Repro node, the waiter, the nodes newest first (``time1``
    after the first node driven by time, a node's animation curves after the nodes upstream of it), the
    Distribute's mesh history, then the network objects' history."""
    net = network(ob)
    out = [(net["output"], "MASH_Repro"), (ob.name, "MASH_Waiter")]
    seen_time = False
    curves = []
    keyed = keyed_attrs(ob)
    for nd in reversed(net["nodes"]):
        out.append((nd["name"], nd["type"]))
        if nd["type"] == "MASH_Distribute":
            continue
        if nd["type"] in TIMED and not seen_time:
            out.append(("time1", "time"))
            seen_time = True
        curves = [("%s_%s" % (n, a), "animCurveTU") for n, a in keyed if n == nd["name"]] + curves
    if not seen_time and any(net.get("falloffs", {}).get(nd["name"]) for nd in net["nodes"]):
        out.append(("time1", "time"))
    out += curves
    return out


def history(ob, out):
    """history_nodes hook: a Repro mesh's MASH upstream replaces the Geometry Nodes modifier's entry."""
    node = ob.get(NODE_LOC_PROP) if hasattr(ob, "get") else None
    if node and ob.type == 'MESH' and find(node) is not None:
        # a Symmetry node's mirror plane: Maya lists the node in the plane's history
        return list(out) + ([(node, "MASH_Symmetry", ob, "A:" + node, None, None)]
                            if all(e[0] != node for e in out) else [])
    w = ob.get(OUTPUT_PROP) if hasattr(ob, "get") else None
    if not w or waiter_object(w) is None:
        return out
    wob = waiter_object(w)
    net = network(wob)
    mine = {net["output"]}
    kept = [e for e in out if e[0] not in mine]
    names = {e[0] for e in kept}
    add = []
    for n, t in chain_history(wob):
        if n not in names:
            add.append((n, t, ob, "A:" + n, None, None))
            names.add(n)
    tail = []
    from ..marking import rmb_nodes
    d = links(net, net["nodes"][0]["name"], "inputMesh")
    srcs = ([d] if d else []) + list(net["objects"])
    for s in srcs:
        sob = bpy.data.objects.get(s)
        if sob is None:
            continue
        for e in rmb_nodes.input_nodes(sob):
            if e[0] not in names:
                tail.append(tuple(e))
                names.add(e[0])
    return add + kept + tail


# --- handlers -------------------------------------------------------------------------------------------------------

def _input_signature(ob):
    net = network(ob)
    objs = list(net.get("links", {}).values())
    for fos in net.get("falloffs", {}).values():
        objs += fos
    sig = []
    for name in objs:
        o = bpy.data.objects.get(name)
        if o is not None:
            sig.append((name, tuple(round(x, 7) for row in o.matrix_world for x in row)))
            if o.type == 'MESH':
                sig.append((name, len(o.data.vertices), tuple(round(c, 6) for c in o.data.vertices[0].co)
                            if len(o.data.vertices) else ()))
    sig.append(tuple(sorted((k, str(ob[k])) for k in ob.keys() if "." in k)))
    return tuple(sig)


@persistent
def _on_frame(scene, depsgraph=None):
    if waiter_objects():
        update()


@persistent
def _on_depsgraph(scene, depsgraph):
    if _STATE["busy"] or not (depsgraph.id_type_updated('OBJECT') or depsgraph.id_type_updated('MESH')):
        return
    obs = waiter_objects()
    if not obs:
        return
    for ob in obs:
        sig = _input_signature(ob)
        if _STATE["sigs"].get(ob.name) != sig:
            _STATE["sigs"][ob.name] = sig
            from .. import update_summary
            update_summary.wrote()          # a declared reporter: it writes the waiter's points
            update(ob)


@persistent
def _on_load(*_args):
    _STATE["sigs"].clear()
    if waiter_objects():
        update()


def register_handlers():
    for lst, fn in ((bpy.app.handlers.frame_change_pre, _on_frame),
                    (bpy.app.handlers.depsgraph_update_post, _on_depsgraph),
                    (bpy.app.handlers.load_post, _on_load)):
        if fn not in lst:
            lst.append(fn)


def unregister_handlers():
    for lst, fn in ((bpy.app.handlers.frame_change_pre, _on_frame),
                    (bpy.app.handlers.depsgraph_update_post, _on_depsgraph),
                    (bpy.app.handlers.load_post, _on_load)):
        if fn in lst:
            lst.remove(fn)
