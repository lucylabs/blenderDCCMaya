# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: component editing commands (Edit Mesh / Mesh / Mesh Display / Mesh Tools menu items) run
through the kit's menu operators, so a script gives what the menu item gives: polyExtrudeEdge, polyExtrudeVertex,
polyBridgeEdge, polyMergeVertex, polyDelEdge, polyDelVertex, polySubdivideFacet, polyConnectComponents,
polySplitRing, polyCollapseEdge, polyCollapseFacet, polyPoke, polyCircularize, polyFlipEdge, polyQuad,
polyCloseBorder, polySeparate, polySoftEdge, polyNormal, polyCrease, polyWedgeFace, polyAppend, polySplit,
polyChipOff, polyMirrorFace (Mesh > Mirror).

Components are named like Maya (``pCube1.e[1]``, ``pCube1.vtx[2:5]``, ``pCube1.f[*]``); a bare mesh name means all of
its components of the command's kind; no names = the selection. Each command returns Maya's history node names (one
per mesh): the node the kit's operator made, else one noted with Maya's type name (Channel Box INPUTS /
``listHistory``, ``prim_history.note_node``). ``-ch 0`` runs with Construction History off (no node). Flags the kit
has no setting for are accepted at Maya's defaults and refused otherwise. Numbers are in Maya axes and units."""

import math
import re
from contextlib import contextmanager

import bmesh
import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from .cmds_poly_ops import _activate, _history, _ignored, _object_mode

_COMP = re.compile(r"^(.+)\.(f|vtx|e|map)\[(\*|\d+)(?::(\d+))?\]$")
_MODE = {"vtx": (True, False, False), "e": (False, True, False), "f": (False, False, True)}
_WORD = {"vtx": "a vertex", "e": "an edge", "f": "a face", "map": "a UV"}
_CACHE = (("caching", "cch", None), ("nodeState", "nds", None))


def _seq(bm, kind):
    return bm.verts if kind == "vtx" else bm.edges if kind == "e" else bm.faces


def _count(ob, kind):
    me = ob.data
    return len(me.vertices if kind == "vtx" else me.edges if kind == "e" else me.polygons)


def targets(cmd, args, kind, others=()):
    """{object: [ids] or None (= every one)} of ``kind`` components named in ``args`` (a bare mesh = all), in order;
    no names = the selection (edit-mode components of ``kind``, or whole selected meshes). ``others``: further kinds
    accepted and converted to ``kind`` (Maya's polyMergeVertex on edges / faces)."""
    names = list(_flatten(args))
    out = {}
    if not names:
        for ob in _shim._selection():
            if ob.type != 'MESH':
                continue
            if ob.mode == 'EDIT':
                ob.update_from_editmode()
                seq = (ob.data.vertices if kind == "vtx" else ob.data.edges if kind == "e"
                       else ob.data.polygons)
                ids = [el.index for el in seq if el.select]
                if ids:
                    out[ob] = ids
            else:
                out[ob] = None
        return out
    for n in names:
        m = _COMP.match(str(n))
        if m is None:
            ob = _shim._object(n)
            if ob.type != 'MESH':
                raise RuntimeError(f"{cmd}: {ob.name} is not a polygon mesh")
            out[ob] = None
            continue
        ob = _shim._object(m.group(1))
        if ob.type != 'MESH':
            raise RuntimeError(f"{cmd}: {ob.name} is not a polygon mesh")
        k = m.group(2)
        if k != kind and k not in others:
            raise RuntimeError(f"{cmd}: {n} is not {_WORD[kind]}")
        n_el = _count(ob, k)
        ids = range(n_el) if m.group(3) == "*" else range(
            int(m.group(3)), (int(m.group(4)) if m.group(4) is not None else int(m.group(3))) + 1)
        for i in ids:
            if not 0 <= i < n_el:
                raise RuntimeError(f"{cmd}: {m.group(1)}.{k}[{i}] does not exist")
        if k != kind:
            ids = _convert(ob, k, kind, ids)
        if ob in out and out[ob] is None:
            continue
        out.setdefault(ob, []).extend(ids)
    return out


def _convert(ob, src, dst, ids):
    me = ob.data
    if dst == "vtx":
        if src == "e":
            return sorted({v for i in ids for v in me.edges[i].vertices})
        return sorted({v for i in ids for v in me.polygons[i].vertices})
    raise RuntimeError(f"can't convert {src} to {dst}")


def all_of(ob, kind, ids):
    return ids is None or sorted(set(ids)) == list(range(_count(ob, kind)))


@contextmanager
def edit(context, ob, kind, ids, active=None, extra=None):
    """Edit mode on ``ob`` alone with exactly these ``kind`` components selected (``ids`` None = all, [] = none);
    ``active``: (kind, id) put last in the selection history; ``extra``: {kind: ids} also selected. Object mode
    after."""
    _activate(context, [ob])
    bpy.ops.object.mode_set(mode='EDIT')
    context.tool_settings.mesh_select_mode = _MODE[kind]
    try:
        bm = bmesh.from_edit_mesh(ob.data)
        for el in (*bm.verts, *bm.edges, *bm.faces):
            el.select = False
        bm.select_history.clear()
        picks = {kind: ids}
        picks.update(extra or {})
        for k, sel in picks.items():
            seq = _seq(bm, k)
            seq.ensure_lookup_table()
            for i in (range(len(seq)) if sel is None else sorted(set(sel))):
                if not 0 <= i < len(seq):
                    raise RuntimeError(f"{ob.name}.{k}[{i}] does not exist")
                seq[i].select = True
        bm.select_flush_mode()
        if active is not None:
            seq = _seq(bm, active[0])
            seq.ensure_lookup_table()
            el = seq[active[1]]
            el.select = True
            bm.select_history.add(el)
        bmesh.update_edit_mesh(ob.data)
        yield
    finally:
        _object_mode(context)


def inputs(ob):
    """Names of ``ob``'s history nodes (Channel Box INPUTS), newest first."""
    from ..marking import rmb_nodes
    return [n[0] for n in rmb_nodes.input_nodes(ob)]


def finish(context, ob, before, node_type, ch=True):
    """The history node of the command just run on ``ob``: the one its operator made (not in ``before``), else a
    ``node_type`` node noted now (``prim_history.note_node``). None with Construction History off."""
    from ..operators import prim_history
    if not ch or not prim_history.history_on(context):
        return None
    made = [n for n in inputs(ob) if n not in before]
    if made:
        return made[0]
    name = prim_history.next_node_name(node_type)
    prim_history.note_node(ob, name, node_type)
    return name


def call(opid, label, /, **props):
    """Run operator ``opid`` with ``props``; an error names the Maya command ``label``."""
    mod, name = opid.split(".")
    try:
        r = getattr(getattr(bpy.ops, mod), name)('EXEC_DEFAULT', **props)
    except RuntimeError as err:
        raise RuntimeError(f"{label}: {str(err).splitlines()[0].replace('Error: ', '')}") from None
    if 'FINISHED' not in r:
        raise RuntimeError(f"{label}: the kit's operator did not run ({', '.join(sorted(r))})")
    return r


def components(cmd, args, kind, run, node_type, ch, others=(), whole=None, none_ok=False):
    """Run ``run(ob, ids)`` per mesh in edit mode with the components selected (``whole``: a callable run in object
    mode instead when every component is meant), note / find the node; returns [node per mesh]."""
    context = bpy.context
    found = targets(cmd, args, kind, others)
    if not found:
        if none_ok:
            return []
        raise RuntimeError(f"{cmd}: no {_WORD[kind].split()[1]}s given or selected")
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            if whole is not None and all_of(ob, kind, ids):
                _activate(context, [ob])
                whole(ob)
            else:
                with edit(context, ob, kind, ids):
                    run(ob, ids)
            node = finish(context, ob, before, node_type, ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


def _bool(v):
    return bool(int(v)) if isinstance(v, (int, float, bool)) else bool(v)


def _world_move(f):
    """Maya -translate / -tx -ty -tz (world, Maya axes): the Blender local offset for ``ob``'s vertices."""
    move = [0.0, 0.0, 0.0]
    t = f.get("translate", "t")
    if t is not None:
        move = [float(x) for x in t]
    for i, flags in enumerate((("translateX", "tx"), ("translateY", "ty"), ("translateZ", "tz"))):
        v = f.get(*flags)
        if v is not None:
            move[i] = float(v)
    return move


def _move_selected(ob, move):
    if not any(move):
        return
    off = ob.matrix_world.to_3x3().inverted_safe() @ _shim.from_maya([_shim._to_bu(x) for x in move])
    bm = bmesh.from_edit_mesh(ob.data)
    for v in bm.verts:
        if v.select:
            v.co += off
    bmesh.update_edit_mesh(ob.data)


# --- extrude edge / vertex, bridge ----------------------------------------------------------------------------

_EXTRUDE = (("localTranslateZ", "ltz", "local_translate_z", float),
            ("localTranslateX", "ltx", "local_translate_x", float),
            ("localTranslateY", "lty", "local_translate_y", float), ("offset", "off", "offset", float),
            ("divisions", "d", "divisions", int), ("keepFacesTogether", "kft", "keep_faces_together", _bool),
            ("thickness", "tk", "thickness", float), ("taper", "tp", "taper", float), ("twist", "twt", "twist", float),
            ("length", "l", "length", float), ("width", "w", "width", float))
_EXTRUDE_IGNORED = (("smoothingAngle", "sma", None), ("worldSpace", "ws", None), ("createCurve", "cc", None),
                    ("pivot", "pvt", None), ("pivotX", "pvx", None), ("pivotY", "pvy", None), ("pivotZ", "pvz", None),
                    ("inputCurve", "inc", None), ("rotate", "ro", None), ("rotateX", "rx", None),
                    ("rotateY", "ry", None), ("rotateZ", "rz", None), ("scale", "s", None), ("scaleX", "sx", None),
                    ("scaleY", "sy", None), ("scaleZ", "sz", None), ("random", "ran", None),
                    ("gain", "ga", None), ("reverseAllFaces", "raf", None), ("attraction", "att", None),
                    ("gravity", "g", None), ("gravityX", "gx", None), ("gravityY", "gy", None),
                    ("gravityZ", "gz", None), ("magnet", "m", None), ("magnX", "mx", None), ("magnY", "my", None),
                    ("magnZ", "mz", None), ("weight", "w8", None), ("localCenter", "lc", None),
                    ("localDirection", "ld", None), ("localDirectionX", "ldx", None), ("localDirectionY", "ldy", None),
                    ("localDirectionZ", "ldz", None), ("localRotate", "lr", None), ("localRotateX", "lrx", None),
                    ("localRotateY", "lry", None), ("localRotateZ", "lrz", None), ("localScale", "ls", None),
                    ("localScaleX", "lsx", None), ("localScaleY", "lsy", None), ("localScaleZ", "lsz", None),
                    ("localTranslate", "lt", None), *_CACHE)


def _extrude(cmd, args, kwargs, kind, node_type, names):
    f = _Flags(cmd, kwargs)
    props = {}
    for long, short, prop, conv in _EXTRUDE:
        if prop not in names:
            continue
        v = f.get(long, short)
        if v is not None:
            props[prop] = conv(v)
    ch = f.get("constructionHistory", "ch", True)
    move = _world_move(f)
    _ignored(f, cmd, _EXTRUDE_IGNORED)
    f.done()

    def run(ob, ids):
        call("allset.extrude", cmd, **props)
        _move_selected(ob, move)
    return components(cmd, args, kind, run, node_type, ch)


def polyExtrudeEdge(*args, **kwargs):
    """``polyExtrudeEdge pPlane1.e[0] -ty 1`` = Edit Mesh > Extrude on edges; returns [polyExtrudeEdgeN]."""
    return _extrude("polyExtrudeEdge", args, kwargs, "e", "polyExtrudeEdge",
                    {"local_translate_z", "local_translate_x", "local_translate_y", "offset", "divisions",
                     "keep_faces_together", "thickness", "taper", "twist"})


def polyExtrudeVertex(*args, **kwargs):
    """``polyExtrudeVertex pCube1.vtx[3] -l 1 -w 0.5`` = Edit Mesh > Extrude on vertices; returns
    [polyExtrudeVertexN]."""
    return _extrude("polyExtrudeVertex", args, kwargs, "vtx", "polyExtrudeVertex",
                    {"length", "width", "divisions"})


def polyBridgeEdge(*args, **kwargs):
    """``polyBridgeEdge polySurface1.e[3] polySurface1.e[4] -dv 3`` = Edit Mesh > Bridge; returns
    [polyBridgeEdgeN]."""
    f = _Flags("polyBridgeEdge", kwargs)
    props = {}
    for long, short, prop, conv in (("divisions", "dv", "divisions", int), ("taper", "tp", "taper", float),
                                    ("curveType", "ctp", "curve_type", int),
                                    ("smoothingAngle", "sma", "smoothing_angle", float),
                                    ("direction", "d", "direction", int),
                                    ("sourceDirection", "sd", "source_direction", int),
                                    ("targetDirection", "td", "target_direction", int),
                                    ("twist", "twt", "twist_angle", float),
                                    ("bridgeOffset", "bo", "bridge_offset", int)):
        v = f.get(long, short)
        if v is not None:
            props[prop] = conv(v)
    # the command's own default is 1 division (Maya 2027.3, mayapy); the menu's plain click is 0 (the option
    # window's default, allset.bridge)
    props.setdefault("divisions", 1)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyBridgeEdge", (("worldSpace", "ws", None), ("inputCurve", "inc", None),
                                   ("reverse", "rev", None), ("startVert1", "sv1", None),
                                   ("startVert2", "sv2", None), *_CACHE))
    f.done()
    return components("polyBridgeEdge", args, "e", lambda ob, ids: call("allset.bridge", "polyBridgeEdge", **props),
                      "polyBridgeEdge", ch)


# --- merge / delete / collapse / poke / flip ----------------------------------------------------------------------

def polyMergeVertex(*args, **kwargs):
    """``polyMergeVertex pCube1.vtx[2:5] -d 1000`` = Edit Mesh > Merge (vertices closer than -distance go to their
    centre; -am: two vertices always merge); returns [polyMergeVertN]."""
    f = _Flags("polyMergeVertex", kwargs)
    d = float(f.get("distance", "d", 0.0))
    am = _bool(f.get("alwaysMergeTwoVertices", "am", False))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMergeVertex", (("texture", "tx", None), ("mergeToComponents", "mtc", None),
                                    ("worldSpace", "ws", None), *_CACHE))
    f.done()
    return components("polyMergeVertex", args, "vtx",
                      lambda ob, ids: call("allset.merge", "polyMergeVertex", threshold=d, always_two=am),
                      "polyMergeVert", ch, others=("e", "f"))


def polyDelEdge(*args, **kwargs):
    """``polyDelEdge pPlane1.e[3] -cv 1`` = Edit Mesh > Delete Edge/Vertex on edges (-cleanVertices: the vertices
    left with two edges go too); returns [polyDelEdgeN]."""
    f = _Flags("polyDelEdge", kwargs)
    cv = _bool(f.get("cleanVertices", "cv", False))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyDelEdge", _CACHE)
    f.done()
    return components("polyDelEdge", args, "e",
                      lambda ob, ids: call("allset.delete_edge_vertex", "polyDelEdge", use_verts=cv),
                      "polyDelEdge", ch)


def polyDelVertex(*args, **kwargs):
    """``polyDelVertex pPlane1.vtx[1]`` = Edit Mesh > Delete Edge/Vertex on vertices; returns [polyDelVertexN]."""
    f = _Flags("polyDelVertex", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyDelVertex", _CACHE)
    f.done()
    return components("polyDelVertex", args, "vtx",
                      lambda ob, ids: call("allset.delete_edge_vertex", "polyDelVertex"), "polyDelVertex", ch)


def _noted(cmd, args, kwargs, kind, op, node_type, ignored=(), props=None, ret=True):
    import json
    f = _Flags(cmd, kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, cmd, (*ignored, *_CACHE))
    f.done()
    out = components(cmd, args, kind, lambda ob, ids: call("allset.noted", cmd, op=op, node=node_type,
                                                           props=json.dumps(props or {})), node_type, ch)
    return out if ret else None


def polyCollapseEdge(*args, **kwargs):
    """``polyCollapseEdge pCube1.e[1]`` = Edit Mesh > Collapse on edges; returns [polyCollapseEdgeN]."""
    return _noted("polyCollapseEdge", args, kwargs, "e", "mesh.edge_collapse", "polyCollapseEdge")


def polyCollapseFacet(*args, **kwargs):
    """``polyCollapseFacet pCube1.f[1]`` = Edit Mesh > Collapse on faces (each face becomes one vertex); returns
    [polyCollapseFN]."""
    return _noted("polyCollapseFacet", args, kwargs, "f", "mesh.edge_collapse", "polyCollapseF",
                  (("areaThreshold", "at", None), ("useAreaThreshold", "uat", None)))


def polyPoke(*args, **kwargs):
    """``polyPoke pCube1.f[1]`` = Edit Mesh > Poke Face (a vertex in each face's centre); returns [polyPokeN]."""
    return _noted("polyPoke", args, kwargs, "f", "mesh.poke", "polyPoke",
                  (("translate", "t", (0, 0, 0)), ("localTranslate", "lt", (0, 0, 0)),
                   ("translateX", "tx", 0.0), ("translateY", "ty", 0.0), ("translateZ", "tz", 0.0),
                   ("localTranslateX", "ltx", 0.0), ("localTranslateY", "lty", 0.0),
                   ("localTranslateZ", "ltz", 0.0), ("worldSpace", "ws", None)))


def polyFlipEdge(*args, **kwargs):
    """``polyFlipEdge pPlane1.e[4]`` = Edit Mesh > Flip Triangle Edge (the edge between two triangles turns);
    returns nothing like Maya (the node is polyFlipEdgeN)."""
    return _noted("polyFlipEdge", args, kwargs, "e", "mesh.edge_rotate", "polyFlipEdge", ret=False)


def polyQuad(*args, **kwargs):
    """``polyQuad pPlane1 -a 30`` = Mesh > Quadrangulate (triangle pairs meeting under -angle become quads);
    returns [polyQuadN]."""
    f = _Flags("polyQuad", kwargs)
    angle = math.radians(float(f.get("angle", "a", 30.0)))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyQuad", (("keepGroupBorder", "kgb", None), ("keepTextureBorders", "ktb", None),
                             ("keepHardEdges", "khe", None), ("worldSpace", "ws", None), *_CACHE))
    f.done()
    import json
    props = json.dumps({"face_threshold": angle, "shape_threshold": angle})
    return components("polyQuad", args, "f", lambda ob, ids: call(
        "allset.noted", "polyQuad", op="mesh.tris_convert_to_quads", node="polyQuad", props=props), "polyQuad", ch)


# --- divisions, connect, edge loops, circularize ---------------------------------------------------------------

def _linear_divide(bm, faces, du, dv):
    """Maya Add Divisions, linear: each quad into a ``du`` x ``dv`` grid (its edges split, the neighbours' too);
    other faces: each edge into ``du``. Maya's ids: operators/subdivide_linear."""
    from ..operators.subdivide_linear import linear_divide
    linear_divide(bm, faces, du, dv)


def polySubdivideFacet(*args, **kwargs):
    """``polySubdivideFacet pCube1.f[1] -dv 1`` = Edit Mesh > Add Divisions (exponential, quads); ``-sbm 1 -duv 2
    -dvv 3``: linear, each quad into a 2 x 3 grid. Returns [polySubdFaceN]."""
    f = _Flags("polySubdivideFacet", kwargs)
    dv = int(f.get("divisions", "dv", 1))
    sbm = int(f.get("subdMethod", "sbm", 0))
    duv = int(f.get("divisionsU", "duv", 1))
    dvv = int(f.get("divisionsV", "dvv", 1))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polySubdivideFacet", (("mode", "m", 0), *_CACHE))
    f.done()
    if sbm == 1:
        def run(ob, ids):
            bm = bmesh.from_edit_mesh(ob.data)
            _linear_divide(bm, [fa for fa in bm.faces if fa.select], max(duv, 1), max(dvv, 1))
            bmesh.update_edit_mesh(ob.data)
    else:
        def run(ob, ids):
            call("allset.subdivide", "polySubdivideFacet", divisions=dv)
    return components("polySubdivideFacet", args, "f", run, "polySubdFace", ch)


def polyConnectComponents(*args, **kwargs):
    """``polyConnectComponents pCube1.e[0] pCube1.e[1]`` = Edit Mesh > Connect; returns [polyConnectComponentsN]."""
    f = _Flags("polyConnectComponents", kwargs)
    ief = _bool(f.get("insertWithEdgeFlow", "ief", False))
    aef = float(f.get("adjustEdgeFlow", "aef", 1.0))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyConnectComponents", _CACHE)
    f.done()
    return components("polyConnectComponents", args, "e", lambda ob, ids: call(
        "allset.connect", "polyConnectComponents", insert_with_edge_flow=ief, adjust_edge_flow=aef),
        "polyConnectComponents", ch, others=())


def polySplitRing(*args, **kwargs):
    """``polySplitRing pCube1.e[0:3] -wt 0.5`` = Mesh Tools > Insert Edge Loop through the first edge's ring, -weight
    along it; returns [polySplitRingN]."""
    f = _Flags("polySplitRing", kwargs)
    wt = float(f.get("weight", "wt", 0.5))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polySplitRing", (("splitType", "stp", 1), ("smoothingAngle", "sma", None), ("fixQuads", "fq", None),
                                  ("insertWithEdgeFlow", "ief", False), ("adjustEdgeFlow", "aef", None),
                                  ("direction", "dir", None), ("rootEdge", "re", None),
                                  ("divisions", "div", 2), ("useEqualMultiplier", "uem", None),
                                  ("profileCurveInputOffset", "pio", None), ("profileCurveInputScale", "pis", None),
                                  ("useFaceNormalsAtEnds", "uf", None), *_CACHE))
    f.done()

    def run(ob, ids):
        first = ids[0] if ids else 0
        call("allset.insert_edge_loop", "polySplitRing", object=ob.name, edge=int(first), weight=wt)
    return components("polySplitRing", args, "e", run, "polySplitRing", ch)


def polyCircularize(*args, **kwargs):
    """``polyCircularize pPlane1.f[5:6]`` = Mesh Tools > Circularize; returns [polyCircularizeN]."""
    f = _Flags("polyCircularize", kwargs)
    props = {}
    for long, short, prop, conv in (("normalOffset", "nof", "normal_offset", float),
                                    ("radialOffset", "ro", "radial_offset", float), ("twist", "tw", "twist", float),
                                    ("evenlyDistribute", "ed", "evenly_distribute", _bool),
                                    ("divisions", "d", "divisions", int)):
        v = f.get(long, short)
        if v is not None:
            props[prop] = conv(v)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyCircularize", (("alignment", "al", None), ("normalOrientation", "no", None),
                                    ("relaxInterior", "ri", None), ("smoothingAngle", "sa", None),
                                    ("supportingEdges", "se", None), ("worldSpace", "ws", None), *_CACHE))
    f.done()
    return components("polyCircularize", args, "f", lambda ob, ids: call(
        "allset.circularize", "polyCircularize", **props), "polyCircularize", ch)


# --- whole-mesh commands --------------------------------------------------------------------------------------------

def polyCloseBorder(*args, **kwargs):
    """``polyCloseBorder pCube1`` = Mesh > Fill Hole (every border loop of the mesh, or of the given edges); returns
    [polyCloseBorderN]."""
    f = _Flags("polyCloseBorder", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyCloseBorder", _CACHE)
    f.done()
    context = bpy.context
    found = targets("polyCloseBorder", args, "e")
    if not found:
        raise RuntimeError("polyCloseBorder: no mesh or border edges given or selected")
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            with edit(context, ob, "e", [] if ids is None else ids):
                call("allset.fill_hole", "polyCloseBorder")
            node = finish(context, ob, before, "polyCloseBorder", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


def polySoftEdge(*args, **kwargs):
    """``polySoftEdge pCube1 -a 180`` = Mesh Display > Soften/Harden Edges (edges whose faces meet under -angle are
    soft): every edge of a mesh, or the named edges; returns [polySoftEdgeN]."""
    f = _Flags("polySoftEdge", kwargs)
    angle = float(f.get("angle", "a", 30.0))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polySoftEdge", (("worldSpace", "ws", None), *_CACHE))
    f.done()

    def run(ob, ids):
        call("allset.soften_harden", "polySoftEdge", angle=angle)
    return components("polySoftEdge", args, "e", run, "polySoftEdge", ch, whole=lambda ob: run(ob, None))


def polyNormal(*args, **kwargs):
    """``polyNormal pCube1.f[1] -nm 0`` = Mesh Display > Reverse (-nm 0 / 3), Conform (-nm 2); returns
    [polyNormalN]."""
    f = _Flags("polyNormal", kwargs)
    nm = int(f.get("normalMode", "nm", 0))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyNormal", (("userNormalMode", "unm", None), *_CACHE))
    f.done()
    if nm in (0, 3):
        def run(ob, ids):
            call("mesh.flip_normals", "polyNormal")
    elif nm == 2:
        def run(ob, ids):
            call("mesh.normals_make_consistent", "polyNormal", inside=False)
    else:
        raise RuntimeError(f"polyNormal: -normalMode {nm} is not supported (0, 2, 3)")
    return components("polyNormal", args, "f", run, "polyNormal", ch)


def polySeparate(*args, **kwargs):
    """``polySeparate polySurface1`` = Mesh > Separate: each shell becomes ``polySurfaceN`` under a group with the
    mesh's name; returns the parts and the polySeparateN node; the parts are selected."""
    from ..operators import mesh_maya, prim_history
    f = _Flags("polySeparate", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polySeparate", (("removeShells", "rs", None), ("separateSpecificShell", "sss", None),
                                 ("inPlace", "inp", None), ("userSpecifiedShells", "uss", None), *_CACHE))
    f.done()
    obs = [_shim._object(n) for n in _flatten(args)] or [o for o in _shim._selection() if o.type == 'MESH']
    if not obs:
        raise RuntimeError("polySeparate: no mesh given or selected")
    context = bpy.context
    out, parts = [], []
    with _history(context, ch):
        node = None
        if ch and prim_history.history_on(context):
            node = prim_history.next_node_name("polySeparate")
        for ob in obs:
            if ob.type != 'MESH':
                raise RuntimeError(f"polySeparate: {ob.name} is not a polygon mesh")
            _activate(context, [ob])
            grp, pieces = mesh_maya.separate(context, ob, node)
            if grp is None:
                raise RuntimeError(f"polySeparate: {ob.name} has only one piece. Ignored.")
            for p in pieces:
                out.append(p.name)
                parts.append(p)
        if node is not None:
            out.append(node)
    _shim._select_only(parts)
    return out


# --- crease ---------------------------------------------------------------------------------------------------------

def polyCrease(*args, **kwargs):
    """``polyCrease pCube1.e[1] -v 2`` = Edit Mesh > Crease (Maya's crease values: sharp for that many smooth levels,
    Blender crease 0-1 = sqrt(value / 10)); ``-vertexValue`` on vertices; ``-q -v`` the values. Returns nothing like
    Maya (the node is polyCreaseN)."""
    from ..operators import mesh_tools
    f = _Flags("polyCrease", kwargs)
    query = f.get("query", "q", False)
    value = f.get("value", "v")
    vvalue = f.get("vertexValue", "vv")
    relative = f.get("relativeValue", "rv")
    ch = f.get("constructionHistory", "ch", True)
    f.get("edit", "e")
    _ignored(f, "polyCrease", (("createHistory", "ch", None), ("operation", "op", 0), *_CACHE))
    f.done()
    context = bpy.context
    names = list(_flatten(args))
    kind = "vtx" if (vvalue is not None and value is None) or (
        names and all(".vtx[" in str(n) for n in names)) else "e"
    found = targets("polyCrease", args, kind)
    if not found:
        raise RuntimeError("polyCrease: no edges or vertices given or selected")
    bkind = 'VERT' if kind == "vtx" else 'EDGE'
    if query:
        out = []
        for ob, ids in found.items():
            bm = bmesh.new()
            bm.from_mesh(ob.data)
            seq = _seq(bm, kind)
            seq.ensure_lookup_table()
            elems = list(seq) if ids is None else [seq[i] for i in ids]
            out += mesh_tools.crease_values(bm, bkind, elems)
            bm.free()
        return out
    v = vvalue if kind == "vtx" and vvalue is not None else value
    mode = 'ABSOLUTE'
    if v is None and relative is not None:
        v, mode = relative, 'RELATIVE'
    if v is None:
        raise RuntimeError("polyCrease: give -value (or -vertexValue / -relativeValue)")

    def run(ob, ids):
        bm = bmesh.from_edit_mesh(ob.data)
        mesh_tools.crease_layer(bm, bkind)
        seq = _seq(bm, kind)
        seq.ensure_lookup_table()
        elems = list(seq) if ids is None else [seq[i] for i in sorted(set(ids))]
        mesh_tools.set_crease(bm, bkind, elems, mesh_tools.crease_values(bm, bkind, elems), float(v), mode)
        bmesh.update_edit_mesh(ob.data)
    components("polyCrease", args, kind, run, "polyCrease", ch)
    return None


# --- wedge, append, split, chip off ----------------------------------------------------------------------------

def polyWedgeFace(*args, **kwargs):
    """``polyWedgeFace pCube1.f[1] -edge 2 -wa 90 -d 4`` = Edit Mesh > Wedge: the faces swept around the edge;
    returns [polyWedgeFaceN]."""
    f = _Flags("polyWedgeFace", kwargs)
    angle = float(f.get("wedgeAngle", "wa", 90.0))
    div = int(f.get("divisions", "d", 4))
    edge = f.get("edge", "ed")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyWedgeFace", (("axis", "ax", None), ("center", "cen", None), ("worldSpace", "ws", None),
                                  *_CACHE))
    f.done()
    edges = [int(e) for e in _flatten([edge])] if edge is not None else []
    if not edges:
        raise RuntimeError("polyWedgeFace: No faces selected to wedge. Select faces and one or more edges from the "
                           "selected faces to wedge about.")
    context = bpy.context
    found = targets("polyWedgeFace", args, "f")
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            with edit(context, ob, "f", ids, active=("e", edges[0])):
                call("allset.wedge", "polyWedgeFace", angle=angle, divisions=div)
            node = finish(context, ob, before, "polyWedgeFace", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


def polyAppend(*args, **kwargs):
    """``polyAppend polySurface1 -ed 3 -ed 4`` (Python: edge=[3, 4]) = Mesh Tools > Append to Polygon: a face from
    border edges and -point positions (world, Maya axes) in order; returns [polyAppendN]."""
    from ..operators import poly_draw
    f = _Flags("polyAppend", kwargs)
    edges = f.get("edge", "ed")
    points = f.get("point", "p")
    hole = f.get("hole", "hl")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyAppend", (("subdivision", "s", 1), ("texture", "tx", None), *_CACHE))
    f.done()
    if hole:
        raise RuntimeError("polyAppend: -hole is not supported")
    items = []
    if edges is not None:
        items += [('EDGE', int(e)) for e in _flatten([edges])]
    names = list(_flatten(args))
    obs = [_shim._object(n.split(".")[0]) for n in names] or [o for o in _shim._selection() if o.type == 'MESH']
    if not obs:
        raise RuntimeError("polyAppend: no mesh given or selected")
    ob = obs[0]
    if points is not None:
        pts = list(points)
        if pts and not isinstance(pts[0], (list, tuple)):
            pts = [pts[i:i + 3] for i in range(0, len(pts), 3)]
        inv = ob.matrix_world.inverted_safe()
        items += [('POINT', tuple(inv @ _shim.from_maya([_shim._to_bu(float(c)) for c in p]))) for p in pts]
    if len(items) < 2:
        raise RuntimeError("polyAppend: give border edges (-edge) and / or points (-point)")
    context = bpy.context
    with _history(context, ch):
        before = inputs(ob)
        with edit(context, ob, "f", []):
            bm = bmesh.from_edit_mesh(ob.data)
            face = poly_draw.append_face(bm, items)
            if face is None:
                raise RuntimeError("polyAppend: can't make a face from these edges / points")
            bmesh.update_edit_mesh(ob.data)
        node = finish(context, ob, before, "polyAppend", ch)
    _shim._select_only([ob])
    return [node] if node else []


def _start_at(bm, face, vert):
    """``face`` rebuilt with its corners starting at ``vert`` (same UVs, material, shading); returns the new
    face."""
    loops = list(face.loops)
    k = next(i for i, lp in enumerate(loops) if lp.vert is vert)
    loops = loops[k:] + loops[:k]
    verts = [lp.vert for lp in loops]
    layers = list(bm.loops.layers.uv.values())
    uvs = [[lp[layer].uv.copy() for lp in loops] for layer in layers]
    mat, smooth, sel = face.material_index, face.smooth, face.select
    bm.faces.remove(face)
    new = bm.faces.new(verts)
    new.material_index, new.smooth, new.select = mat, smooth, sel
    for layer, values in zip(layers, uvs):
        for lp, uv in zip(new.loops, values):
            lp[layer].uv = uv
    return new


def polySplit(*args, **kwargs):
    """``polySplit pCube1 -ip 0 0.5 -ip 1 0.5`` (Python: insertpoint / edgepoint = [(edge, fraction), ...]) = Mesh
    Tools > Multi-Cut through points on edges (fraction from the edge's first vertex), cut across the faces they
    share; returns [polySplitN]."""
    f = _Flags("polySplit", kwargs)
    pts = f.get("insertpoint", "ip")
    eps = f.get("edgepoint", "ep")
    fps = f.get("facepoint", "fp")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polySplit", (("subdivision", "s", 1), ("smoothingangle", "sma", None),
                              ("projectedCurve", "pc", None), ("detachEdges", "de", None), *_CACHE))
    f.done()
    if fps:
        raise RuntimeError("polySplit: -facepoint is not supported (points on edges only)")
    split = []
    for group in (pts, eps):
        if not group:
            continue
        group = list(group)
        if group and not isinstance(group[0], (list, tuple)):
            group = [group[i:i + 2] for i in range(0, len(group), 2)]
        split += [(int(e), float(t)) for e, t in group]
    if len(split) < 2:
        raise RuntimeError("polySplit: give at least two edge points")
    names = list(_flatten(args))
    obs = [_shim._object(n.split(".")[0]) for n in names] or [o for o in _shim._selection() if o.type == 'MESH']
    if not obs:
        raise RuntimeError("polySplit: no mesh given or selected")
    ob = obs[0]
    context = bpy.context
    with _history(context, ch):
        before = inputs(ob)
        with edit(context, ob, "f", []):
            bm = bmesh.from_edit_mesh(ob.data)
            bm.edges.ensure_lookup_table()
            edges = [bm.edges[e] for e, _t in split]
            n_edges = len(bm.edges)
            edge_key, verts = {}, []
            for k, (edge, (e, t)) in enumerate(zip(edges, split)):
                a, b = edge.verts
                _ne, nv = bmesh.utils.edge_split(edge, a, max(0.0, min(1.0, t)))
                verts.append(nv)
                # Maya: the part from the edge's first vertex keeps its id, the rest comes after the old edges
                edge_key[bm.edges.get((a, nv))] = e
                edge_key[bm.edges.get((nv, b))] = n_edges + k
            bm.faces.index_update()
            orig = {fa: fa.index for fa in bm.faces}
            order = {}
            for a, b in zip(verts, verts[1:]):
                shared = set(a.link_faces) & set(b.link_faces)
                if not shared:
                    raise RuntimeError("polySplit: two edge points in a row must share a face")
                face = next(iter(shared))
                new_face, loop = bmesh.utils.face_split(face, b, a)
                edge_key[loop.edge] = n_edges + len(split) + len(order)
                new_face = _start_at(bm, new_face, b)
                # Maya: the half on the cut's left keeps the face's id, the other half comes last starting at the
                # cut's end point (face_split from the end point gives both)
                order[new_face] = len(orig) + len(order)
            bm.faces.sort(key=lambda fa: order.get(fa, orig.get(fa, len(orig))))
            bm.edges.sort(key=lambda ed: edge_key.get(ed, ed.index))
            bm.verts.index_update()
            bm.edges.index_update()
            bm.faces.index_update()
            bmesh.update_edit_mesh(ob.data)
        node = finish(context, ob, before, "polySplit", ch)
    _shim._select_only([ob])
    return [node] if node else []


def polyChipOff(*args, **kwargs):
    """``polyChipOff pCube1.f[1] -dup 0 -ty 0.5`` = Edit Mesh > Extract (-duplicate 0: the faces come off the mesh)
    or Duplicate (-dup 1: a copy of them), moved by -translate (world, Maya axes); still one mesh (polySeparate
    makes the pieces objects). Returns [polyChipOffN]."""
    f = _Flags("polyChipOff", kwargs)
    dup = _bool(f.get("duplicate", "dup", True))
    kft = _bool(f.get("keepFacesTogether", "kft", True))
    ch = f.get("constructionHistory", "ch", True)
    move = _world_move(f)
    _ignored(f, "polyChipOff", (("localTranslate", "lt", (0, 0, 0)), ("localTranslateX", "ltx", 0.0),
                                ("localTranslateY", "lty", 0.0), ("localTranslateZ", "ltz", 0.0),
                                ("localScale", "ls", (1, 1, 1)), ("scale", "s", (1, 1, 1)),
                                ("rotate", "ro", (0, 0, 0)), ("offset", "off", 0.0), ("pivot", "pvt", None),
                                ("random", "ran", 0.0), ("worldSpace", "ws", None), ("gain", "ga", None),
                                ("weight", "w", None), ("gravity", "g", None), ("attraction", "att", None),
                                ("magnet", "m", None), ("localDirection", "ld", None),
                                ("localCenter", "lc", None), ("localRotate", "lr", None), *_CACHE))
    f.done()

    def run(ob, ids):
        bm = bmesh.from_edit_mesh(ob.data)
        faces = [fa for fa in bm.faces if fa.select]
        groups = [faces] if kft else [[fa] for fa in faces]
        bm.faces.index_update()
        orig = {fa: fa.index for fa in bm.faces}
        bm.edges.index_update()
        old_edge = {e: e.index for e in bm.edges}
        moved, keep, keep_edge = set(), {}, {}
        for group in groups:
            if dup:
                res = bmesh.ops.duplicate(bm, geom=group)
                new_faces = [g for g in res["geom"] if isinstance(g, bmesh.types.BMFace)]
            else:
                # Maya: an extracted face keeps its id (Blender's split adds it at the end)
                old = [(orig[fa], fa.calc_center_median()) for fa in group]   # a split renumbers the rest
                gset = set(group)
                inner = [(old_edge[e], (e.verts[0].co + e.verts[1].co) / 2) for fa in group for e in fa.edges
                         if all(x in gset for x in e.link_faces)]
                res = bmesh.ops.split(bm, geom=group, use_only_faces=True)
                new_faces = [g for g in res["geom"] if isinstance(g, bmesh.types.BMFace)]
                for fa in new_faces:
                    c = fa.calc_center_median()
                    keep[fa] = min(old, key=lambda o: (o[1] - c).length)[0]
                # Maya: an edge inside the extracted piece keeps its id too; only the piece's border edges are new
                for fa in new_faces:
                    for e in fa.edges:
                        if e not in keep_edge:
                            mid = (e.verts[0].co + e.verts[1].co) / 2
                            hit = [i for i, m in inner if (m - mid).length < 1e-6]
                            if hit and all(x in new_faces for x in e.link_faces):
                                keep_edge[e] = hit[0]
            moved |= {v for fa in new_faces for v in fa.verts}
        for el in (*bm.verts, *bm.edges, *bm.faces):
            el.select = False
        for v in moved:
            v.select = True
        bm.select_flush(True)
        if keep:
            bm.faces.sort(key=lambda fa: keep.get(fa, orig.get(fa, len(orig))))
        if keep_edge:
            bm.edges.index_update()
            big = len(old_edge) + len(bm.edges)
            bm.edges.sort(key=lambda e: 2 * keep_edge[e] if e in keep_edge else (
                2 * old_edge[e] + 1 if e in old_edge else 2 * (big + e.index)))
        bm.verts.index_update()
        bm.edges.index_update()
        bm.faces.index_update()
        bmesh.update_edit_mesh(ob.data)
        _move_selected(ob, move)
    return components("polyChipOff", args, "f", run, "polyChipOff", ch)


def polyMirrorFace(*args, **kwargs):
    """``polyMirrorFace pCube1 -ws 1 -cutMesh 1 -axis 0 -axisDirection 1 -mergeMode 1 -mirrorAxis 2`` = Mesh >
    Mirror (``allset.mirror``): -axis 0 / 1 / 2 X / Y / Z, -axisDirection 1 the copy on the - side (0: the + side),
    -mirrorAxis 0 bounding box / 1 object / 2 world, -mirrorPosition the plane's place along the axis, -cutMesh
    (off from cmds, like Maya: the whole mesh is copied; the menu turns it on), -mergeMode 0 no merge / 1 merge the
    border vertices / 2 bridge the border edges, -mergeThresholdType 0 automatic / 1 -mergeThreshold. Returns
    [polyMirrorN]."""
    f = _Flags("polyMirrorFace", kwargs)
    f.get("worldSpace", "ws", True)
    cut = _bool(f.get("cutMesh", "cm", False))
    axis = int(f.get("axis", "a", 0))
    direction = int(f.get("axisDirection", "ad", 1))
    where = int(f.get("mirrorAxis", "ma", 2))
    position = float(f.get("mirrorPosition", "mp", 0.0))
    merge = int(f.get("mergeMode", "mm", 1))
    auto = int(f.get("mergeThresholdType", "mtt", 0)) == 0
    threshold = float(f.get("mergeThreshold", "mt", 0.001))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMirrorFace", (("smoothingAngle", "sa", None), ("flipUVs", "fuv", 0), ("pivot", "p", None),
                                   ("pivotX", "px", None), ("pivotY", "py", None), ("pivotZ", "pz", None),
                                   ("kinFlip", None, None), ("direction", "d", None), *_CACHE))
    f.done()
    if merge not in (0, 1, 2):
        raise RuntimeError(f"polyMirrorFace: -mergeMode {merge} is not supported (0, 1, 2)")
    if axis not in (0, 1, 2) or where not in (0, 1, 2):
        raise RuntimeError("polyMirrorFace: -axis / -mirrorAxis take 0, 1 or 2")
    obs = [_shim._object(str(n).split(".")[0]) for n in _flatten(args)] or [
        o for o in _shim._selection() if o.type == 'MESH']
    if not obs:
        raise RuntimeError("polyMirrorFace: no mesh given or selected")
    context = bpy.context
    out = []
    with _history(context, ch):
        for ob in obs:
            if ob.type != 'MESH':
                raise RuntimeError(f"polyMirrorFace: {ob.name} is not a polygon mesh")
            before = inputs(ob)
            _activate(context, [ob])
            # from cmds Maya's bounding box mode puts the plane at -mirrorPosition (the menu fills it in from the
            # bounding box), i.e. in world space like -mirrorAxis 2
            call("allset.mirror", "polyMirrorFace", cut=cut, axis="XYZ"[axis],
                 position=('WORLD', 'OBJECT', 'WORLD')[where], offset=position,
                 direction='NEGATIVE' if direction else 'POSITIVE', combine=True, merge=merge == 1,
                 bridge=merge == 2, auto_threshold=auto, threshold=threshold)
            node = finish(context, ob, before, "polyMirror", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(obs)
    return out


__all__ = ["polyMirrorFace", "polyExtrudeEdge", "polyExtrudeVertex", "polyBridgeEdge", "polyMergeVertex", "polyDelEdge",
           "polyDelVertex", "polySubdivideFacet", "polyConnectComponents", "polySplitRing", "polyCollapseEdge",
           "polyCollapseFacet", "polyPoke", "polyCircularize", "polyFlipEdge", "polyQuad", "polyCloseBorder",
           "polySoftEdge", "polyNormal", "polySeparate", "polyCrease", "polyWedgeFace", "polyAppend", "polySplit",
           "polyChipOff"]
