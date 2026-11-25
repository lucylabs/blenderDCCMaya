# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: UV commands run through the kit's UV menu operators (what the menu item gives):
polyMapCut, polyMapSewMove, polyCylindricalProjection, polySphericalProjection, polyNormalizeUV, polyLayoutUV,
u3dLayout, u3dUnfold, u3dOptimize, polyOptUvs, polyEditUV, polyMoveUV, polyFlipUV, polyStraightenUVBorder,
polyPinUV, unfold (legacy), polyEvaluate -boundingBoxComponent2d / -boundingBox2d; and material assignment:
``sets -e -forceElement``, ``sets -renderable -noSurfaceShader -empty`` (a shading group), ``hyperShade -assign``.

UV components: ``pCube1.map[4]`` is Maya's UV id. Blender keeps one UV per face corner; the kit numbers Maya's UVs as
the distinct (vertex, UV position) pairs in ``uv_modify.maya_order``: a primitive's UVs by vertex id (a fresh plane /
cube: map id = vertex id), seam UVs after them, UVs made by a projection last in face-corner order (Maya numbers them
anew). UV
commands that edit UVs in place (polyEditUV, u3dLayout / Unfold / Optimize) leave one polyTweakUVN node, reused while
it is the newest, like Maya; the others leave their own node (polyMapCutN ...)."""

import json
import math
from contextlib import contextmanager

import bmesh
import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from .cmds_poly_ops import _history, _ignored
from .cmds_poly_ops2 import _COMP, call, components, edit, finish, inputs, targets

_CACHE = (("caching", "cch", None), ("nodeState", "nds", None))


@contextmanager
def _synced(context):
    """UV Sync Selection on while a UV command runs: it reads the components the command named."""
    ts = context.scene.tool_settings
    old = ts.use_uv_select_sync
    ts.use_uv_select_sync = True
    try:
        yield
    finally:
        ts.use_uv_select_sync = old


def _uv_command(cmd, args, kind, opid, props, node_type, ch, none_selected=False):
    context = bpy.context
    with _synced(context):
        if none_selected:
            # a whole mesh: nothing picked = every shell (the menu item's fallback)
            found = targets(cmd, args, kind)
            out = []
            with _history(context, ch):
                for ob, ids in found.items():
                    before = inputs(ob)
                    with edit(context, ob, kind, ids):
                        call(opid, cmd, **props)
                    node = finish(context, ob, before, node_type, ch)
                    if node is not None:
                        out.append(node)
            _shim._select_only(list(found))
            return out
        return components(cmd, args, kind, lambda ob, ids: call(opid, cmd, **props), node_type, ch)


def _tweak(context, ob, before):
    """polyEditUV / u3d*: the polyTweakUV node (the newest one again when it is the newest node)."""
    from ..marking import rmb_nodes
    nodes = rmb_nodes.input_nodes(ob)
    if before and nodes and nodes[0][0] == before[0] and nodes[0][1] == "polyTweakUV":
        return nodes[0][0]
    return finish(context, ob, before, "polyTweakUV")


# --- cut / sew / projections / normalize ------------------------------------------------------------------------

def polyMapCut(*args, **kwargs):
    """``polyMapCut pCube1.e[1]`` = UV > Cut UV Edges; returns [polyMapCutN]."""
    f = _Flags("polyMapCut", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMapCut", (("moveratio", "mr", None), *_CACHE))
    f.done()
    return _uv_command("polyMapCut", args, "e", "allset.uv_cut", {"mesh_select": True}, "polyMapCut", ch)


def polyMapSewMove(*args, **kwargs):
    """``polyMapSewMove pCube1.e[10]`` = UV Editor > Move and Sew (the smaller shell moves to the other);
    returns [polyMapSewMoveN]."""
    f = _Flags("polyMapSewMove", kwargs)
    lps = f.get("limitPieceSize", "lps", False)
    nf = int(f.get("numberFaces", "nf", 10))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMapSewMove", (("uvSetName", "uvs", None), ("worldSpace", "ws", None), *_CACHE))
    f.done()
    return _uv_command("polyMapSewMove", args, "e", "allset.uv_move_sew", {"limit": bool(lps), "faces": nf},
                       "polyMapSewMove", ch)


_ROUND_IGNORED = (("insertBeforeDeformers", "ibd", None), ("createNewMap", "cm", False), ("uvSetName", "uvs", None),
                  ("worldSpace", "ws", None), ("projectionCenter", "pc", None), ("projectionCenterX", "pcx", None),
                  ("projectionCenterY", "pcy", None), ("projectionCenterZ", "pcz", None),
                  ("projectionHorizontalSweep", "phs", None), ("projectionHeight", "ph", None),
                  ("projectionScale", "ps", None), ("projectionScaleU", "psu", None),
                  ("projectionScaleV", "psv", None), ("radius", "r", None), ("rotate", "ro", None),
                  ("rotateX", "rx", None), ("rotateY", "ry", None), ("rotateZ", "rz", None),
                  ("rotationAngle", "ra", None), ("seamCorrect", "sc", None), ("imageCenter", "ic", None),
                  ("imageCenterX", "icx", None), ("imageCenterY", "icy", None), ("imageScale", "is", None),
                  ("imageScaleU", "isu", None), ("imageScaleV", "isv", None), ("smartFit", "sf", None),
                  *_CACHE)


def _round(cmd, args, kwargs, opid, node_type):
    f = _Flags(cmd, kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, cmd, _ROUND_IGNORED)
    f.done()
    context = bpy.context
    found = targets(cmd, args, "f")
    if not found:
        raise RuntimeError(f"{cmd}: no mesh or faces given or selected")
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            with edit(context, ob, "f", ids):
                call(opid, cmd)
            node = finish(context, ob, before, node_type, ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


def polyCylindricalProjection(*args, **kwargs):
    """``polyCylindricalProjection pCylinder1.f[*]`` = UV > Cylindrical; returns [polyCylProjN]."""
    return _round("polyCylindricalProjection", args, kwargs, "allset.uv_cylindrical", "polyCylProj")


def polySphericalProjection(*args, **kwargs):
    """``polySphericalProjection pSphere1.f[*]`` = UV > Spherical; returns [polySphProjN]."""
    return _round("polySphericalProjection", args, kwargs, "allset.uv_spherical", "polySphProj")


_ALONG = {0: 'UV', 1: 'U', 2: 'V'}


def polyNormalizeUV(*args, **kwargs):
    """``polyNormalizeUV pPlane1 -nt 1 -pa 1`` = UV > Normalize (-normalizeType 0: each face, 1: together;
    -normalizeDirection 0 / 1 / 2: UV / U / V; -preserveAspectRatio; -centerOnTile); returns [polyNormalizeUVN]."""
    f = _Flags("polyNormalizeUV", kwargs)
    nt = int(f.get("normalizeType", "nt", 1))
    nd = int(f.get("normalizeDirection", "nd", 0))
    pa = f.get("preserveAspectRatio", "pa", True)
    cot = f.get("centerOnTile", "cot", True)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyNormalizeUV", _CACHE)
    f.done()
    if nd not in _ALONG:
        raise RuntimeError(f"polyNormalizeUV: -normalizeDirection {nd} is not supported (0, 1, 2)")
    props = {"along": _ALONG[nd], "each_face": nt == 0, "keep_aspect": bool(pa), "closest_tile": bool(cot)}
    return _uv_command("polyNormalizeUV", args, "f", "allset.uv_normalize", props, "polyNormalizeUV", ch)


# --- layout / unfold / optimize --------------------------------------------------------------------------------

def _option_values(key):
    from ..operators import option_windows
    return dict(option_windows.current(key))


def _uv_tool(cmd, args, opid, values, node, ch=True):
    """Run a UV option-window operator (``options`` JSON) on whole meshes (every shell) or the named faces."""
    context = bpy.context
    found = targets(cmd, args, "f")
    if not found:
        raise RuntimeError(f"{cmd}: no mesh or faces given or selected")
    out = []
    with _synced(context), _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            with edit(context, ob, "f", ids):
                call(opid, cmd, options=json.dumps(values))
            n = _tweak(context, ob, before) if node == "polyTweakUV" else finish(context, ob, before, node, ch)
            if n is not None:
                out.append(n)
    _shim._select_only(list(found))
    return out


def _map_size(res):
    from ..operators.uv_layout import MAP_SIZES
    return str(int(res)) if str(int(res)) in MAP_SIZES else None


def polyLayoutUV(*args, **kwargs):
    """``polyLayoutUV pCube1 -l 2 -sc 1 -ps 5`` = UV > Layout (legacy): -layout 0 none / 1 along U / 2 into the
    square, -scale 0 none / 1 uniform / 2 stretch, -percentageSpace between shells (percent of the square),
    -rotateForBestFit 0 / 1 / 2 (off / 90 degrees / free); returns [polyLayoutUVN]."""
    f = _Flags("polyLayoutUV", kwargs)
    v = _option_values("uv_layout")
    sc = int(f.get("scale", "sc", 1))
    ps = float(f.get("percentageSpace", "ps", 0.0))
    rbf = int(f.get("rotateForBestFit", "rbf", 0))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyLayoutUV", (("layout", "l", None), ("layoutMethod", "lm", None), ("flipReversed", "fr", None),
                                 ("separate", "se", None), ("worldSpace", "ws", None), ("uvSetName", "uvs", None),
                                 *_CACHE))
    f.done()
    # Maya lays the shells out with -ps percent around them and scales the whole back into the square: the
    # padding is p / (1 + 2p) of the square
    p = max(ps, 0.0) / 100.0
    v.update(scale_mode=("Off", "Uniform", "Non-Uniform")[max(0, min(sc, 2))], rotate=rbf != 0,
             rotate_step=90.0 if rbf == 1 else 45.0, padding_units="UV", shell_padding=p / (1 + 2 * p),
             tile_padding=0.0)
    return _uv_tool("polyLayoutUV", args, "allset.uv_layout", v, "polyLayoutUV", ch)


def u3dLayout(*args, **kwargs):
    """``u3dLayout pCube1 -res 256 -scl 1 -spc 0.0078 -mar 0.0078 -box 0 1 0 1`` = UV > Layout (Unfold3D): -scale
    0 off / 1 uniform / 2 non-uniform, -shellSpacing / -tileMargin in UV units, -layoutBox the packing region,
    -rotateStep / -rotateMin / -rotateMax shell turns. Returns nothing like Maya (the UVs change in the
    polyTweakUVN node)."""
    f = _Flags("u3dLayout", kwargs)
    v = _option_values("uv_layout")
    res = f.get("resolution", "res")
    scl = f.get("scale", "scl")
    spc = f.get("shellSpacing", "spc")
    mar = f.get("tileMargin", "mar")
    box = f.get("layoutBox", "box")
    rst = f.get("rotateStep", "rst")
    rmn = f.get("rotateMin", "rmn")
    rmx = f.get("rotateMax", "rmx")
    _ignored(f, "u3dLayout", (("preScaleMode", "psc", None), ("preRotateMode", "rot", None),
                              ("translate", "trs", None), ("mutations", "mut", None), ("packBox", "pbx", None),
                              ("multiObject", "mo", None), ("tileAssignment", "ta", None),
                              ("tileU", "tu", None), ("tileV", "tv", None), ("spaceBetweenTiles", "sbt", None),
                              ("layoutMode", "lm", None), ("uvSetName", "uvs", None), ("iterations", "ite", None)))
    f.done()
    if res is not None and _map_size(res):
        v["map_size"] = _map_size(res)
    if scl is not None:
        v["scale_mode"] = ("Off", "Uniform", "Non-Uniform")[max(0, min(int(scl), 2))]
    if spc is not None or mar is not None:
        v["padding_units"] = "UV"
        v["shell_padding"] = float(spc or 0.0)
        v["tile_padding"] = float(mar or 0.0)
    if box is not None:
        b = [float(x) for x in box]
        v.update(region="Custom", region_min_u=b[0], region_max_u=b[1], region_min_v=b[2], region_max_v=b[3])
    if rst is not None or rmn is not None or rmx is not None:
        step = float(rst or 0.0)
        v.update(rotate=step > 0 and float(rmx or 0.0) > float(rmn or 0.0), rotate_step=step or 90.0)
    _uv_tool("u3dLayout", args, "allset.uv_layout", v, "polyTweakUV")
    return None


def u3dUnfold(*args, **kwargs):
    """``u3dUnfold pPlane1 -ite 1 -p 0 -bi 1 -tf 1`` = UV > Unfold (Unfold3D): -iterations, -pack (Layout after),
    -triangleflip (prevent flips). Returns nothing like Maya (polyTweakUVN)."""
    f = _Flags("u3dUnfold", kwargs)
    v = _option_values("uv_unfold")
    ite = f.get("iterations", "ite")
    pack = f.get("pack", "p")
    tf = f.get("triangleflip", "tf")
    _ignored(f, "u3dUnfold", (("borderintersection", "bi", None), ("mapsize", "ms", None),
                              ("roomspace", "rs", None), ("uvSetName", "uvs", None)))
    f.done()
    if ite is not None:
        v["iterations"] = int(ite)
    if pack is not None:
        v["layout_uvs"] = bool(int(pack))
    if tf is not None:
        v["prevent_flips"] = bool(int(tf))
    _uv_tool("u3dUnfold", args, "allset.uv_unfold", v, "polyTweakUV")
    return None


def u3dOptimize(*args, **kwargs):
    """``u3dOptimize pPlane1 -ite 1 -pow 1 -sa 1 -tf 1`` = UV > Optimize (Unfold3D): -iterations, -power, -surfangle,
    -triangleflip. Returns nothing like Maya (polyTweakUVN)."""
    f = _Flags("u3dOptimize", kwargs)
    v = _option_values("uv_optimize")
    ite = f.get("iterations", "ite")
    pw = f.get("power", "pow")
    sa = f.get("surfangle", "sa")
    tf = f.get("triangleflip", "tf")
    _ignored(f, "u3dOptimize", (("borderintersection", "bi", None), ("mapsize", "ms", None),
                                ("roomspace", "rs", None), ("uvSetName", "uvs", None)))
    f.done()
    from ..operators import uv_optimize
    v["method"] = "Unfold3D" if v.get("method") == uv_optimize.LEGACY else v.get("method", "Unfold3D")
    if ite is not None:
        v["iterations"] = int(ite)
    if pw is not None:
        # Maya's -power 1 is the window's Power 100 (full strength)
        v["power"] = int(round(float(pw) * 100)) if float(pw) <= 1 else int(pw)
    if sa is not None:
        v["surfangle"] = float(sa)
    if tf is not None:
        v["prevent_flips"] = bool(int(tf))
    _uv_tool("u3dOptimize", args, "allset.uv_optimize", v, "polyTweakUV")
    return None


def polyOptUvs(*args, **kwargs):
    """``polyOptUvs pPlane1 -i 5`` = UV > Optimize, Legacy (relax): -iterations, -pinUvBorder,
    -pinSelected; returns [polyOptUvsN]."""
    from ..operators import uv_optimize
    f = _Flags("polyOptUvs", kwargs)
    v = _option_values("uv_optimize")
    it = f.get("iterations", "i")
    pin_border = f.get("pinUvBorder", "pub")
    pin_sel = f.get("pinSelected", "ps")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyOptUvs", (("applyToShell", "as", None), ("areaWeight", "aw", None),
                               ("globalBlend", "gb", None), ("globalMethodBlend", "gmb", None),
                               ("optimizeAxis", "oa", None), ("stoppingThreshold", "ste", None),
                               ("useScale", "us", None), ("scale", "s", None), ("uvSetName", "uvs", None),
                               ("worldSpace", "ws", None), *_CACHE))
    f.done()
    v["method"] = uv_optimize.LEGACY
    if it is not None:
        v["max_iterations"] = max(1, min(int(it), 10))
    if pin_border is not None:
        v["pin_border"] = bool(int(pin_border))
    if pin_sel is not None:
        v["pin_uvs"] = bool(int(pin_sel))
        v["pin_which"] = uv_optimize.PIN_WHICH[0]
    return _uv_tool("polyOptUvs", args, "allset.uv_optimize", v, "polyOptUvs", ch)


# --- polyEditUV ---------------------------------------------------------------------------------------------------

def uv_points(me, uv_layer=None):
    """Maya UV ids of mesh ``me``: [[loop index, ...] per UV], the distinct (vertex, UV position) pairs in
    ``uv_modify.maya_order`` (the numbering polyListComponentConversion -toUV gives)."""
    layer = uv_layer or me.uv_layers.active
    if layer is None:
        return []
    from ..operators.uv_modify import unmapped_faces
    gone = unmapped_faces(me, layer)        # polyMapDel: faces without UVs have no UV ids
    groups = {}
    for poly in me.polygons:
        if poly.index in gone:
            continue
        for li in poly.loop_indices:
            v = me.loops[li].vertex_index
            uv = layer.data[li].uv
            key = (v, round(uv[0], 6), round(uv[1], 6))
            groups.setdefault(key, []).append(li)
    from ..operators.uv_modify import CUT_BORN, PROJECTED, maya_order
    loops = me.loops
    attr = me.attributes.get(PROJECTED)
    projected = born = None
    if attr is not None and attr.domain == 'FACE':
        face_of = [0] * len(me.loops)
        for p in me.polygons:
            for li in p.loop_indices:
                face_of[li] = p.index
        flags = [d.value for d in attr.data]
        projected = (lambda li: flags[face_of[li]])
        cut = me.attributes.get(CUT_BORN)
        if cut is not None and cut.domain == 'CORNER':
            marks = [d.value for d in cut.data]
            born = marks.__getitem__
    return maya_order(sorted(groups.values(), key=lambda ls: ls[0]), lambda li: loops[li].vertex_index, projected,
                      (lambda li: li) if projected is not None else None, born)


def _uv_targets(cmd, args):
    """{object: [Maya UV ids] or None} from ``pPlane1.map[4]`` names (a bare mesh / faces: their UVs)."""
    names = list(_flatten(args))
    if not names:
        names = [o.name for o in _shim._selection() if o.type == 'MESH']
    out = {}
    for n in names:
        m = _COMP.match(str(n))
        if m is None:
            out[_shim._object(n)] = None
            continue
        ob = _shim._object(m.group(1))
        pts = uv_points(ob.data)
        kind = m.group(2)
        lo, hi = (0, None) if m.group(3) == "*" else (int(m.group(3)), int(m.group(4) or m.group(3)))
        if kind == "map":
            ids = range(len(pts)) if hi is None else range(lo, hi + 1)
            for i in ids:
                if not 0 <= i < len(pts):
                    raise RuntimeError(f"{cmd}: {ob.name}.map[{i}] does not exist")
            if out.get(ob, []) is not None:
                out.setdefault(ob, []).extend(ids)
        elif kind == "f":
            faces = set(range(len(ob.data.polygons)) if hi is None else range(lo, hi + 1))
            loops = {li for fi in faces for li in ob.data.polygons[fi].loop_indices}
            ids = [i for i, p in enumerate(pts) if loops & set(p)]
            if out.get(ob, []) is not None:
                out.setdefault(ob, []).extend(ids)
        else:
            raise RuntimeError(f"{cmd}: {n} is not a UV")
    return out


def polyEditUV(*args, **kwargs):
    """``polyEditUV pPlane1.map[4] -u 0.2 -v 0.1`` = move (-u -v, relative by default), rotate (-angle, degrees
    counter-clockwise) and scale (-scaleU -scaleV) UVs about the pivot (-pivotU -pivotV); ``-q`` the UV positions.
    The UVs change in the polyTweakUVN node; returns nothing."""
    f = _Flags("polyEditUV", kwargs)
    query = f.get("query", "q", False)
    rel = f.get("relative", "r", True)
    u = f.get("uValue", "u")
    v = f.get("vValue", "v")
    pu = float(f.get("pivotU", "pu", 0.0))
    pv = float(f.get("pivotV", "pv", 0.0))
    angle = f.get("angle", "a")
    su = f.get("scaleU", "su")
    sv = f.get("scaleV", "sv")
    _ignored(f, "polyEditUV", (("uvSetName", "uvs", None), ("rotateRatio", "rr", None),
                               ("rotation", "rot", None), ("scale", "s", None)))
    f.done()
    found = _uv_targets("polyEditUV", args)
    if query:
        out = []
        for ob, ids in found.items():
            pts = uv_points(ob.data)
            layer = ob.data.uv_layers.active
            for i in (range(len(pts)) if ids is None else ids):
                out += list(layer.data[pts[i][0]].uv)
        return out
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    pivot = Vector((pu, pv))
    for ob, ids in found.items():
        me = ob.data
        layer = me.uv_layers.active
        if layer is None:
            raise RuntimeError(f"polyEditUV: {ob.name} has no UVs")
        before = inputs(ob)
        pts = uv_points(me)
        for i in (range(len(pts)) if ids is None else sorted(set(ids))):
            for li in pts[i]:
                p = Vector(layer.data[li].uv)
                if su is not None or sv is not None:
                    p = pivot + Vector(((p.x - pivot.x) * float(1.0 if su is None else su),
                                        (p.y - pivot.y) * float(1.0 if sv is None else sv)))
                if angle:
                    a = math.radians(float(angle))
                    d = p - pivot
                    p = pivot + Vector((d.x * math.cos(a) - d.y * math.sin(a), d.x * math.sin(a) + d.y * math.cos(a)))
                if u is not None or v is not None:
                    if rel:
                        p += Vector((float(u or 0.0), float(v or 0.0)))
                    else:
                        p = Vector((p.x if u is None else float(u), p.y if v is None else float(v)))
                layer.data[li].uv = p
        me.update()
        _tweak(context, ob, before)
    return None


@contextmanager
def _edit_flushed():
    """Object mode while counts are read, Edit Mode (same objects, same components) again after: a mesh in Edit Mode
    has no UV data through the API (its UV layers read as empty), so UV counts / shells need the flushed mesh."""
    context = bpy.context
    if context.mode != 'EDIT_MESH' or context.view_layer.objects.active is None:
        yield
        return
    bpy.ops.object.mode_set(mode='OBJECT')
    try:
        yield
    finally:
        if context.view_layer.objects.active is not None and context.mode == 'OBJECT':
            bpy.ops.object.mode_set(mode='EDIT')


def polyEvaluate(*args, **kwargs):
    """``polyEvaluate`` with Maya's UV bounding boxes on top of the counts (cmds_poly.polyEvaluate):
    ``-boundingBoxComponent2d`` of the named UVs / faces, ``-boundingBox2d`` of every UV, as ((umin, umax),
    (vmin, vmax))."""
    from . import cmds_poly
    kw = dict(kwargs)
    bc2 = any(kw.pop(k, False) for k in ("boundingBoxComponent2d", "bc2"))
    b2 = any(kw.pop(k, False) for k in ("boundingBox2d", "b2"))
    if not (bc2 or b2):
        with _edit_flushed():
            return cmds_poly.polyEvaluate(*args, **kwargs)
    f = _Flags("polyEvaluate", kw)
    f.get("accurateEvaluation", "ae", False)
    f.done()
    found = _uv_targets("polyEvaluate", args)
    us, vs = [], []
    for ob, ids in found.items():
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
        layer = ob.data.uv_layers.active
        if layer is None:
            continue
        pts = uv_points(ob.data)
        for i in (range(len(pts)) if (ids is None or b2) else ids):
            p = layer.data[pts[i][0]].uv
            us.append(p[0])
            vs.append(p[1])
    if not us:
        raise RuntimeError("polyEvaluate: no UVs to measure")
    return ((min(us), max(us)), (min(vs), max(vs)))


def polyMoveUV(*args, **kwargs):
    """``polyMoveUV pCube1.f[2:3] -tu 0.25 -tv -0.1 -ra 15 -pvu 0.5 -pvv 0.5`` = the UVs (of the faces: every UV they
    use, shared with neighbours too) scaled (-scaleU -scaleV) and turned (-rotationAngle, degrees counter-clockwise)
    about the pivot, then moved (-translateU -translateV); returns [polyMoveUVN]."""
    f = _Flags("polyMoveUV", kwargs)
    tu = float(f.get("translateU", "tu", 0.0))
    tv = float(f.get("translateV", "tv", 0.0))
    t = f.get("translate", "t")
    if t is not None:
        tu, tv = float(t[0]), float(t[1])
    angle = float(f.get("rotationAngle", "ra", 0.0))
    pu = float(f.get("pivotU", "pvu", 0.0))
    pv = float(f.get("pivotV", "pvv", 0.0))
    su = float(f.get("scaleU", "su", 1.0))
    sv = float(f.get("scaleV", "sv", 1.0))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMoveUV", (("random", "rn", None), ("axisLen", "l", None), ("axisLenX", "lx", None),
                               ("axisLenY", "ly", None), ("pivot", "pv", None), ("scale", "s", None),
                               ("rotationAngleX", "rx", None), ("uvSetName", "uvs", None), *_CACHE))
    f.done()
    found = _uv_targets("polyMoveUV", args)
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    pivot = Vector((pu, pv))
    a = math.radians(angle)
    ca, sa = math.cos(a), math.sin(a)
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            me = ob.data
            layer = me.uv_layers.active
            if layer is None:
                raise RuntimeError(f"polyMoveUV: {ob.name} has no UVs")
            before = inputs(ob)
            pts = uv_points(me)
            for i in (range(len(pts)) if ids is None else sorted(set(ids))):
                for li in pts[i]:
                    d = Vector(layer.data[li].uv) - pivot
                    d = Vector((d.x * su, d.y * sv))
                    layer.data[li].uv = pivot + Vector((d.x * ca - d.y * sa, d.x * sa + d.y * ca)) + Vector((tu, tv))
            me.update()
            node = finish(context, ob, before, "polyMoveUV", ch)
            if node is not None:
                out.append(node)
    return out


def polyFlipUV(*args, **kwargs):
    """``polyFlipUV pCube1.f[1] -ft 0 -local`` = UV Toolkit Flip U / V on the faces' UVs (-flipType 0 U / 1 V):
    -local about the centre of their UV bounding box, else about (-pivotU, -pivotV) (0, 0 unless -usePivot gives
    them). Only the named faces' corners change (a face flipped alone gets UVs of its own, like Maya); returns
    [polyFlipUVN]."""
    f = _Flags("polyFlipUV", kwargs)
    ft = int(f.get("flipType", "ft", 0))
    local = f.get("local", "l", False)
    pu = float(f.get("pivotU", "pu", 0.0))
    pv = float(f.get("pivotV", "pv", 0.0))
    up = f.get("usePivot", "up", False)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyFlipUV", (("uvSetName", "uvs", None), ("worldSpace", "ws", None), *_CACHE))
    f.done()
    if ft not in (0, 1):
        raise RuntimeError(f"polyFlipUV: -flipType {ft} is not 0 (U) or 1 (V)")
    if any(".map[" in str(n) for n in _flatten(args)):
        return _flip_uvs(args, ft, local, up, (pu, pv), ch)
    found = targets("polyFlipUV", args, "f")
    if not found:
        raise RuntimeError("polyFlipUV: no mesh or faces given or selected")
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            me = ob.data
            layer = me.uv_layers.active
            if layer is None:
                raise RuntimeError(f"polyFlipUV: {ob.name} has no UVs")
            before = inputs(ob)
            polys = me.polygons if ids is None else [me.polygons[i] for i in sorted(set(ids))]
            loops = [li for p in polys for li in p.loop_indices]
            if local and not up and loops:
                vals = [layer.data[li].uv[ft] for li in loops]
                c = (min(vals) + max(vals)) / 2
            else:
                c = (pu, pv)[ft]
            for li in loops:
                p = Vector(layer.data[li].uv)
                p[ft] = 2 * c - p[ft]
                layer.data[li].uv = p
            me.update()
            node = finish(context, ob, before, "polyFlipUV", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


def _flip_uvs(args, ft, local, use_pivot, pivot, ch):
    """polyFlipUV on UV components (``pCube1.map[*]``): the named UVs flip about the middle of their UV bounding box
    (Maya's UV Editor Flip: the UVs stay where they were), about (-pivotU, -pivotV) with -usePivot."""
    found = _uv_targets("polyFlipUV", args)
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            me = ob.data
            layer = me.uv_layers.active
            if layer is None:
                raise RuntimeError(f"polyFlipUV: {ob.name} has no UVs")
            before = inputs(ob)
            pts = uv_points(me)
            loops = [li for i in (range(len(pts)) if ids is None else sorted(set(ids))) for li in pts[i]]
            if use_pivot or not loops:
                c = pivot[ft]
            else:
                vals = [layer.data[li].uv[ft] for li in loops]
                c = (min(vals) + max(vals)) / 2
            for li in loops:
                p = Vector(layer.data[li].uv)
                p[ft] = 2 * c - p[ft]
                layer.data[li].uv = p
            me.update()
            node = finish(context, ob, before, "polyFlipUV", ch)
            if node is not None:
                out.append(node)
    return out


def polyStraightenUVBorder(*args, **kwargs):
    """``polyStraightenUVBorder pPlane1.map[1:3] -c 0 -pl 1 -bo 0`` = UV Toolkit Straighten Border on the named border
    UVs (runs joined across -gapTolerance unselected UVs, default 5; a run closing the whole border stays, like
    Maya); only -curvature 0, -preserveLength 1, -blendOriginal 0 (the defaults). Returns
    [polyStraightenUVBorderN]."""
    import bmesh
    from ..operators import uv_modify
    f = _Flags("polyStraightenUVBorder", kwargs)
    c = float(f.get("curvature", "c", 0.0))
    pl = float(f.get("preserveLength", "pl", 1.0))
    bo = float(f.get("blendOriginal", "bo", 0.0))
    gap = int(f.get("gapTolerance", "gt", uv_modify.GAP_TOLERANCE))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyStraightenUVBorder", (("uvSetName", "uvs", None), *_CACHE))
    f.done()
    if c != 0.0 or pl != 1.0 or bo != 0.0:
        raise RuntimeError("polyStraightenUVBorder: only -curvature 0 -preserveLength 1 -blendOriginal 0 are supported")
    found = _uv_targets("polyStraightenUVBorder", args)
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            bm = bmesh.new()
            try:
                bm.from_mesh(ob.data)
                uv = bm.loops.layers.uv.active
                if uv is None:
                    raise RuntimeError(f"polyStraightenUVBorder: {ob.name} has no UVs")
                uv_modify._index_loops(bm)
                pts, where = uv_modify.all_points(bm, uv)
                chosen = set(range(len(pts)) if ids is None else ids)
                for g in uv_modify.shells(bm, uv):
                    for cyc in uv_modify.border_cycles(g, uv, where):
                        uv_modify.straighten(cyc, uv_modify.straighten_chains(cyc, chosen, gap), pts, uv)
                bm.to_mesh(ob.data)
            finally:
                bm.free()
            ob.data.update()
            node = finish(context, ob, before, "polyStraightenUVBorder", ch)
            if node is not None:
                out.append(node)
    return out


def pinned(me):
    """Face-corner indices of ``me`` whose UV is pinned (Blender's per-corner UV pins)."""
    bm = bmesh.new()
    try:
        bm.from_mesh(me)
        uv = bm.loops.layers.uv.active
        out, li = [], 0
        for face in bm.faces:
            for loop in face.loops:
                if uv is not None and loop[uv].pin_uv:
                    out.append(li)
                li += 1
        return out
    finally:
        bm.free()


def polyPinUV(*args, **kwargs):
    """``polyPinUV pPlane1.map[0] pPlane1.map[4] -value 1 1`` = UV Toolkit Pin: -operation 0 sets the named UVs'
    pins (-value per UV, the last one repeats), 1 unpins the named UVs (Unpin Selection), 2 unpins every UV of the
    meshes (what Maya 2027 does for Invert Pinning's -operation 2); -unpinned alone changes nothing (Maya leaves no
    node either). ``-q -value`` = the named UVs' pins (1.0 / 0.0). Blender keeps a pin per face corner: every
    corner of the UV. Returns [polyPinUVN]."""
    f = _Flags("polyPinUV", kwargs)
    query = f.get("query", "q", False)
    values = f.get("value", "v", None)
    op = int(f.get("operation", "op", 0))
    unpinned = f.get("unpinned", "unp", False)
    ch = f.get("createHistory", "ch", True)
    _ignored(f, "polyPinUV", (("uvSetName", "uvs", None), *_CACHE))
    f.done()
    found = _uv_targets("polyPinUV", args)
    if query:
        out = []
        for ob, ids in found.items():
            pts = uv_points(ob.data)
            pins = set(pinned(ob.data))
            out += [1.0 if any(li in pins for li in pts[i]) else 0.0
                    for i in (range(len(pts)) if ids is None else ids)]
        return out
    if op not in (0, 1, 2):
        raise RuntimeError(f"polyPinUV: -operation {op} is not 0 (set), 1 (unpin) or 2 (unpin all)")
    if unpinned and op == 0:
        return []
    if values is None:
        values = [1.0]
    elif not isinstance(values, (list, tuple)):
        values = [values]
    values = [float(x) for x in values] or [1.0]
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            me = ob.data
            layer = me.uv_layers.active
            if layer is None:
                raise RuntimeError(f"polyPinUV: {ob.name} has no UVs")
            before = inputs(ob)
            pts = uv_points(me)
            want = {}
            if op != 2:
                for n, i in enumerate(range(len(pts)) if ids is None else ids):
                    for li in pts[i]:
                        want[li] = values[min(n, len(values) - 1)] > 0.5 if op == 0 else False
            bm = bmesh.new()       # pins through BMesh: Blender makes the pin attribute on demand
            try:
                bm.from_mesh(me)
                uv = bm.loops.layers.uv.active
                li = 0
                for face in bm.faces:
                    for loop in face.loops:
                        if op == 2:
                            loop[uv].pin_uv = False
                        elif li in want:
                            loop[uv].pin_uv = want[li]
                        li += 1
                bm.to_mesh(me)
            finally:
                bm.free()
            me.update()
            node = finish(context, ob, before, "polyPinUV", ch)
            if node is not None:
                out.append(node)
    return out


def _legacy_unfold(ob, ids, pin_border, pin_selected):
    """Maya's legacy Unfold on the shells of UVs ``ids`` (None = all) of ``ob``: the free UVs settle where each is
    the average of its neighbours, weighted by the square root of the 3D edge length (fits Maya's result on a
    bumped plane to 7e-4); border / selected / pinned UVs hold. A shell with fewer than two held UVs is unfolded
    by the kit's Unfold instead. Returns the shells changed."""
    import bmesh
    import numpy as np
    from ..operators import uv_modify, uv_optimize_math
    from ..operators.uv_islands import islands
    me = ob.data
    bm = bmesh.new()
    try:
        bm.from_mesh(me)
        uv = bm.loops.layers.uv.active
        uv_modify._index_loops(bm)
        pts, where = uv_modify.all_points(bm, uv)
        chosen = set(range(len(pts)) if ids is None else ids)
        mw = ob.matrix_world
        done = 0
        for isl in islands(bm, uv, list(bm.faces)):
            mine = sorted({where[l] for f in isl for l in f.loops})
            if not chosen & set(mine):
                continue
            pos = {g: k for k, g in enumerate(mine)}
            P = np.array([tuple(mw @ pts[g][0].vert.co) for g in mine], float)
            U = np.array([tuple(pts[g][0][uv].uv) for g in mine], float)
            polys = [[pos[where[l]] for l in f.loops] for f in isl]
            count = {}
            for poly in polys:
                for k, a in enumerate(poly):
                    b = poly[(k + 1) % len(poly)]
                    key = (a, b) if a < b else (b, a)
                    count[key] = count.get(key, 0) + 1
            held = np.array([any(l[uv].pin_uv for l in pts[g]) for g in mine])
            if pin_border:
                for (a, b), n in count.items():
                    if n == 1:
                        held[a] = held[b] = True
            if pin_selected:
                held |= np.array([g in chosen for g in mine])
            if held.sum() < 2:
                continue
            W = {key: float(np.sqrt(np.linalg.norm(P[key[0]] - P[key[1]]))) for key in count}
            new = uv_optimize_math.relax(U, W, held, iterations=max(4 * len(mine), 50))
            for g, p in zip(mine, new):
                for l in pts[g]:
                    l[uv].uv = (float(p[0]), float(p[1]))
            done += 1
        bm.to_mesh(me)
    finally:
        bm.free()
    me.update()
    return done


def unfold(*args, **kwargs):
    """``unfold pPlane1.map[*] -pub 1 -ps 0`` = UV > Unfold, Legacy: relaxes the shells of the named UVs against the
    3D surface (see ``_legacy_unfold``) with -pinUvBorder / -pinSelected; Blender's UV pins hold too. The UVs change
    in the polyTweakUVN node; returns the number of shells changed."""
    f = _Flags("unfold", kwargs)
    pin_border = f.get("pinUvBorder", "pub", False)
    pin_sel = f.get("pinSelected", "ps", True)
    _ignored(f, "unfold", (("iterations", "i", None), ("stoppingThreshold", "ste", None),
                           ("globalBlend", "gb", None), ("globalMethodBlend", "gmb", None),
                           ("optimizeAxis", "oa", None), ("useScale", "us", None), ("scale", "s", None),
                           ("areaWeight", "aw", None), ("uvSetName", "uvs", None)))
    f.done()
    found = _uv_targets("unfold", args)
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    total = 0
    for ob, ids in found.items():
        if ob.data.uv_layers.active is None:
            raise RuntimeError(f"unfold: {ob.name} has no UVs")
        before = inputs(ob)
        total += _legacy_unfold(ob, ids, bool(pin_border), bool(pin_sel))
        _tweak(context, ob, before)
    _shim._select_only(list(found))
    return total


# --- material assignment ----------------------------------------------------------------------------------------

_SG_PROP = "allset_cmds_shading_groups"     # scene: {shading group name: material name or ""} made by sets -renderable


def _groups(scene=None):
    scene = scene or bpy.context.scene
    d = scene.get(_SG_PROP)
    return dict(d.to_dict()) if d is not None and hasattr(d, "to_dict") else dict(d or {})


def _store_groups(groups):
    bpy.context.scene[_SG_PROP] = groups


def _material_of_group(name):
    """The material a shading group name stands for: one made by ``sets -renderable`` and connected, or the kit's
    <material>SG / initialShadingGroup."""
    from ..operators import material as mat_ops
    g = _groups()
    if name in g:
        mat = bpy.data.materials.get(g[name]) if g[name] else None
        return mat if mat is not None else mat_ops.default_material()
    for mat in bpy.data.materials:
        if mat_ops.shading_group_name(mat) == name:
            return mat
    if name == mat_ops.DEFAULT_GROUP:
        return mat_ops.default_material()
    return None


def assign_material(mat, names):
    """Maya material assignment of ``mat`` to objects and face components (``pCube1.f[0:1]``)."""
    from ..operators import material as mat_ops
    context = bpy.context
    whole, faces = [], {}
    for n in _flatten(names):
        m = _COMP.match(str(n))
        if m is None:
            ob = _shim._object(n)
            if ob not in whole:
                whole.append(ob)
            continue
        if m.group(2) != "f":
            raise RuntimeError(f"sets: {n}: only objects and faces take a material")
        ob = _shim._object(m.group(1))
        found = targets("sets", [n], "f")
        ids = found[ob]
        if ids is None:
            whole.append(ob)
        else:
            faces.setdefault(ob, []).extend(ids)
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in whole:
        mat_ops.assign_object(ob, mat)
    for ob, ids in faces.items():
        with edit(context, ob, "f", ids):
            mat_ops.assign_faces(ob, mat)
    return whole + list(faces)


def sets(*args, **kwargs):
    """``sets`` with Maya's shading-group forms on top of the kit's sets (cmds_sets_shading.sets): ``-renderable
    -noSurfaceShader -empty -name blueSG`` makes a shading group (its surface shader comes with ``connectAttr
    mat.outColor blueSG.surfaceShader``), ``sets pCube1.f[0:1] -e -forceElement blueSG`` assigns its material to
    objects / faces."""
    from .cmds_sets_shading import sets as kit_sets
    kw = dict(kwargs)
    renderable = kw.pop("renderable", kw.pop("r", None))
    kw.pop("noSurfaceShader", kw.pop("nss", None))
    fe = kw.get("forceElement", kw.get("fe"))
    if renderable:
        f = _Flags("sets", kw)
        name = f.get("name", "n")
        f.get("empty", "em")
        f.done()
        from .cmds_nodes import unique_node_name
        g = _groups()
        name = unique_node_name(str(name)) if name else unique_node_name("blinn1SG")
        g[name] = ""          # no surface shader yet (-noSurfaceShader or not: renders with the default)
        _store_groups(g)
        return name
    names = [str(n) for n in _flatten(args)]
    faces = any(".f[" in n for n in names)
    if fe is not None and (faces or str(fe) != "initialShadingGroup"):
        # initialShadingGroup on whole objects stays the kit's (the shapes lose their material)
        mat = _material_of_group(str(fe))
        if mat is not None:
            f = _Flags("sets", kw)
            f.get("edit", "e")
            f.get("forceElement", "fe")
            f.done()
            assign_material(mat, names or [o.name for o in _shim._selection()])
            return None
    return kit_sets(*args, **kwargs)


def connect_shading_group(src, dst):
    """``connectAttr blueMat.outColor blueSG.surfaceShader`` for a shading group made by ``sets -renderable``: True
    when handled."""
    node, _dot, attr = str(dst).partition(".")
    g = _groups()
    if node not in g or attr not in ("surfaceShader", "ss"):
        return False
    mname = str(src).partition(".")[0]
    mat = bpy.data.materials.get(mname)
    if mat is None:
        raise RuntimeError(f"connectAttr: {mname} is not a material")
    g[node] = mat.name
    _store_groups(g)
    return True


def connectAttr(*args, **kwargs):
    """``connectAttr``: a material's outColor into a shading group made by ``sets -renderable`` (its
    surfaceShader) here, everything else as before (cmds_rig.connectAttr)."""
    from . import cmds_rig
    flat = list(_flatten(args))
    if len(flat) == 2 and str(flat[0]).endswith((".outColor", ".oc")) and connect_shading_group(*flat):
        return None
    return cmds_rig.connectAttr(*args, **kwargs)


def hyperShade(*args, **kwargs):
    """``hyperShade -assign blueMat`` = Hypershade's Assign Material To Selection (objects or faces selected);
    ``-objects blueMat`` selects what uses the material."""
    f = _Flags("hyperShade", kwargs)
    assign = f.get("assign", "a")
    objects = f.get("objects", "o")
    f.done()
    if assign is not None:
        mat = bpy.data.materials.get(str(assign)) or _material_of_group(str(assign))
        if mat is None:
            raise RuntimeError(f"hyperShade: No material matches name: {assign}")
        context = bpy.context
        names = []
        for ob in _shim._selection():
            if ob.mode == 'EDIT' and ob.type == 'MESH' and context.tool_settings.mesh_select_mode[2]:
                ob.update_from_editmode()
                ids = [p.index for p in ob.data.polygons if p.select]
                names += [f"{ob.name}.f[{i}]" for i in ids] or [ob.name]
            else:
                names.append(ob.name)
        if not names:
            raise RuntimeError("hyperShade: nothing selected to assign to")
        done = assign_material(mat, names)
        _shim._select_only(done)
        return None
    if objects is not None:
        mat = bpy.data.materials.get(str(objects)) or _material_of_group(str(objects))
        users = [o for o in bpy.data.objects if o.type == 'MESH' and any(s.material == mat for s in o.material_slots)]
        _shim._select_only(users)
        from . import cmds_select_ops
        cmds_select_ops._remember(users, shape_only=users)      # Maya selects the shapes (box0Shape)
        return None
    raise RuntimeError("hyperShade: give -assign or -objects")


__all__ = ["polyMoveUV", "polyMapCut", "polyMapSewMove", "polyCylindricalProjection", "polySphericalProjection",
           "polyNormalizeUV", "polyLayoutUV", "u3dLayout", "u3dUnfold", "u3dOptimize", "polyOptUvs", "polyEditUV",
           "polyEvaluate", "polyFlipUV", "polyStraightenUVBorder", "polyPinUV", "unfold",
           "sets", "connectAttr", "hyperShade"]
