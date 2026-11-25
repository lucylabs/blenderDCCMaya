# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 15c (batch-16 surfaces / modify / deform rows; values from Maya 2027.3):

- Select > Components > Edit Point / Isoparm (SelectPointsMask, SelectLinesMask): component mode, Maya's edit point /
  isoparm pick mask (``selectType -q -editPoint`` / ``-isoparm``; the CV, hull and curve point masks go off).
- Display > Hide > Hide Unselected CVs (HideUnselectedCVs): the unpicked CVs of the surfaces / curves in component
  mode are hidden (the picked ones stay picked); Display > Show > All Surface CVs (ShowSurfaceCVs) shows them again.
- ``select srf.u[0.5]`` / ``srf.v[2]`` (NURBS surface isoparms): the surfaces selected, the isoparms kept for the
  commands below and listed by ``ls -sl``.
- Surfaces > Surface Editing > Break Tangent / Smooth Tangent (BreakTangent, SmoothTangent): the knot at the picked
  isoparms raised to full multiplicity (the surface's degree) / lowered to one (insertKnotSurface -add 0 -rpo 1);
  the isoparm stays picked.
- Curves > Move Seam (MoveCurveSeam) at the picked curve point, Surfaces > Move Seam (MoveSurfaceSeam) at the picked
  isoparm of a periodic direction: the CV list starts at the knot nearest the point (curves_math.move_seam), the
  selection is emptied (Maya: the object stays hilited). On a NURBS primitive with construction history Maya keeps
  the move as CV tweaks over the history's CVs: ``getAttr .cv[...]`` then reads the tweak (new - old position, parity
  2637 / 2638 in GUI Maya), as here until the CVs change again.
- Surfaces > Attach Without Moving (AttachSurfaceWithoutMoving) of two picked edge isoparms: the surfaces are joined
  by a blend (attachSurface -m 1) into the second surface; the first keeps its shape as a hidden intermediate input
  (Maya: a shapeless transform, ``ls -type nurbsSurface`` still lists the shape).
- Render > Set NURBS Tessellation (PerformTessellationSetup, default options) on the selected surfaces: explicit
  tessellation, mode "Per Surf # of Isoparms in 3D" with spans x division factor (1.5) + 1 isoparms, chord height
  on; the nurbsSurface tessellation attributes read and set with getAttr / setAttr.
- ``deformer -type jiggle`` = Deform > Jiggle (no disk cache node, unlike the menu item); Deform > Jiggle > Jiggle
  Disk Cache (CreateDiskCache) with its default options writes no diskCache node here (Maya 2027.3 neither, parity
  2643).
- Deform > Wire > Add Holder (AddHolder): the curves selected first become holders of the wire the last selected
  curve drives (kept on the wire node, ``wire -q -holder``; the kit's wire doesn't limit its region by them).
  ``listConnections wire1.baseWire`` lists the wire's base wire curves.
- Deform > ShrinkWrap > Remove Target / Remove Inner Object (RemoveShrinkWrapTarget, RemoveShrinkWrapInnerObject)
  with the wrapped object and its target / inner object selected: Maya 2027.3 keeps the shrinkWrap's targetGeom /
  innerGeom connection and the wrap as they are (GUI and mayapy agree, parity 2469 / 2471), and so does the kit.
- ``containerPublish`` (-publishNode / -unpublishNode / -bindNode / -unbindNode, -q) and Modify > Asset > Unpublish
  Node (UnpublishNode): the selected members' bindings and their published node names leave the asset.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import json
import re

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["select", "ls", "selectType", "getAttr", "setAttr", "listConnections", "wire",
            "RemoveShrinkWrapTarget", "RemoveShrinkWrapInnerObject", "SelectCVsMask", "SelectHullsMask",
            "SelectCurvePointsMask", "SelectSurfacePointsMask"]
_RUNTIME = ["SelectPointsMask", "SelectLinesMask", "HideUnselectedCVs", "ShowSurfaceCVs", "BreakTangent",
            "SmoothTangent", "MoveCurveSeam", "MoveSurfaceSeam", "AttachSurfaceWithoutMoving",
            "PerformTessellationSetup", "CreateDiskCache", "AddHolder", "UnpublishNode"]
__all__ = _WRAPPED + _RUNTIME + ["deformer", "containerPublish"]
MEL_PROCS = ()

_BASE = {}
SEAM_PROP = "allset_r15c_seam"         # object: {"base": [[x, y, z], ...] Maya CVs before Move Seam, "now": after}
TESS_PROP = "allset_r15c_tess"         # surface object: {tessellation attribute: value}
HOLDER_PROP = "allset_r15c_holders"    # wire curve object: {wire node: [holder curve names]}
INTERMEDIATE = "allset_bool_input"     # mesh_maya.BOOL_INPUT: a hidden input listed as Maya's shapeless transform


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _r14c():
    from . import cmds_r14c_ops
    return cmds_r14c_ops


def _co():
    from . import cmds_curve_ops
    return cmds_curve_ops


# --- Select > Components: Edit Point / Isoparm masks -----------------------------------------------------------------

_MASK = {"editPoint": False, "isoparm": False}
_MASK_FLAGS = (("editPoint", "ep"), ("isoparm", "iso"))


def selectType(*args, **kwargs):
    """``selectType``; also -editPoint / -isoparm (Maya's NURBS pick masks, kept for scripts)."""
    kw = dict(kwargs)
    mine = {}
    for long, short in _MASK_FLAGS:
        for key in (long, short):
            if key in kw:
                mine[long] = kw.pop(key)
    if not mine:
        return _BASE["selectType"](*args, **kwargs)
    query = kw.pop("query", False) or kw.pop("q", False)
    if kw:
        raise RuntimeError("selectType: give the edit point / isoparm masks on their own")
    if list(_flatten(args)):
        raise TypeError("selectType takes no objects")
    if query:
        if len(mine) != 1:
            raise RuntimeError("selectType: query one mask flag")
        return bool(_MASK[next(iter(mine))])
    for name, on in mine.items():
        _MASK[name] = bool(on)
    return None


def _nurbs_mask(cmd, on, off):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        r14c = _r14c()
        for name in off:
            r14c._MASK[name] = False
        for name in _MASK:
            _MASK[name] = name == on
        r14c._component_mode()
        return None
    fn.__name__ = cmd
    fn.__doc__ = f"Select > Components ({cmd}): component mode, Maya's {on} pick mask."
    return fn


SelectPointsMask = _nurbs_mask("SelectPointsMask", "editPoint", ("controlVertex", "curveParameterPoint", "hull",
                                                                 "surfaceParameterPoint"))
SelectLinesMask = _nurbs_mask("SelectLinesMask", "isoparm", ("controlVertex", "hull", "curveParameterPoint",
                                                             "surfaceParameterPoint"))


def _clearing(name):
    def fn(*args, **kwargs):
        result = _BASE[name](*args, **kwargs)
        for key in _MASK:
            _MASK[key] = False
        return result
    fn.__name__ = name
    fn.__doc__ = f"``{name}`` (Select > Components); the edit point / isoparm masks go off."
    return fn


for _name in ("SelectCVsMask", "SelectHullsMask", "SelectCurvePointsMask", "SelectSurfacePointsMask"):
    globals()[_name] = _clearing(_name)
del _name


# --- Hide Unselected CVs / Show All Surface CVs ----------------------------------------------------------------------

def HideUnselectedCVs(*args, **kwargs):
    """Display > Hide > Hide Unselected CVs: the CVs not picked on the curves / surfaces in component mode hide."""
    _runtime("HideUnselectedCVs", args, kwargs)
    ob = bpy.context.edit_object
    if ob is None or ob.type not in ('CURVE', 'SURFACE'):
        raise RuntimeError("HideUnselectedCVs: select CVs of a NURBS curve or surface")
    bpy.ops.curve.hide(unselected=True)
    return None


def ShowSurfaceCVs(*args, **kwargs):
    """Display > Show > All Surface CVs: the hidden CVs of the selected surfaces (all surfaces when none) show."""
    _runtime("ShowSurfaceCVs", args, kwargs)
    edit = bpy.context.edit_object
    if edit is not None and edit.type in ('CURVE', 'SURFACE'):
        bpy.ops.curve.reveal(select=False)
        return None
    sel = [o for o in _shim._selection() if o.type == 'SURFACE']
    for ob in sel or [o for o in bpy.context.scene.objects if o.type == 'SURFACE']:
        for sp in ob.data.splines:
            for p in sp.points:
                p.hide = False
    return None


# --- surface isoparms in the selection -------------------------------------------------------------------------------

_ISO = re.compile(r"^(.+)\.([uv])\[([-+0-9.eE]+)\]$")
_ISO_SEL = {"items": [], "sig": None}      # [(object name, "u" / "v", parameter, Maya name)], selection signature


def _sig():
    vl = bpy.context.view_layer
    return tuple(sorted(o.name for o in vl.objects if o is not None and o.select_get()))


def _isoparms(items):
    """[(surface object, kind, parameter, name)] when every item is ``srf.u[p]`` / ``srf.v[p]`` on a surface."""
    out = []
    for it in items:
        m = _ISO.match(str(it).rsplit("|", 1)[-1])
        ob = bpy.data.objects.get(m.group(1)) if m else None
        if ob is None or ob.type != 'SURFACE':
            return None
        out.append((ob, m.group(2), float(m.group(3)), f"{ob.name}.{m.group(2)}[{m.group(3)}]"))
    return out or None


def _picked_isoparms():
    if _ISO_SEL["sig"] != _sig() or bpy.context.mode != 'OBJECT':
        return []
    return [(bpy.data.objects.get(n), k, p, nm) for n, k, p, nm in _ISO_SEL["items"]
            if bpy.data.objects.get(n) is not None]


def _keep_isoparms(items):
    _ISO_SEL["items"] = [(ob.name, k, p, nm) for ob, k, p, nm in items]
    _ISO_SEL["sig"] = _sig()


def select(*args, **kwargs):
    """``select srf.u[0.5]`` (surface isoparms; -add too): the surfaces selected, the isoparms kept. Everything else
    goes on to the select registered before."""
    items = list(_flatten(args))
    picks = _isoparms(items) if items and set(kwargs) <= {"replace", "r", "add"} else None
    if picks is None:
        _ISO_SEL["items"], _ISO_SEL["sig"] = [], None
        return _BASE["select"](*args, **kwargs)
    add = bool(kwargs.get("add"))
    before = _picked_isoparms() if add else []
    _object_mode()
    _BASE["select"]([ob.name for ob, *_r in picks], add=add) if add else \
        _BASE["select"]([ob.name for ob, *_r in picks], replace=True)
    _keep_isoparms(before + [p for p in picks if p[3] not in {b[3] for b in before}])
    return None


def ls(*args, **kwargs):
    """``ls -sl`` lists the picked surface isoparms (``srf.u[0.5]``) in place of their surfaces."""
    result = _BASE["ls"](*args, **kwargs)
    if not (kwargs.get("selection") or kwargs.get("sl")) or list(_flatten(args)) or \
            set(kwargs) - {"selection", "sl", "flatten", "fl", "long", "l"}:
        return result
    picks = _picked_isoparms()
    if not picks:
        return result
    obs = {ob.name for ob, *_r in picks}
    out = []
    for n in result or []:
        if str(n).rsplit("|", 1)[-1] in obs:
            out += [nm for ob, _k, _p, nm in picks if ob.name == str(n).rsplit("|", 1)[-1] and nm not in out]
        else:
            out.append(n)
    return out


def _need_isoparms(cmd):
    picks = _picked_isoparms()
    if not picks:
        raise RuntimeError(f"{cmd}: select an isoparm of a NURBS surface")
    return picks


# --- Break / Smooth Tangent ------------------------------------------------------------------------------------------

def _tangent(cmd, full):
    picks = _need_isoparms(cmd)
    for ob, kind, p, nm in picks:
        s = _co()._surf(ob)
        degree = s.degree_u if kind == "u" else s.degree_v
        _shim.insertKnotSurface(nm, numberOfKnots=degree if full else 1, addKnots=False, insertBetween=False,
                                replaceOriginal=True, constructionHistory=True)
    _BASE["select"]([ob.name for ob, *_r in picks], replace=True)
    _keep_isoparms(picks)
    return None


def BreakTangent(*args, **kwargs):
    """Surfaces > Surface Editing > Break Tangent: full knot multiplicity at the picked isoparms."""
    _runtime("BreakTangent", args, kwargs)
    return _tangent("BreakTangent", True)


def SmoothTangent(*args, **kwargs):
    """Surfaces > Surface Editing > Smooth Tangent: the knot at the picked isoparms kept once (multiplicity 1)."""
    _runtime("SmoothTangent", args, kwargs)
    return _tangent("SmoothTangent", False)


# --- Move Seam -------------------------------------------------------------------------------------------------------

def _history(ob):
    from ..operators import prim_history
    return prim_history.node_dict(prim_history.owner_of(ob)) is not None


def _surface_cvs(ob):
    """Maya CV rows (``cv[u][v]``, object space, Maya axes and units) of a surface; a periodic direction's repeated
    CVs left out like Maya's ``getAttr .cv[*][*]``."""
    co = _co()
    s = co._surf(ob)
    inv = ob.matrix_world.inverted()
    nu = len(s.cvs) - (s.degree_u if s.periodic_u else 0)
    nv = len(s.cvs[0]) - (s.degree_v if s.periodic_v else 0)
    return [[list(co._to_maya_pt(inv @ Vector(s.cvs[i][j]))) for j in range(nv)] for i in range(nu)]


def _curve_cvs(ob):
    return [list(v) for v in (_BASE["getAttr"](f"{ob.name}.cv[*]") or [])]


def _snapshot(ob):
    return _surface_cvs(ob) if ob.type == 'SURFACE' else _curve_cvs(ob)


def _keep_seam(ob, base, history):
    if history:
        ob[SEAM_PROP] = json.dumps({"base": base, "now": _snapshot(ob)})
    elif SEAM_PROP in ob:
        del ob[SEAM_PROP]


def _seam_base(ob):
    """The CVs before Move Seam while the CVs are still the ones it left, else None."""
    text = ob.get(SEAM_PROP) if ob is not None else None
    if not isinstance(text, str):
        return None
    rec = json.loads(text)
    now = _snapshot(ob)

    def same(a, b):
        if isinstance(a, list) and isinstance(b, list):
            return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
        return abs(float(a) - float(b)) < 1e-6
    return rec["base"] if same(now, rec["now"]) else None


def _rotate(seq, k):
    return seq[k:] + seq[:k]


def MoveCurveSeam(*args, **kwargs):
    """Curves > Move Seam: a periodic curve's CV list starts at the knot nearest the picked curve point."""
    _runtime("MoveCurveSeam", args, kwargs)
    from . import cmds_r9def_ops
    from ..operators import curves_math
    points = [(bpy.data.objects.get(n), u) for n, u in cmds_r9def_ops._PARAM_SEL]
    points = [(c, u) for c, u in points if c is not None and c.type == 'CURVE']
    if not points:
        raise RuntimeError("MoveCurveSeam: select a curve point on a periodic curve")
    co = _co()
    for ob, u in points:
        c = co._curve(ob)
        if not c.periodic:
            continue
        base, history = _curve_cvs(ob), _history(ob)
        cvs = curves_math.move_seam(c.cvs, c.knots, c.degree, u)
        co._set_curve(ob, co._mc(cvs, c.knots, c.degree, c.weights, True))
        _keep_seam(ob, base, history)
    _shim.select(clear=True)
    return None


def _seam_surface(s, kind, p):
    from ..operators import curves_math
    from ..operators.surfaces_math import Surf
    if kind == "u":
        if not s.periodic_u:
            return None
        rows = curves_math.move_seam(s.cvs, s.knots_u, s.degree_u, p)
        return Surf(rows, s.knots_u, s.knots_v, s.degree_u, s.degree_v, s.periodic_u, s.periodic_v)
    if not s.periodic_v:
        return None
    rows = [curves_math.move_seam(row, s.knots_v, s.degree_v, p) for row in s.cvs]
    return Surf(rows, s.knots_u, s.knots_v, s.degree_u, s.degree_v, s.periodic_u, s.periodic_v)


def MoveSurfaceSeam(*args, **kwargs):
    """Surfaces > Move Seam: a periodic direction's CVs start at the knot nearest the picked isoparm."""
    _runtime("MoveSurfaceSeam", args, kwargs)
    co = _co()
    for ob, kind, p, _nm in _need_isoparms("MoveSurfaceSeam"):
        new = _seam_surface(co._surf(ob), kind, p)
        if new is None:
            continue
        base, history = _surface_cvs(ob), _history(ob)
        co._set_surface(ob, new)        # (a new shape data: the creation node stays with the old one)
        _keep_seam(ob, base, history)
    _shim.select(clear=True)
    return None


# --- Attach Without Moving -------------------------------------------------------------------------------------------

def AttachSurfaceWithoutMoving(*args, **kwargs):
    """Surfaces > Attach Without Moving: the two surfaces of the picked isoparms joined by a blend into the second
    one; the first keeps its shape as the hidden input (Maya's intermediate shape)."""
    _runtime("AttachSurfaceWithoutMoving", args, kwargs)
    from ..operators import surfaces_math as sm
    obs = []
    for ob, *_r in _need_isoparms("AttachSurfaceWithoutMoving"):
        if ob not in obs:
            obs.append(ob)
    if len(obs) != 2:
        raise RuntimeError("AttachSurfaceWithoutMoving: pick an isoparm on each of two surfaces")
    co = _co()
    try:
        s = sm.attach(co._surf(obs[0]), co._surf(obs[1]), "BLEND", 0.5)
    except ValueError as ex:
        raise RuntimeError(f"AttachSurfaceWithoutMoving: {ex}") from None
    co._set_surface(obs[1], s)
    first = obs[0]
    first[INTERMEDIATE] = True
    first.hide_render = True
    first.hide_set(True)
    _shim.select(clear=True)
    return None


# --- Set NURBS Tessellation ------------------------------------------------------------------------------------------

# nurbsSurface tessellation attributes, Maya's defaults
_TESS = {"modeU": 3, "numberU": 3, "modeV": 3, "numberV": 3, "smoothEdge": False, "useChordHeight": False,
         "useChordHeightRatio": True, "chordHeightRatio": 0.983, "edgeSwap": False,
         "explicitTessellationAttributes": True, "curvatureTolerance": 2, "uDivisionsFactor": 1.5,
         "vDivisionsFactor": 1.5, "chordHeight": 0.1}
_TESS_SHORT = {"mu": "modeU", "nu": "numberU", "mv": "modeV", "nv": "numberV", "ues": "smoothEdge",
               "uch": "useChordHeight", "ucr": "useChordHeightRatio", "chr": "chordHeightRatio", "es": "edgeSwap",
               "ett": "explicitTessellationAttributes", "cvt": "curvatureTolerance", "nufa": "uDivisionsFactor",
               "nvfa": "vDivisionsFactor", "cht": "chordHeight"}


def _tess_plug(text):
    """(surface object, long attribute) of ``<surface>.<tessellation attribute>``, else None."""
    if not isinstance(text, str) or "." not in text:
        return None
    node, attr = text.rsplit("|", 1)[-1].split(".", 1)
    attr = _TESS_SHORT.get(attr, attr)
    if attr not in _TESS:
        return None
    ob = bpy.data.objects.get(node)
    if ob is None:
        ob = next((o for o in bpy.data.objects if o.type == 'SURFACE' and _shim.shape_of(o) == node), None)
    return (ob, attr) if ob is not None and ob.type == 'SURFACE' else None


def _tess(ob):
    rec = dict(_TESS)
    text = ob.get(TESS_PROP)
    if isinstance(text, str):
        rec.update(json.loads(text))
    return rec


def _set_tess(ob, values):
    rec = _tess(ob)
    rec.update(values)
    ob[TESS_PROP] = json.dumps({k: v for k, v in rec.items() if _TESS[k] != v})


def PerformTessellationSetup(*args, **kwargs):
    """Render > Set NURBS Tessellation (default options) on the selected surfaces."""
    _runtime("PerformTessellationSetup", args, kwargs)
    surfaces = [o for o in _shim._selection() if o.type == 'SURFACE']
    if not surfaces:
        raise RuntimeError("PerformTessellationSetup: select NURBS surfaces")
    for ob in surfaces:
        rec = _tess(ob)
        spans_u = int(_BASE["getAttr"](f"{ob.name}.spansU"))
        spans_v = int(_BASE["getAttr"](f"{ob.name}.spansV"))
        _set_tess(ob, {"explicitTessellationAttributes": True, "modeU": 1, "modeV": 1,
                       "numberU": int(spans_u * rec["uDivisionsFactor"]) + 1,
                       "numberV": int(spans_v * rec["vDivisionsFactor"]) + 1,
                       "useChordHeight": True, "useChordHeightRatio": False})
    return None


def getAttr(*args, **kwargs):
    """``getAttr``; also the nurbsSurface tessellation attributes, surface CVs ``srf.cv[u][v]`` (Maya space), and
    a Move Seam's CV tweaks (see the module notes)."""
    if len(args) == 1 and isinstance(args[0], str) and not kwargs:
        hit = _tess_plug(args[0])
        if hit is not None:
            return _tess(hit[0])[hit[1]]
        cv = _cv_plug(args[0])
        if cv is not None:
            return _cv_value(*cv)
    return _BASE["getAttr"](*args, **kwargs)


def setAttr(*args, **kwargs):
    """``setAttr``; also the nurbsSurface tessellation attributes."""
    if len(args) == 2 and isinstance(args[0], str) and not kwargs:
        hit = _tess_plug(args[0])
        if hit is not None:
            ob, attr = hit
            value = args[1]
            _set_tess(ob, {attr: type(_TESS[attr])(value)})
            return None
    return _BASE["setAttr"](*args, **kwargs)


_CV2 = re.compile(r"^(.+)\.cv\[(\*|\d+)(?::(\d+))?\](?:\[(\*|\d+)(?::(\d+))?\])?$")


def _cv_plug(text):
    """(object, u range text, v range text) of a surface CV plug, or of a curve CV plug after Move Seam."""
    m = _CV2.match(text.rsplit("|", 1)[-1])
    if m is None:
        return None
    ob = bpy.data.objects.get(m.group(1))
    if ob is None:
        return None
    if ob.type == 'SURFACE' and m.group(4) is not None:
        return ob, m.group(2, 3), m.group(4, 5)
    if ob.type == 'CURVE' and m.group(4) is None and _seam_base(ob) is not None:
        return ob, m.group(2, 3), None
    return None


def _ids(rng, n):
    a, b = rng
    if a == "*":
        return list(range(n))
    ids = list(range(int(a), int(b if b is not None else a) + 1))
    if any(i >= n for i in ids):
        raise ValueError("getAttr: the CV does not exist")
    return ids


def _cv_value(ob, ur, vr):
    base = _seam_base(ob)
    if ob.type == 'CURVE':
        cur = _curve_cvs(ob)
        tweak = [[a - b for a, b in zip(c, o)] for c, o in zip(cur, base)]
        out = [tuple(tweak[i]) for i in _ids(ur, len(tweak))]
        return out
    grid = _surface_cvs(ob)
    if base is not None:
        grid = [[[a - b for a, b in zip(c, o)] for c, o in zip(row, brow)] for row, brow in zip(grid, base)]
    out = [tuple(grid[i][j]) for i in _ids(ur, len(grid)) for j in _ids(vr, len(grid[0]))]
    return out


# --- jiggle: deformer -type jiggle, Jiggle Disk Cache ----------------------------------------------------------------

def deformer(*args, **kwargs):
    """``deformer <objects> -type jiggle`` = Deform > Jiggle on them (no disk cache node, unlike the menu item).
    Returns [jiggleN]."""
    f = _Flags("deformer", kwargs)
    typ = f.get("type", "typ", None)
    name = f.get("name", "n", None)
    f.done()
    if typ != "jiggle":
        raise RuntimeError(f"deformer: the kit can't make a '{typ}' deformer here (jiggle only)")
    obs = _shim._objects(args)
    meshes = [o for o in obs if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("deformer: give meshes")
    _object_mode()
    _shim._select_only(meshes)
    before = {(o.name, m.name) for o in meshes for m in o.modifiers}
    from . import cmds_poly_ops2
    cmds_poly_ops2.call("allset.jiggle", "deformer")
    made = [m for o in meshes for m in o.modifiers if (o.name, m.name) not in before]
    for m in made:
        if hasattr(m, "bake_directory"):
            m.bake_directory = ""           # no disk cache node (only the menu item makes jiggleNCache)
        if name:
            m.name = str(name)
    _shim._select_only(obs)
    return list(dict.fromkeys(m.name for m in made))


def CreateDiskCache(*args, **kwargs):
    """Deform > Jiggle > Jiggle Disk Cache (default options): no diskCache node here (Maya 2027.3 neither)."""
    _runtime("CreateDiskCache", args, kwargs)
    if not _shim._selection():
        raise RuntimeError("CreateDiskCache: select jiggled objects")
    return None


# --- Wire: Add Holder, baseWire connections ---------------------------------------------------------------------------

def _wire_nodes():
    from ..operators import wire_deformer
    return [(o, md) for o in bpy.context.scene.objects for md in getattr(o, "modifiers", ())
            if wire_deformer.is_wire(md)]


def AddHolder(*args, **kwargs):
    """Deform > Wire > Add Holder: the curves selected first become holders of the wire node(s) the curve selected
    last drives; the selection stays."""
    _runtime("AddHolder", args, kwargs)
    from ..operators import wire_deformer
    _object_mode()
    sel = _shim._selection()
    curves = [o for o in sel if o.type == 'CURVE']
    if len(curves) < 2:
        raise RuntimeError("AddHolder: select the wire curve, then the holder curve")
    wire, holders = curves[0], curves[1:]
    if not wire_deformer.wires_of_curve(wire):
        wire, holders = curves[-1], curves[:-1]
    nodes = [md.name for _o, md in wire_deformer.wires_of_curve(wire)]
    if not nodes:
        raise RuntimeError("AddHolder: the selection has no wire curve")
    rec = json.loads(wire.get(HOLDER_PROP, "{}"))
    for n in nodes:
        rec[n] = list(dict.fromkeys(rec.get(n, []) + [h.name for h in holders]))
    wire[HOLDER_PROP] = json.dumps(rec)
    return None


def _holders(node):
    out = []
    for ob in bpy.context.scene.objects:
        text = ob.get(HOLDER_PROP)
        if isinstance(text, str):
            out += [h for h in json.loads(text).get(node, []) if bpy.data.objects.get(h) is not None]
    return out


def wire(*args, **kwargs):
    """``wire``; also ``wire wire1 -q -holder`` (the holder curves Add Holder gave it)."""
    kw = dict(kwargs)
    if (kw.get("query") or kw.get("q")) and (kw.get("holder") or kw.get("hl")) and \
            set(kw) <= {"query", "q", "holder", "hl"}:
        names = [str(a) for a in _flatten(args)]
        return _holders(names[0]) if names else []
    return _BASE["wire"](*args, **kwargs)


def listConnections(*args, **kwargs):
    """``listConnections wire1.baseWire`` (-s): the wire node's base wire curves; the rest as before."""
    names = list(_flatten(args))
    if len(names) == 1 and isinstance(names[0], str) and "." in names[0] and \
            set(kwargs) <= {"source", "s", "destination", "d"}:
        node, attr = names[0].rsplit("|", 1)[-1].split(".", 1)
        if attr in ("baseWire", "bw") and bpy.data.objects.get(node) is None and \
                (kwargs.get("source", kwargs.get("s", True))):
            from ..operators import wire_deformer
            found = [md for _o, md in _wire_nodes() if md.name == node]
            if found:
                bases = [wire_deformer.get(md, "Base Wire") for md in found]
                out = list(dict.fromkeys(b.name for b in bases if b is not None))
                return out or None
    return _BASE["listConnections"](*args, **kwargs)


# --- ShrinkWrap: Remove Target / Remove Inner Object -----------------------------------------------------------------

def _keep_wrap(cmd):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        _r14c()._wrap_pick(cmd)          # the same selection check as Set Target / Set Inner Object
        return None
    fn.__name__ = cmd
    fn.__doc__ = (f"Deform > ShrinkWrap ({cmd}) with the wrapped object and a mesh selected: the shrinkWrap keeps "
                  "its target / inner object (Maya 2027.3).")
    return fn


RemoveShrinkWrapTarget = _keep_wrap("RemoveShrinkWrapTarget")
RemoveShrinkWrapInnerObject = _keep_wrap("RemoveShrinkWrapInnerObject")


# --- containerPublish / Unpublish Node -------------------------------------------------------------------------------

def _cov14():
    from . import cmds_cov14_ops
    return cmds_cov14_ops


def _asset_rec(name):
    from . import cmds_r11b_ops
    if name not in _cov14()._containers():
        raise RuntimeError(f"containerPublish: {name} is not an asset")
    return cmds_r11b_ops._node(name)


def _store(name, rec):
    from . import cmds_r11b_ops
    nodes = cmds_r11b_ops._nodes()
    nodes[name] = rec
    return None


def containerPublish(*args, **kwargs):
    """``containerPublish <asset>``: -publishNode (name, type) / -unpublishNode name / -bindNode (name, node) /
    -unbindNode name; -q -publishNode ([name, type, ...]) / -bindNode ([name, node, ...]), None when empty."""
    f = _Flags("containerPublish", kwargs)
    query = f.get("query", "q", False)
    pub = f.get("publishNode", "pn", None)
    unpub = f.get("unpublishNode", "upn", None)
    bind = f.get("bindNode", "bn", None)
    unbind = f.get("unbindNode", "ubn", None)
    f.get("inConnections", "inc", None)
    f.get("outConnections", "out", None)
    f.done()
    names = [str(a) for a in _flatten(args)]
    if len(names) != 1:
        raise RuntimeError("containerPublish: give one asset")
    rec = _asset_rec(names[0])
    pubs = [list(p) for p in rec.get("pub_nodes", ())]
    binds = [list(p) for p in rec.get("bind_nodes", ())]
    if query:
        if pub:
            return [x for p in pubs for x in p] or None
        if bind:
            return [x for p in binds for x in p] or None
        raise RuntimeError("containerPublish: query -publishNode or -bindNode")
    if pub is not None:
        pname, ptype = ([str(x) for x in _flatten([pub])] + [""])[:2]
        pubs = [p for p in pubs if p[0] != pname] + [[pname, ptype]]
    if bind is not None:
        pname, node = [str(x) for x in _flatten([bind])][:2]
        if pname not in [p[0] for p in pubs]:
            raise RuntimeError(f"containerPublish: {pname} is not a published node name of {names[0]}")
        if not _shim.objExists(node):
            raise RuntimeError(f"containerPublish: No object matches name: {node}")
        binds = [b for b in binds if b[0] != pname] + [[pname, node]]
    if unbind is not None:
        binds = [b for b in binds if b[0] != str(unbind)]
    if unpub is not None:
        pubs = [p for p in pubs if p[0] != str(unpub)]
        binds = [b for b in binds if b[0] != str(unpub)]
    rec["pub_nodes"], rec["bind_nodes"] = pubs, binds
    return _store(names[0], rec)


def UnpublishNode(*args, **kwargs):
    """Modify > Asset > Unpublish Node: the selected asset members' bound published node names leave their asset."""
    _runtime("UnpublishNode", args, kwargs)
    from . import cmds_cov15_ops
    for asset, node in cmds_cov15_ops._selected_members("UnpublishNode"):
        rec = _asset_rec(asset)
        names = {b[0] for b in rec.get("bind_nodes", ()) if b[1] == node}
        rec["bind_nodes"] = [list(b) for b in rec.get("bind_nodes", ()) if b[0] not in names]
        rec["pub_nodes"] = [list(p) for p in rec.get("pub_nodes", ()) if p[0] not in names]
        _store(asset, rec)
    return None
