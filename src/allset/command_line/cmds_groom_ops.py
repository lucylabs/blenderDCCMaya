# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, XGen Interactive Groom (tag groom; parity scenarios 4000-4049, values from Maya 2027.3).

A Maya interactive groom description (``xgmSplineDescription`` shape under its transform) is a Blender hair
**Curves** object: the transform is the object, the shape its Curves data (``<name>_Shape``). The node network behind
it (``<name>_base`` xgmSplineBase, the ``scale`` / ``sculpt`` modifiers Maya makes with it, any ``xgmModifier*`` or
``xgmCurveToSpline`` node added later) is kept as data nodes in the scene (``NODES_PROP``, JSON) and evaluated here,
in Maya space, into the Curves points:

- ``xgmCreateSplineDescription`` (Generate > Create Interactive Groom Splines; ``-name`` required): count = world
  area x density rounded half up, CVs evenly spaced along the root's interpolated normal (``-length``, ``-cvCount``);
  ``-width`` is the base's initWidth, ``-widthScale`` the shape's width (0.1 when not given). Without
  ``-createDefaultHair`` the description has no splines. Maya bakes the base splines at creation: later setAttr of
  initLength / cvCount / generatorSeed doesn't change them. Root placement uses Blender's random generator with the
  seed (Maya's own generator can't be reproduced: parity rows LIMIT), the hair shader is a ``hairPhysicalShader<N>``
  material (Principled Hair BSDF).
- Modifiers, evaluated bottom (base) to top (the node feeding the shape's ``inSplineData``): Scale (length x scale x
  mask), Cut (Amount: the length minus amount; Percentage: minus the percentage; at least Min Remain Length, never
  below 0; Redistribute CVs spreads the CVs evenly over what is left, else CVs past the cut sit on the cut point),
  Displacement (the whole spline moved (displacement + offset) x scale along the root normal), Noise (Blender's
  noise, not XGen's: LIMIT), Clump / Collision / Linear Wire / Guide / Sculpt (no change without clump maps, colliders,
  wires, guides or sculpt layers, like headless Maya). ``mute`` skips a modifier.
- ``xgmCurveToSpline`` (Curve to Spline modifier): the connected NURBS curves replace the splines; a cubic curve's CVs
  are the spline CVs, other degrees are resampled evenly (curve CVs + 1 points).
- ``xgmRebuildSplineDescription -cvCount`` (``-cvMode global``; Maya refuses fewer than 4 CVs and "unitLength"),
  ``xgmSplineBaseDensityScaleChangeCmd -value`` (the base made again at density x value), ``xgmSplineQuery``,
  ``xgmSplineGeometryConvert`` (Generate > Convert Interactive Groom to Polygons: ``<desc>_convert`` group, card
  meshes ``polySurface<N>``, 2 vertices per CV, UVs u 1 / 0, v along the spline; the card faces Maya's current camera,
  here a side vector perpendicular to the root normal; guide / strip joints not built yet).
- createNode / connectAttr / setAttr / getAttr / listAttr / nodeType / objExists / ls -type / delete / listHistory of
  these nodes (listHistory walks inputs depth-first like Maya: Curve to Spline lists time1, the base and its mesh,
  then the spline input).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import json
import math
import random

import bpy
from mathutils import Vector, noise

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["createNode", "getAttr", "setAttr", "listAttr", "connectAttr", "nodeType", "objExists", "ls", "delete",
            "listHistory"]
_NEW = ["xgmCreateSplineDescription", "xgmSplineQuery", "xgmRebuildSplineDescription",
        "xgmSplineBaseDensityScaleChangeCmd", "xgmSplineGeometryConvert", "xgmSplineSetCurrentDescription"]
__all__ = _WRAPPED + _NEW
MEL_PROCS = ()

_BASE = {}
NODES_PROP = "allset_groom_nodes"       # scene: JSON {node: {type, attrs, in, desc, ...}}
SHAPE_TYPE = "xgmSplineDescription"
SHADER_TYPE = "hairPhysicalShader"
TYPE_PROP = "allset_type"                # operators/material.py TYPE_PROP

# default attribute values (Maya 2027.3, read with getAttr in mayapy; parity goldens 4000-4042)
DEFAULTS = {
    "xgmSplineBase": {"resolution": [3.0], "densityMultiplier": 1.0, "densityMask": 1.0, "generatorSeed": 0,
                      "interpolate": True, "interpFrom": 0, "interpSmoothness": 0.0, "initLength": 1.0,
                      "initWidth": 1.0, "cvCount": 5, "transferMode": False, "transferModeAlignToNormal": False,
                      "transferModeMappingType": 0},
    "xgmModifierSculpt": {"mute": False, "activeTweak": 1, "mask": 1.0, "transferMode": False,
                          "transferModeAlignToNormal": False, "transferModeMappingType": 0},
    "xgmModifierScale": {"mute": False, "mask": 1.0, "scale": 1.0},
    "xgmModifierCut": {"mute": False, "cutMode": 0, "mask": 1.0, "amount": 0.0, "percentage": 10.0,
                       "minRemainLength": 0.0, "redistributingCV": True},
    "xgmModifierDisplacement": {"mute": False, "displacement": 0.0, "vectorDisplacement0": 0.0,
                                "vectorDisplacement1": 0.0, "vectorDisplacement2": 0.0, "coordsys": 1, "scale": 1.0,
                                "base": 0.0, "offset": 0.0, "bump": 0.0},
    "xgmModifierNoise": {"mute": False, "mask": 1.0, "frequency": 1.0, "magnitude": 1.0, "correlation": 0.0,
                         "preserveLength": 0.0, "live": True},
    "xgmModifierClump": {"mute": False, "mask": 1.0, "clump": 1.0, "clumpVolumize": False, "clumpVariance": 0.0,
                         "preserveLength": 0.0, "pointDensity": 1.0, "pointDensityMask": 1.0, "pointRandomness": 1.0,
                         "pointSeed": 0, "useInputPoints": False, "autoUpdate": True, "radiusVariance": 0.5,
                         "updateClumpMap": True, "mapSubdLevel": 3, "useControlMap": False,
                         "customControlMapR": 1.0, "customControlMapG": 1.0, "customControlMapB": 1.0,
                         "controlMaskR": 1.0, "controlMaskG": 1.0, "controlMaskB": 1.0, "previewColor": False,
                         "flatness": 0.0, "offset": 0.0, "curl": 0.0, "orient": 0.0, "copy": 0.0,
                         "copyVariance": 0.0, "cut": 0.0, "noise": 0.0, "noiseFrequency": 0.0,
                         "noiseCorrelation": 0.0},
    "xgmModifierCollision": {"mute": False, "mask": 1.0, "collisionDistance": 0.01, "meshSampling": 5,
                             "resolveType": 0, "iterations": 5, "sigma": 1, "deformationPreserved": False},
    "xgmModifierLinearWire": {"mute": False, "mask": 1.0, "magnitude": 1.0, "smoothness": 0.0, "breakage": 0.0,
                              "transferMode": False, "transferModeAlignToNormal": False,
                              "transferModeMappingType": 0},
    "xgmModifierGuide": {"mute": False, "mask": 1.0, "magnitude": 1.0, "blend": 0.0, "useRegionMap": False,
                         "regionMask": 1.0, "regionMapR": 1.0, "regionMapG": 1.0, "regionMapB": 1.0,
                         "previewColor": False},
    "xgmCurveToSpline": {"useMayaCurve": True, "mute": False, "useAlembicCurve": False, "startFrame": 0.0,
                         "endFrame": 0.0, "time": 1.0, "speed": 1.0, "offset": 0.0, "cycleType": 0,
                         "alignToNormal": True},
}
SHAPE_DEFAULTS = {"width": 0.1, "widthTaper": 0.0, "widthTaperStart": 0.0}
MODIFIER_TYPES = tuple(t for t in DEFAULTS if t.startswith("xgmModifier"))
MSG_NAME = "The -name argument is not specified or not found."
MSG_CV = "CV count should not be less than 4 ."


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


# --- the node store ----------------------------------------------------------------------------------------------------

def _nodes():
    scene = bpy.context.scene
    try:
        data = json.loads(scene.get(NODES_PROP, "{}"))
    except (TypeError, ValueError):
        data = {}
    return data if isinstance(data, dict) else {}


def _save(data):
    bpy.context.scene[NODES_PROP] = json.dumps(data)


def _short(name):
    return str(name).rsplit("|", 1)[-1]


def descriptions():
    """The scene's groom description objects (Curves objects made by xgmCreateSplineDescription)."""
    return [ob for ob in bpy.context.scene.objects if ob.type == 'CURVES' and ob.data is not None
            and ob.data.get("allset_groom") is not None]


def _desc_object(name):
    """The description object of a transform or shape name, else None."""
    short = _short(name).split(".")[0]
    for ob in descriptions():
        if ob.name == short or ob.data.name == short:
            return ob
    return None


def _shape_attrs(ob):
    try:
        vals = json.loads(ob.data.get("allset_groom", "{}"))
    except (TypeError, ValueError):
        vals = {}
    out = dict(SHAPE_DEFAULTS)
    out.update(vals.get("attrs", {}))
    return out, vals


def _set_shape(ob, vals):
    ob.data["allset_groom"] = json.dumps(vals)


def _taken():
    from . import cmds_nodes
    return cmds_nodes._all_names() | set(_nodes())


def _unique(name):
    from . import cmds_nodes
    return cmds_nodes.unique_node_name(name, _taken())


# --- Maya <-> Blender space --------------------------------------------------------------------------------------------

def _to_bl(p):
    return _shim.from_maya(p) * _shim.linear_factor()


def _to_maya(v):
    k = _shim.linear_factor()
    return [c / k for c in _shim.to_maya(v)]


def _dir_to_maya(v):
    return list(_shim.to_maya(v))


# --- generation --------------------------------------------------------------------------------------------------------

def _triangles(mesh_ob):
    """World triangles of the evaluated mesh in Maya space: [(a, b, c, na, nb, nc, area)]."""
    dg = bpy.context.evaluated_depsgraph_get()
    ev = mesh_ob.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        me.calc_loop_triangles()
        mw = ev.matrix_world
        nmat = mw.to_3x3().inverted_safe().transposed()
        cn = me.corner_normals
        out = []
        for tri in me.loop_triangles:
            pts = [Vector(_to_maya(mw @ me.vertices[v].co)) for v in tri.vertices]
            nrm = []
            for li in tri.loops:
                n = nmat @ Vector(cn[li].vector)
                nrm.append(Vector(_dir_to_maya(n)).normalized())
            area = (pts[1] - pts[0]).cross(pts[2] - pts[0]).length / 2.0
            out.append((pts[0], pts[1], pts[2], nrm[0], nrm[1], nrm[2], area))
        return out
    finally:
        ev.to_mesh_clear()


def _generate(mesh_ob, density, length, cv_count, seed):
    """Base splines on ``mesh_ob``: [{"pts", "n"}] in Maya space."""
    tris = _triangles(mesh_ob)
    total = sum(t[6] for t in tris)
    count = int(math.floor(total * density + 0.5))
    rng = random.Random(seed)
    cum, acc = [], 0.0
    for t in tris:
        acc += t[6]
        cum.append(acc)
    out = []
    for _i in range(count):
        r = rng.random() * total
        lo, hi = 0, len(cum) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if cum[mid] < r:
                lo = mid + 1
            else:
                hi = mid
        a, b, c, na, nb, nc, _area = tris[lo]
        u, v = rng.random(), rng.random()
        if u + v > 1.0:
            u, v = 1.0 - u, 1.0 - v
        w = 1.0 - u - v
        p = a * w + b * u + c * v
        n = (na * w + nb * u + nc * v).normalized()
        out.append({"pts": [list(p + n * (length * i / (cv_count - 1))) for i in range(cv_count)], "n": list(n)})
    return out


def _arc(pts):
    out = [0.0]
    for p, q in zip(pts, pts[1:]):
        out.append(out[-1] + (Vector(q) - Vector(p)).length)
    return out


def _at(pts, arc, s):
    """Point at arc length ``s`` along the polyline."""
    if s <= 0.0 or len(pts) == 1:
        return list(pts[0])
    for i in range(1, len(pts)):
        if arc[i] >= s:
            seg = arc[i] - arc[i - 1]
            t = 0.0 if seg <= 0 else (s - arc[i - 1]) / seg
            return list(Vector(pts[i - 1]).lerp(Vector(pts[i]), t))
    return list(pts[-1])


def _resample(pts, n, upto=None):
    arc = _arc(pts)
    end = arc[-1] if upto is None else upto
    return [_at(pts, arc, end * i / (n - 1)) for i in range(n)]


def _cut(rec, sp):
    a = rec["attrs"]
    pts = sp["pts"]
    arc = _arc(pts)
    length = arc[-1]
    if int(a.get("cutMode", 0)) == 1:
        keep = length * (1.0 - float(a.get("percentage", 10.0)) / 100.0 * float(a.get("mask", 1.0)))
    else:
        keep = length - float(a.get("amount", 0.0)) * float(a.get("mask", 1.0))
    keep = min(length, max(keep, float(a.get("minRemainLength", 0.0)), 0.0))
    if a.get("redistributingCV", True):
        new = _resample(pts, len(pts), keep)
    else:
        new = [list(p) if s <= keep else _at(pts, arc, keep) for p, s in zip(pts, arc)]
    return dict(sp, pts=new)


def _apply(rec, splines):
    t, a = rec["type"], rec.get("attrs", {})
    if a.get("mute"):
        return splines
    if t == "xgmModifierScale":
        f = float(a.get("scale", 1.0)) * float(a.get("mask", 1.0))
        return [dict(sp, pts=[list(Vector(sp["pts"][0]) + (Vector(p) - Vector(sp["pts"][0])) * f)
                              for p in sp["pts"]]) for sp in splines]
    if t == "xgmModifierCut":
        return [_cut(rec, sp) for sp in splines]
    if t == "xgmModifierDisplacement":
        d = (float(a.get("displacement", 0.0)) + float(a.get("offset", 0.0))) * float(a.get("scale", 1.0))
        return [dict(sp, pts=[list(Vector(p) + Vector(sp["n"]) * d) for p in sp["pts"]]) for sp in splines]
    if t == "xgmModifierNoise":
        mag, freq = float(a.get("magnitude", 1.0)) * float(a.get("mask", 1.0)), float(a.get("frequency", 1.0))
        out = []
        for sp in splines:
            pts, n = sp["pts"], len(sp["pts"])
            new = [list(pts[0])]
            for i in range(1, n):
                off = noise.noise_vector(Vector(pts[i]) * freq) * (mag * 0.1 * i / max(1, n - 1))
                new.append(list(Vector(pts[i]) + off))
            out.append(dict(sp, pts=new))
        return out
    if t == "xgmCurveToSpline":
        return _curve_splines(rec)
    return splines


def _curve_splines(rec):
    from . import cmds_nodes  # noqa: F401  (kept for symmetry with the node lookups)
    out = []
    for _i, plug in sorted((int(k), v) for k, v in rec.get("curves", {}).items()):
        ob = _curve_object(plug)
        if ob is None or ob.type != 'CURVE' or not ob.data.splines:
            continue
        spl = ob.data.splines[0]
        mw = ob.matrix_world
        if spl.type == 'BEZIER':
            cvs, degree = [list(_to_maya(mw @ p.co)) for p in spl.bezier_points], 3
        else:
            cvs = [list(_to_maya(mw @ Vector(p.co[:3]))) for p in spl.points]
            degree = spl.order_u - 1 if spl.type == 'NURBS' else 1
        out.append((cvs, degree))
    if not out:
        return []
    # every spline gets the largest CV count among the curves; a cubic curve with that many CVs keeps its CVs,
    # the others are resampled evenly along their CVs (parity 4042: a 3-CV linear and a 4-CV cubic curve -> 4 CVs
    # each; 4043: 6-CV and 4-CV cubic curves -> 6 each)
    n = max(4, max(len(c) for c, _d in out))
    splines = []
    for cvs, degree in out:
        pts = cvs if (degree == 3 and len(cvs) == n) else _resample(cvs, n)
        base_n = Vector(pts[1]) - Vector(pts[0]) if len(pts) > 1 else Vector((0, 1, 0))
        splines.append({"pts": pts, "n": list(base_n.normalized())})
    return splines


def _curve_object(plug):
    name = _short(plug).split(".")[0]
    for ob in bpy.context.scene.objects:
        if ob.name == name or _shim.shape_of(ob) == name:
            return ob
    return None


def _chain(nodes, top):
    """[node names] from the top node down to the first node without an input (the base)."""
    out, seen = [], set()
    while top and top in nodes and top not in seen:
        out.append(top)
        seen.add(top)
        top = nodes[top].get("in")
    return out


def evaluate(ob, nodes=None):
    """Rebuild the description's Curves points from its node chain."""
    nodes = _nodes() if nodes is None else nodes
    attrs, vals = _shape_attrs(ob)
    chain = _chain(nodes, vals.get("in"))
    splines = []
    for name in reversed(chain):
        rec = nodes[name]
        if rec["type"] == "xgmSplineBase":
            splines = [dict(sp) for sp in rec.get("splines", [])]
        else:
            splines = _apply(rec, splines)
    _write(ob, splines, attrs, nodes.get(vals.get("base"), {}).get("attrs", {}))


def _write(ob, splines, attrs, base_attrs):
    cv = ob.data
    if len(cv.curves):
        cv.remove_curves()
    splines = [sp for sp in splines if sp["pts"]]
    if not splines:
        return
    cv.add_curves([len(sp["pts"]) for sp in splines])
    radius = float(base_attrs.get("initWidth", 1.0)) * float(attrs.get("width", 0.1)) / 2.0 * _shim.linear_factor()
    i = 0
    for sp in splines:
        for p in sp["pts"]:
            pt = cv.points[i]
            pt.position = _to_bl(p)
            pt.radius = radius
            i += 1
    cv.update_tag()


def _refresh(names=None):
    """Evaluate every description (or those whose chain holds one of ``names``)."""
    nodes = _nodes()
    for ob in descriptions():
        _attrs, vals = _shape_attrs(ob)
        chain = set(_chain(nodes, vals.get("in")))
        if names is None or chain & set(names) or ob.data.name in set(names or ()):
            evaluate(ob, nodes)


# --- commands ------------------------------------------------------------------------------------------------------

def _mesh_arg(args):
    names = [str(a) for a in _flatten(args)]
    if names:
        ob = _shim._object(_short(names[0]).split(".")[0])
    else:
        sel = [o for o in _shim._selection() if o.type == 'MESH']
        if not sel:
            raise RuntimeError("xgmCreateSplineDescription: select a mesh")
        ob = sel[0]
    if ob.type != 'MESH':
        raise RuntimeError("xgmCreateSplineDescription: %s is not a mesh" % ob.name)
    return ob


def _shader(ob):
    taken = {m.name for m in bpy.data.materials}
    n = 1
    while "%s%d" % (SHADER_TYPE, n) in taken:
        n += 1
    mat = bpy.data.materials.new("%s%d" % (SHADER_TYPE, n))
    mat[TYPE_PROP] = SHADER_TYPE
    mat.use_nodes = True
    tree = mat.node_tree
    for node in list(tree.nodes):
        if node.type != 'OUTPUT_MATERIAL':
            tree.nodes.remove(node)
    out = next(n for n in tree.nodes if n.type == 'OUTPUT_MATERIAL')
    hair = tree.nodes.new("ShaderNodeBsdfHairPrincipled")
    tree.links.new(hair.outputs[0], out.inputs[0])
    ob.data.materials.append(mat)
    return mat


def xgmCreateSplineDescription(*args, **kwargs):
    """Generate > Create Interactive Groom Splines: a description on the mesh; returns ``|<name>|<name>_Shape``."""
    f = _Flags("xgmCreateSplineDescription", kwargs)
    name = f.get("name", "n")
    density = f.get("density", "d")
    length = f.get("length", "l")
    width = f.get("width", "w")
    width_scale = f.get("widthScale", "ws")
    cv_count = f.get("cvCount", "cv")
    seed = f.get("generatorSeed", "gs")
    hair = f.get("createDefaultHair", "c", False)
    for long, short in (("area", "a"), ("assignSurfaceShader", "ass"), ("maxDensity", "mD"), ("maxLength", "mL"),
                        ("maxCVs", "mP"), ("query", "q")):
        f.get(long, short)
    f.done()
    if not name:
        raise RuntimeError(MSG_NAME)
    if cv_count is not None and int(cv_count) < 4:
        raise RuntimeError(MSG_CV)
    mesh_ob = _mesh_arg(args)
    tf = _shim.unique_name(str(name))
    nodes = _nodes()
    base = _unique("%s_base" % tf)
    battrs = dict(DEFAULTS["xgmSplineBase"])
    if hair:          # without -createDefaultHair Maya leaves the base at its defaults (parity 4005)
        battrs.update(generatorSeed=int(seed or 0), cvCount=int(cv_count or 5), initLength=float(length or 1.0),
                      initWidth=float(width if width is not None else 1.0))
    splines = []
    if hair:
        splines = _generate(mesh_ob, float(1.0 if density is None else density), battrs["initLength"],
                            battrs["cvCount"], battrs["generatorSeed"])
    nodes[base] = {"type": "xgmSplineBase", "attrs": battrs, "in": None, "desc": None, "mesh": mesh_ob.name,
                   "density": float(1.0 if density is None else density), "splines": splines}
    scale = _unique("scale")
    nodes[scale] = {"type": "xgmModifierScale", "attrs": dict(DEFAULTS["xgmModifierScale"]), "in": base}
    sculpt = _unique("sculpt")
    nodes[sculpt] = {"type": "xgmModifierSculpt", "attrs": dict(DEFAULTS["xgmModifierSculpt"]), "in": scale}
    data = bpy.data.hair_curves.new("%s_Shape" % tf)
    ob = bpy.data.objects.new(tf, data)
    bpy.context.scene.collection.objects.link(ob)
    if ob.name != tf:
        ob.name = tf
    _shim.new_rotation_mode(ob)
    data.surface = mesh_ob
    attrs = {"width": float(width_scale) if width_scale is not None else 0.1}
    vals = {"in": sculpt, "base": base, "attrs": attrs}
    for n in (base, scale, sculpt):
        nodes[n]["desc"] = data.name
    _set_shape(ob, vals)
    _save(nodes)
    _shader(ob)
    evaluate(ob, nodes)
    _shim._select_only([ob])
    return "|%s|%s" % (ob.name, data.name)


def _desc_args(args):
    obs = []
    for a in _flatten(args):
        ob = _desc_object(a)
        if ob is None:
            raise RuntimeError("%s is not a spline description" % a)
        obs.append(ob)
    return obs


def xgmSplineQuery(*args, **kwargs):
    """Interactive groom queries: -splineCount, -listSplineDescriptions, -listSelectedSplineDescriptions,
    -listBoundMeshes, -isSplineDescription, -frozenSplineCount."""
    f = _Flags("xgmSplineQuery", kwargs)
    count = f.get("splineCount", "sc", False)
    frozen = f.get("frozenSplineCount", "fsc", False)
    listed = f.get("listSplineDescriptions", "ld", False)
    sel = f.get("listSelectedSplineDescriptions", "lsd", False)
    bound = f.get("listBoundMeshes", "lm", False)
    is_desc = f.get("isSplineDescription", "id", False)
    f.get("long", "l", False)
    f.get("shape", "s", False)
    f.done()
    names = [str(a) for a in _flatten(args)]
    if listed:
        return [ob.name for ob in descriptions()]
    if sel:
        chosen = {o.name for o in _shim._selection()}
        return [ob.name for ob in descriptions() if ob.name in chosen]
    if is_desc:
        return bool(names) and _desc_object(names[0]) is not None
    obs = _desc_args(names) if names else [o for o in descriptions() if o in _shim._selection()]
    if count:
        return sum(len(o.data.curves) for o in obs)
    if frozen:
        return 0
    if bound:
        nodes = _nodes()
        out = []
        for o in obs:
            base = nodes.get(_shape_attrs(o)[1].get("base"), {})
            m = bpy.data.objects.get(base.get("mesh", ""))
            if m is not None:
                out.append("|%s|%s" % (m.name, _shim.shape_of(m)))
        return out or None
    return None


def xgmRebuildSplineDescription(*args, **kwargs):
    """Interactive Groom Editor > Rebuild: every base spline resampled to -cvCount CVs (``-cvMode global``)."""
    f = _Flags("xgmRebuildSplineDescription", kwargs)
    cv = f.get("cvCount", "cv")
    mode = f.get("cvMode", "m", "global")
    f.done()
    if mode not in ("global", "unitLength"):
        raise RuntimeError("Invalid mode '%s', please use either 'global' or 'unitLength'." % mode)
    if mode == "unitLength":
        raise RuntimeError("Mode [unitLength] is not supported yet.")
    if cv is None or int(cv) < 4:
        raise RuntimeError(MSG_CV)
    nodes = _nodes()
    for ob in _desc_args(args):
        base = nodes.get(_shape_attrs(ob)[1].get("base"))
        if base is None:
            continue
        base["splines"] = [dict(sp, pts=_resample(sp["pts"], int(cv))) for sp in base["splines"]]
        base["attrs"]["cvCount"] = int(cv)
    _save(nodes)
    _refresh()


def xgmSplineBaseDensityScaleChangeCmd(*args, **kwargs):
    """The base's density scale: the base splines made again at density x value."""
    f = _Flags("xgmSplineBaseDensityScaleChangeCmd", kwargs)
    value = float(f.get("value", "v", 1.0))
    f.done()
    nodes = _nodes()
    for a in _flatten(args):
        rec = nodes.get(_short(a))
        if rec is None or rec["type"] != "xgmSplineBase":
            raise RuntimeError("%s is not an xgmSplineBase" % a)
        mesh_ob = bpy.data.objects.get(rec.get("mesh", ""))
        if mesh_ob is None or not rec.get("splines"):
            continue
        rec["density"] = rec.get("density", 1.0) * value
        a_ = rec["attrs"]
        a_["densityMultiplier"] = float(a_.get("densityMultiplier", 1.0)) * value
        rec["splines"] = _generate(mesh_ob, rec["density"], a_["initLength"], a_["cvCount"], a_["generatorSeed"])
    _save(nodes)
    _refresh()


def xgmSplineSetCurrentDescription(*args, **kwargs):
    _Flags("xgmSplineSetCurrentDescription", kwargs).done()
    obs = _desc_args(args)
    if obs:
        _shim._select_only(obs)


def _final_splines(ob):
    nodes = _nodes()
    _attrs, vals = _shape_attrs(ob)
    splines = []
    for name in reversed(_chain(nodes, vals.get("in"))):
        rec = nodes[name]
        splines = [dict(sp) for sp in rec.get("splines", [])] if rec["type"] == "xgmSplineBase" else \
            _apply(rec, splines)
    return splines


def xgmSplineGeometryConvert(*args, **kwargs):
    """Generate > Convert Interactive Groom to Polygons: card meshes under ``<desc>_convert``."""
    f = _Flags("xgmSplineGeometryConvert", kwargs)
    combine = f.get("combineMesh", "cm", True)
    joints = f.get("createGuideJoints", "cgj", True)
    strips = f.get("createStripJoints", "csj", True)
    for long, short in (("autoBindSkin", "abs"), ("curvature", "c"), ("jointNumOnGuide", "gjn"),
                        ("guideJointPlacementType", "gjt"), ("insertWidthSpan", "iws"), ("uvLayoutType", "lt"),
                        ("maxInfluences", "mi"), ("jointNumOnStrip", "sjn"), ("stripJointPlacementType", "sjt"),
                        ("uvInTiles", "t"), ("uvTileSeparation", "ts"), ("useWidthRamp", "uwr"),
                        ("widthSpanNum", "wsn"), ("convertSelected", "cs"), ("query", "q")):
        f.get(long, short)
    f.done()
    if joints or strips:
        e = RuntimeError("xgmSplineGeometryConvert: guide / strip joints")
        e.parity_unsupported = "xgmSplineGeometryConvert: createGuideJoints / createStripJoints"
        raise e
    obs = _desc_args(args) if list(_flatten(args)) else [o for o in _shim._selection() if o in descriptions()]
    made = []
    for ob in obs:
        attrs, vals = _shape_attrs(ob)
        nodes = _nodes()
        w = float(nodes.get(vals.get("base"), {}).get("attrs", {}).get("initWidth", 1.0)) * float(attrs["width"])
        group = bpy.data.objects.new(_shim.unique_name("%s_convert" % ob.name), None)
        bpy.context.scene.collection.objects.link(group)
        _shim.new_rotation_mode(group)
        splines = _final_splines(ob)
        parts = [splines] if combine else [[sp] for sp in splines]
        for part in parts:
            verts, faces, uvs = [], [], []
            for sp in part:
                pts = [Vector(p) for p in sp["pts"]]
                n = Vector(sp["n"])
                t = (pts[-1] - pts[0]) if len(pts) > 1 else n
                side = t.cross(Vector((1, 0, 0)))
                if side.length < 1e-9:
                    side = t.cross(Vector((0, 0, 1)))
                side = side.normalized() * (w / 2.0)
                start = len(verts)
                m = len(pts)
                for i, p in enumerate(pts):
                    verts += [p + side, p - side]
                    v = i / (m - 1) if m > 1 else 0.0
                    uvs += [(1.0, v), (0.0, v)]
                for i in range(m - 1):
                    a = start + 2 * i
                    faces.append((a, a + 1, a + 3, a + 2))
            name = _shim.unique_name("polySurface1")
            me = bpy.data.meshes.new(_shim.shape_name_for(name))
            me.from_pydata([_to_bl(list(v)) for v in verts], [], faces)
            uv = me.uv_layers.new(name="map1")
            for poly in me.polygons:
                for li in poly.loop_indices:
                    uv.data[li].uv = uvs[me.loops[li].vertex_index]
            me.update()
            mob = bpy.data.objects.new(name, me)
            bpy.context.scene.collection.objects.link(mob)
            mob.parent = group
            _shim.new_rotation_mode(mob)
            made.append(mob)
    if made:
        _shim._select_only([made[-1]])
    return None


# --- wrapped node commands -----------------------------------------------------------------------------------------

def _plug(text):
    """(node, attr) when ``text`` is a plug of one of this module's nodes or a description shape."""
    text = _short(text)
    if "." not in text:
        return None
    node, attr = text.split(".", 1)
    if node in _nodes():
        return node, attr
    ob = _desc_object(node)
    if ob is not None and node == ob.data.name:
        return node, attr
    return None


def createNode(*args, **kwargs):
    types = [str(t) for t in _flatten(args)]
    if len(types) == 1 and types[0] in DEFAULTS and types[0] != "xgmSplineBase":
        f = _Flags("createNode", kwargs)
        name = f.get("name", "n")
        f.get("skipSelect", "ss", False)
        f.get("shared", "s", False)
        f.done()
        nodes = _nodes()
        node = _unique(str(name) if name else types[0] + "1")
        nodes[node] = {"type": types[0], "attrs": dict(DEFAULTS[types[0]]), "in": None}
        _save(nodes)
        from . import cmds_nodes
        cmds_nodes.select_nodes([node])          # Maya selects the new node
        return node
    return _BASE["createNode"](*args, **kwargs)


def _value(v):
    if isinstance(v, list):
        return [tuple(v)]
    return v


def getAttr(*args, **kwargs):
    if len(args) == 1 and not kwargs:
        found = _plug(args[0])
        if found is not None:
            node, attr = found
            nodes = _nodes()
            if node in nodes:
                attrs = nodes[node]["attrs"]
                if attr not in attrs:
                    raise ValueError("No attribute '%s' on %s" % (attr, node))
                return _value(attrs[attr])
            attrs, _vals = _shape_attrs(_desc_object(node))
            if attr in attrs:
                return attrs[attr]
    return _BASE["getAttr"](*args, **kwargs)


def _coerce(default, vals):
    if isinstance(default, list):
        return [float(v) for v in vals]
    v = vals[0]
    if isinstance(default, bool):
        return bool(v)
    if isinstance(default, int):
        return int(v)
    if isinstance(default, str):
        return str(v)
    return float(v)


def setAttr(*args, **kwargs):
    if len(args) >= 2 and not {k for k in kwargs if k not in ("type", "typ")}:
        found = _plug(args[0])
        if found is not None:
            node, attr = found
            vals = list(_flatten(args[1:]))
            nodes = _nodes()
            if node in nodes:
                rec = nodes[node]
                if attr not in rec["attrs"]:
                    raise RuntimeError("setAttr: No object matches name: %s" % args[0])
                rec["attrs"][attr] = _coerce(rec["attrs"][attr], vals)
                _save(nodes)
                if rec["type"] != "xgmSplineBase":      # the base splines are baked at creation
                    _refresh([node])
                return None
            ob = _desc_object(node)
            attrs, v = _shape_attrs(ob)
            if attr in SHAPE_DEFAULTS:
                v.setdefault("attrs", {})[attr] = float(vals[0])
                _set_shape(ob, v)
                evaluate(ob)
                return None
    return _BASE["setAttr"](*args, **kwargs)


def listAttr(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    if len(names) == 1:
        node = _short(names[0])
        nodes = _nodes()
        if node in nodes:
            return ["message", "inSplineData", "outSplineData"] + list(nodes[node]["attrs"])
    return _BASE["listAttr"](*args, **kwargs)


def connectAttr(*args, **kwargs):
    plugs = [str(a) for a in _flatten(args)]
    if len(plugs) == 2:
        src, dst = _short(plugs[0]), _short(plugs[1])
        dnode, _dot, dattr = dst.partition(".")
        nodes = _nodes()
        dst_desc = _desc_object(dnode) if dnode not in nodes else None
        if dnode in nodes or (dst_desc is not None and dnode == dst_desc.data.name):
            snode, _d, sattr = src.partition(".")
            if dattr == "inSplineData":
                if snode not in nodes:
                    raise RuntimeError("Connection not made: '%s' -> '%s'." % (src, dst))
                if dst_desc is not None:
                    attrs, vals = _shape_attrs(dst_desc)
                    if vals.get("in") and not kwargs.get("force", kwargs.get("f")):
                        raise RuntimeError("'%s' is already connected." % dst)
                    vals["in"] = snode
                    _set_shape(dst_desc, vals)
                    for n in _chain(nodes, snode):
                        nodes[n]["desc"] = dst_desc.data.name
                else:
                    nodes[dnode]["in"] = snode
            elif dattr.startswith("inputCurves"):
                idx = dattr[dattr.find("[") + 1:dattr.find("]")] if "[" in dattr else "0"
                nodes[dnode].setdefault("curves", {})[idx] = snode
            elif dattr == "inMeshData":
                nodes[dnode]["mesh_in"] = snode
            elif dattr in nodes[dnode].get("attrs", {}):
                return _BASE["connectAttr"](*args, **kwargs)
            else:
                raise RuntimeError("Connection not made: '%s' -> '%s'." % (src, dst))
            _save(nodes)
            _refresh([dnode, snode])
            return None
    return _BASE["connectAttr"](*args, **kwargs)


def nodeType(*args, **kwargs):
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs:
        node = _short(names[0]).split(".")[0]
        rec = _nodes().get(node)
        if rec is not None:
            return rec["type"]
        mat = bpy.data.materials.get(node)
        if mat is not None and mat.get(TYPE_PROP) == SHADER_TYPE:
            return SHADER_TYPE
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    if not kwargs and _short(name).split(".")[0] in _nodes():
        return True
    return _BASE["objExists"](name, **kwargs)


def ls(*args, **kwargs):
    typ = kwargs.get("type", kwargs.get("typ"))
    types = [typ] if isinstance(typ, str) else list(typ) if isinstance(typ, (list, tuple)) else []
    mine = {t for t in types if t in DEFAULTS or t in (SHAPE_TYPE, SHADER_TYPE, "xgmPalette", "xgmDescription")}
    if mine and not list(_flatten(args)) and set(kwargs) <= {"type", "typ"}:
        out = []
        for t in types:
            if t in DEFAULTS:
                out += [n for n, rec in _nodes().items() if rec["type"] == t]
            elif t == SHAPE_TYPE:
                out += [ob.data.name for ob in descriptions()]
            elif t == SHADER_TYPE:
                out += [m.name for m in bpy.data.materials if m.get(TYPE_PROP) == SHADER_TYPE]
            else:                                     # legacy XGen collections / descriptions (xgenm_api.py)
                from . import xgenm_api
                out += xgenm_api.nodes_of_type(t)
        rest = [t for t in types if t not in mine]
        if rest:
            out += list(_BASE["ls"](type=rest) or [])
        return out
    return _BASE["ls"](*args, **kwargs)


def delete(*args, **kwargs):
    names = [str(n) for n in _flatten(args)]
    if names and not kwargs:
        nodes = _nodes()
        doomed_obs = [ob for ob in (_desc_object(n) for n in names) if ob is not None]
        mine = [_short(n) for n in names if _short(n) in nodes]
        if doomed_obs or mine:
            for ob in doomed_obs:
                shape = ob.data.name
                for n in [n for n, rec in nodes.items() if rec.get("desc") == shape]:
                    nodes.pop(n, None)
            for n in mine:
                rec = nodes.pop(n, None)
                if rec is None:
                    continue
                for other in nodes.values():          # reconnect around the deleted node
                    if other.get("in") == n:
                        other["in"] = rec.get("in")
                for ob in descriptions():
                    attrs, vals = _shape_attrs(ob)
                    if vals.get("in") == n:
                        vals["in"] = rec.get("in")
                        _set_shape(ob, vals)
            _save(nodes)
            rest = [n for n in names if _short(n) not in mine and _desc_object(n) is None]
            for ob in doomed_obs:
                data = ob.data
                bpy.data.objects.remove(ob)
                if data.users == 0:
                    bpy.data.hair_curves.remove(data)
            _refresh()
            return _BASE["delete"](rest) if rest else None
    return _BASE["delete"](*args, **kwargs)


def _history_of(name, nodes, seen, out):
    """Maya's listHistory order: each node, then its inputs depth-first."""
    if name in seen:
        return
    seen.add(name)
    rec = nodes.get(name)
    if rec is None:
        return
    out.append(name)
    if rec["type"] == "xgmSplineBase":
        m = bpy.data.objects.get(rec.get("mesh", ""))
        if m is not None:
            for h in _BASE["listHistory"](m.name) or []:
                if h not in out:
                    out.append(h)
        return
    if rec["type"] == "xgmCurveToSpline":
        if "time1" not in out:
            out.append("time1")
        if rec.get("mesh_in"):
            _history_of(rec["mesh_in"], nodes, seen, out)
    if rec.get("in"):
        _history_of(rec["in"], nodes, seen, out)


def listHistory(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    if len(names) == 1 and not kwargs.get("future", kwargs.get("f", False)):
        ob = _desc_object(names[0])
        if ob is not None:
            nodes = _nodes()
            out = [ob.data.name]
            _history_of(_shape_attrs(ob)[1].get("in"), nodes, set(), out)
            if kwargs.get("pruneDagObjects", kwargs.get("pdo", False)):
                out = [n for n in out if bpy.data.objects.get(n) is None and n != ob.data.name]
            return out
    return _BASE["listHistory"](*args, **kwargs)
