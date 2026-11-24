# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: more modeling commands (Edit Mesh / Mesh Tools / Mesh Display / Select / UV menus):
``polySpinEdge``, ``polyMoveVertex`` / ``polyMoveEdge`` / ``polyMoveFacet`` (Transform Component),
``polySlideEdge``, ``polyDuplicateEdge`` (Offset Edge Loop), ``polyMergeEdge``, ``polyCut``, ``polyProjectCurve``,
``polyTransfer``, ``transferAttributes``, ``polyNormalPerVertex`` (Lock / Unlock / Set Vertex Normal),
``polyUVSet``, ``polySelectConstraint`` and ``polyInfo``.

Components are named like Maya; numbers are in Maya axes and units. Each command returns Maya's history node names
like the others in cmds_poly_ops2.py (a node the kit's operator made, else one noted with Maya's type name)."""

import math
import re

import bmesh
import bpy
from mathutils import Matrix, Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from .cmds_poly_ops import _activate, _history, _ignored, _object_mode
from . import cmds_poly_ops2 as _ops2

_CACHE = (("caching", "cch", None), ("nodeState", "nds", None))
_NAME = re.compile(r"^([^.\[]+)")


def _bool(v):
    return bool(int(v)) if isinstance(v, (int, float, bool)) else bool(v)


def _names(args):
    return [str(n) for n in _flatten(args)]


def _mesh_objects(cmd, args):
    """The meshes named (or owning the named components) in ``args``, in order; none named = the selection."""
    names = _names(args)
    out = []
    if not names:
        out = [o for o in _shim._selection() if o.type == 'MESH']
    for n in names:
        ob = _shim._object(_NAME.match(n).group(1))
        if ob.type != 'MESH':
            raise RuntimeError(f"{cmd}: {ob.name} is not a polygon mesh")
        if ob not in out:
            out.append(ob)
    if not out:
        raise RuntimeError(f"{cmd}: no polygon mesh given or selected")
    return out


def _reapply_normals(args):
    """Locked normals back after vertices moved (operators/normals_maya.py)."""
    from ..operators import normals_maya
    for ob in _mesh_objects("", args):
        normals_maya.reapply_object(ob)


# --- Spin Edge ---------------------------------------------------------------------------------------------------

def polySpinEdge(*args, **kwargs):
    """``polySpinEdge pPlane1.e[3] -off 1`` = Edit Mesh > Spin Edge Forward (``-rev 1``: Backward), Maya's numbering
    (operators/poly_edit4.py); ``-offset n`` spins n steps. Returns [polySpinEdgeN]."""
    f = _Flags("polySpinEdge", kwargs)
    off = int(f.get("offset", "off", 1))
    rev = _bool(f.get("reverse", "rev", False))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polySpinEdge", _CACHE)
    f.done()
    return _ops2.components("polySpinEdge", args, "e", lambda ob, ids: _ops2.call(
        "allset.spin_edge", "polySpinEdge", reverse=rev, offset=off), "polySpinEdge", ch)


# --- Transform Component -----------------------------------------------------------------------------------------

_MOVE = ((("translate", "t"), "translate_"), (("rotate", "ro"), "rotate_"), (("scale", "s"), "scale_"),
         (("localTranslate", "lt"), "local_translate_"), (("localRotate", "lr"), "local_rotate_"),
         (("localScale", "ls"), "local_scale_"))
_MOVE_IGNORED = (("worldSpace", "ws", None), ("gain", "ga", None), ("localCenter", "lc", None),
                 ("localDirection", "ld", None), ("localDirectionX", "ldx", None), ("localDirectionY", "ldy", None),
                 ("localDirectionZ", "ldz", None), *_CACHE)


def _move_values(f, vertex):
    vals = {}
    for (long, short), prefix in _MOVE:
        if vertex and prefix.startswith("local_") and prefix != "local_translate_":
            continue                    # Maya's polyMoveVertex has no Local Rotate / Local Scale
        v = f.get(long, short)
        if v is not None:
            for a, x in zip("xyz", v):
                vals[prefix + a] = float(x)
        for a in "xyz":
            one = f.get(long + a.upper(), short + a)
            if one is not None:
                vals[prefix + a] = float(one)
    rnd = f.get("random", "ran")
    if rnd is not None:
        vals["random"] = float(rnd)
    return vals


def _pivot_shift(ob, kind, ids, pvt, vals):
    """Maya scales and rotates about ``-pivot`` (default the origin), the kit's node about the selection's
    bounding-box centre: put the difference into the node's world translate (Maya units, Maya axes)."""
    from mathutils import Euler
    m = Euler([math.radians(vals.get(f"rotate_{a}", 0.0)) for a in "xyz"], 'XYZ').to_matrix() @ Matrix.Diagonal(
        [vals.get(f"scale_{a}", 1.0) for a in "xyz"])
    if all(abs(x) < 1e-12 for row in (m - Matrix.Identity(3)) for x in row):
        return
    me = ob.data
    vids = ids if kind == "vtx" else sorted({v for i in ids for v in (
        me.edges[i].vertices if kind == "e" else me.polygons[i].vertices)})
    ws = [ob.matrix_world @ me.vertices[i].co for i in vids]
    if not ws:
        return
    lo = Vector([min(p[i] for p in ws) for i in range(3)])
    hi = Vector([max(p[i] for p in ws) for i in range(3)])
    c = Vector([_shim._from_bu(x) for x in _shim.to_maya((lo + hi) / 2)])
    d = Vector([float(x) for x in pvt]) - c if pvt is not None else -c
    t = (Matrix.Identity(3) - m) @ d
    for a, x in zip("xyz", t):
        vals[f"translate_{a}"] = vals.get(f"translate_{a}", 0.0) + x


def _move_component(cmd, kind):
    def command(*args, **kwargs):
        f = _Flags(cmd, kwargs)
        vals = _move_values(f, kind == "vtx")
        pvt = f.get("pivot", "pvt")
        for i, a in enumerate("XYZ"):
            one = f.get("pivot" + a, "pv" + a.lower())
            if one is not None:
                raise TypeError(f"{cmd}: Invalid flag 'pivot{a}'")
        ch = f.get("constructionHistory", "ch", True)
        _ignored(f, cmd, _MOVE_IGNORED)
        f.done()

        def run(ob, ids):
            mine = dict(vals)
            ob.update_from_editmode()
            _pivot_shift(ob, kind, ids if ids is not None else range(_ops2._count(ob, kind)), pvt, mine)
            _ops2.call("allset.transform_component", cmd)
            if mine:
                _ops2.call("allset.transform_component_edit", cmd, **mine)
        nodes = _ops2.components(cmd, args, kind, run, cmd, ch)
        _reapply_normals(args)
        return nodes
    command.__name__ = cmd
    command.__doc__ = (f"``{cmd}`` = Edit Mesh > Transform (allset.transform_component) on the named components: "
                       "-t / -ro / -s (world, Maya axes) and -lt / -lr / -ls (local) with their X / Y / Z flags, "
                       "-random; -pivot (default the origin, like Maya) goes into the node's translate (the kit's node "
                       "turns and scales about the selection's centre). Returns [node].")
    return command


polyMoveVertex = _move_component("polyMoveVertex", "vtx")
polyMoveEdge = _move_component("polyMoveEdge", "e")
polyMoveFacet = _move_component("polyMoveFacet", "f")


# --- Slide Edge --------------------------------------------------------------------------------------------------

def slide_edges(bm, edges, amount, side, absolute=False):
    """Maya polySlideEdge: each edge moves both ends along the neighbouring edge of its face on ``side`` (1: the
    face where the edge runs from its first to its second vertex, 0: the other), by ``amount`` of that edge's length
    (``absolute``: ``amount`` mesh units). Moves add up per edge like Maya's: an end shared by two slid edges moves
    twice as far."""
    start = {v: v.co.copy() for v in bm.verts}
    moves = {}
    for e in edges:
        a, b = e.verts
        loops = {lp.vert is a: lp for lp in e.link_loops}
        lp = loops.get(side == 1) or loops.get(side != 1)
        if lp is None:
            continue
        # lp runs along e in its face; the face's neighbouring edges at e's ends: before lp and after lp.link_loop_next
        nxt = lp.link_loop_next
        for end, nb in ((lp.vert, lp.link_loop_prev.vert), (nxt.vert, nxt.link_loop_next.vert)):
            d = start[nb] - start[end]
            if absolute:
                d = d.normalized() * amount if d.length > 1e-12 else d
            else:
                d = d * amount
            moves[end] = moves.get(end, Vector()) + d
    for v, d in moves.items():
        v.co = start[v] + d
    return len(moves)


def polySlideEdge(*args, **kwargs):
    """``polySlideEdge pPlane1.e[3] -ed 0.25 -d 1`` = Mesh Tools > Slide Edge on the named edges with Maya's numbers:
    -edgeDirection = fraction of the side edges (``-absolute 1``: a distance), -direction 0 / 1 = which face's side
    edges. No history node (Maya's command makes none)."""
    f = _Flags("polySlideEdge", kwargs)
    amount = float(f.get("edgeDirection", "ed", 0.0))
    side = int(f.get("direction", "d", 0))
    absolute = _bool(f.get("absolute", "a", False))
    sym = f.get("symmetry", "sym", False)
    f.done()
    if _bool(sym):
        raise RuntimeError("polySlideEdge: -symmetry is not supported")
    from ..operators import normals_maya, prim_history
    from .cmds_components import _Mesh
    found = _ops2.targets("polySlideEdge", args, "e")
    if not found:
        raise RuntimeError("polySlideEdge: no edges given or selected")
    for ob, ids in found.items():
        listed = prim_history.listed_node(ob)[1] is not None
        with _Mesh(ob) as bm:
            edges = list(bm.edges) if ids is None else [bm.edges[i] for i in dict.fromkeys(ids)]
            slide_edges(bm, edges, _shim._to_bu(amount) if absolute else amount, side, absolute)
        prim_history.tweak(ob, listed)      # moved points: Maya keeps the creation node listed
        normals_maya.reapply_object(ob)
    return True


# --- UV sets -----------------------------------------------------------------------------------------------------

def _empty_sets(me):
    from .cmds_poly import EMPTY_UV_SETS
    return list(me.get(EMPTY_UV_SETS) or ())


def _set_empty(me, name, empty):
    from .cmds_poly import EMPTY_UV_SETS
    names = [n for n in _empty_sets(me) if n != name] + ([name] if empty else [])
    if names:
        me[EMPTY_UV_SETS] = names
    elif EMPTY_UV_SETS in me:
        del me[EMPTY_UV_SETS]


def _uv_layer(ob, name, cmd="polyUVSet"):
    layer = ob.data.uv_layers.get(name) if name else ob.data.uv_layers.active
    if layer is None:
        raise RuntimeError(f"{cmd}: {ob.name} has no UV set '{name}'")
    return layer


def _note(context, ob, node_type, listed=None):
    """Note a ``node_type`` node on ``ob``; ``listed``: its history was listed before the command changed the mesh
    (default: now). A mesh with no history gets the node as its first one (Maya)."""
    from ..operators import prim_history
    if not prim_history.history_on(context):
        return None
    name = prim_history.next_node_name(node_type)
    if listed is None:
        listed = prim_history.listed_node(ob)[1] is not None
    if not listed and ob.type == 'MESH':
        prim_history.set_input_node(ob.data, name, node_type)     # no history yet: the node starts it (Maya)
    else:
        prim_history.note_node(ob, name, node_type)
    return name


def polyUVSet(*args, **kwargs):
    """``polyUVSet pCube1 -create -uvSet map2`` = UV Set Editor (Blender's UV Maps): -create (an empty set; the current
    set stays), -copy (-uvSet into -newUVSet, a new set unless it exists), -rename, -delete, -currentUVSet (-uvSet
    becomes current); ``-q -allUVSets`` / ``-q -currentUVSet`` (``-perInstance`` accepted). Leaves Maya's
    createUVSet / copyUVSet / deleteUVSet history nodes."""
    f = _Flags("polyUVSet", kwargs)
    q = f.get("query", "q", False)
    create = f.get("create", "cr", False)
    rename = f.get("rename", "rn", False)
    copy = f.get("copy", "cp", False)
    delete = f.get("delete", "d", False)
    cur = f.get("currentUVSet", "cuv", False)
    allsets = f.get("allUVSets", "auv", False)
    uvset = f.get("uvSet", "uvs")
    new = f.get("newUVSet", "nuv")
    f.get("perInstance", "pi")
    f.get("uvSetName", "uvn")
    ch = f.get("constructionHistory", "ch", True)
    f.done()
    context = bpy.context
    obs = _mesh_objects("polyUVSet", args)
    if q:
        ob = obs[0]
        me = ob.data
        if allsets:
            return [layer.name for layer in me.uv_layers]
        if cur:
            return [me.uv_layers.active.name] if me.uv_layers.active else []
        raise RuntimeError("polyUVSet: query -allUVSets or -currentUVSet")
    out = None
    with _history(context, ch):
        for ob in obs:
            me = ob.data
            if ob.mode == 'EDIT':
                ob.update_from_editmode()
                bpy.ops.object.mode_set(mode='OBJECT')
            active = me.uv_layers.active
            active_name = active.name if active is not None else None
            if create:
                name = uvset or "uvSet1"
                if me.uv_layers.get(name) is not None:
                    raise RuntimeError(f"polyUVSet: {ob.name} already has a UV set '{name}'")
                layer = me.uv_layers.new(name=name, do_init=False)
                layer.name = name
                if active_name is not None:
                    me.uv_layers.active = me.uv_layers[active_name]
                _set_empty(me, layer.name, True)
                _note(context, ob, "createUVSet")
                out = [layer.name]
            elif copy:
                src = _uv_layer(ob, uvset)
                name = new or "uvSet1"
                dst = me.uv_layers.get(name)
                src_name = src.name
                if dst is None:
                    dst = me.uv_layers.new(name=name, do_init=False)
                    dst.name = name
                src = me.uv_layers[src_name]
                dst.uv.foreach_set("vector", [c for d in src.uv for c in d.vector])
                _set_empty(me, dst.name, src.name in _empty_sets(me))
                if active_name is not None:
                    me.uv_layers.active = me.uv_layers[active_name]
                _note(context, ob, "copyUVSet")
                out = [dst.name]
            elif rename:
                layer = _uv_layer(ob, uvset)
                old, layer.name = layer.name, new
                if old in _empty_sets(me):
                    _set_empty(me, old, False)
                    _set_empty(me, layer.name, True)
                out = None             # Maya's -rename returns nothing
            elif delete:
                layer = _uv_layer(ob, uvset)
                if len(me.uv_layers) < 2:
                    raise RuntimeError(f"polyUVSet: can't delete {ob.name}'s last UV set")
                name = layer.name
                me.uv_layers.remove(layer)
                _set_empty(me, name, False)
                if active_name is not None and active_name != name and me.uv_layers.get(active_name):
                    me.uv_layers.active = me.uv_layers[active_name]
                _note(context, ob, "deleteUVSet")
            elif cur:
                layer = _uv_layer(ob, uvset)
                me.uv_layers.active = layer
                layer.active_render = True
            else:
                raise RuntimeError("polyUVSet: give -create, -copy, -rename, -delete or -currentUVSet")
            me.update()
    return out


# --- polySelectConstraint ----------------------------------------------------------------------------------------

_TYPES = {0x0001: "vtx", 0x8000: "e", 0x0008: "f"}
# (long, short, default): the constraint settings kept for the session like Maya's (polySelectConstraint -q)
_SC_FLAGS = (("mode", "m", 0), ("type", "t", 0x0000), ("where", "w", 0), ("smoothness", "sm", 0),
             ("angle", "a", 0), ("anglebound", "ab", (0.0, 180.0)), ("orient", "o", 0),
             ("orientaxis", "oa", (0.0, 0.0, 0.0)), ("orientbound", "ob", (0.0, 360.0)),
             ("geometricarea", "ga", 0), ("geometricareabound", "gab", (0.0, 0.0)), ("order", "order", 0),
             ("orderbound", "orb", (0, 0)), ("size", "sz", 0), ("length", "l", 0),
             ("lengthbound", "lb", (0.0, 0.0)), ("convexity", "c", 0), ("planarity", "p", 0),
             ("nonmanifold", "nm", 0), ("holes", "h", 0), ("textured", "tx", 0), ("visibility", "v", 0),
             ("crease", "cr", 0), ("propagate", "pp", 0), ("random", "r", 0), ("shell", "sh", False),
             ("returnSelection", "rs", False))
_SC_UNSUPPORTED = ("convexity", "planarity", "nonmanifold", "holes", "textured", "visibility", "crease",
                   "propagate", "random")
_SC_STATE = {long: default for long, _s, default in _SC_FLAGS}


def _in_range(value, bound, active, eps=1e-6):
    """Maya's range constraints: 1 = inside [min, max], 2 = outside."""
    inside = bound[0] - eps <= value <= bound[1] + eps
    return inside if active == 1 else not inside


def _maya_normal(mw3, n):
    w = mw3 @ n
    return Vector(_shim.to_maya(w.normalized() if w.length > 1e-12 else w))


def _face_area(mw, f):
    pts = [mw @ v.co for v in f.verts]
    total = Vector()
    for i in range(1, len(pts) - 1):
        total += (pts[i] - pts[0]).cross(pts[i + 1] - pts[0])
    return total.length / 2


def constraint_ids(ob, bm, kind, ids, state):
    """The ids among ``ids`` (None = all) of ``kind`` components of ``bm`` that pass the constraint ``state``."""
    from ..operators.bevel_hardness_uvs import is_hard
    mw = ob.matrix_world
    mw3 = mw.to_3x3()
    unit = _shim._from_bu(1.0)
    seq = {"vtx": bm.verts, "e": bm.edges, "f": bm.faces}[kind]
    seq.ensure_lookup_table()
    bm.normal_update()
    out = []
    for i in (range(len(seq)) if ids is None else ids):
        el = seq[i]
        w = state["where"]
        if w:
            if kind == "f":
                border = any(e.is_boundary for e in el.edges)
            else:
                border = el.is_boundary
            if border != (w == 1):
                continue
        if state["smoothness"] and kind == "e":
            if is_hard(el) != (state["smoothness"] == 1):
                continue
        if state["angle"] and kind == "e":
            if len(el.link_faces) != 2:
                continue
            n0, n1 = (_maya_normal(mw3, f.normal) for f in el.link_faces)
            ang = math.degrees(n0.angle(n1, 0.0))
            if not _in_range(ang, state["anglebound"], state["angle"], 1e-4):
                continue
        if state["orient"]:
            if kind == "e":
                n = sum((f.normal for f in el.link_faces), Vector())
            else:
                n = el.normal
            axis = Vector(state["orientaxis"])
            if n.length < 1e-12 or axis.length < 1e-12:
                continue
            ang = math.degrees(_maya_normal(mw3, n).angle(axis.normalized(), 0.0))
            if not _in_range(ang, state["orientbound"], state["orient"], 1e-4):
                continue
        if state["geometricarea"] and kind == "f":
            if not _in_range(_face_area(mw, el) * unit * unit, state["geometricareabound"],
                             state["geometricarea"]):
                continue
        if state["order"] and kind == "vtx":
            if not _in_range(len(el.link_edges), state["orderbound"], state["order"], 0):
                continue
        if state["size"] and kind == "f":
            n = len(el.verts)
            if (1 if n == 3 else 2 if n == 4 else 3) != state["size"]:
                continue
        if state["length"] and kind == "e":
            length = (mw @ el.verts[0].co - mw @ el.verts[1].co).length * unit
            if not _in_range(length, state["lengthbound"], state["length"]):
                continue
        out.append(i)
    return out


def polySelectConstraint(*args, **kwargs):
    """``polySelectConstraint -m 3 -t 0x8000 -w 1`` = Select > Select Using Constraints: the settings stay for the
    session like Maya's. -mode 2 (current) filters the component selection, 3 (all and next) selects every
    matching component of the selected meshes; 1 (next) only keeps the settings; -dis turns it off and resets them.
    Types: vertices 0x0001, edges 0x8000, faces 0x0008. Constraints: -where (1 border / 2 inside), -smoothness (1 hard
    / 2 smooth edges), -angle / -anglebound (between an edge's faces), -orient / -orientaxis / -orientbound (normal
    to a Maya-axes direction), -geometricarea / -gab (faces, world), -order / -orb (edges per vertex), -size (1
    triangles / 2 quads / 3 n-sided), -length / -lb (edges, world); range constraints 1 = inside, 2 = outside.
    ``-q -flag`` returns a setting."""
    from . import cmds_select_ops as sel
    f = _Flags("polySelectConstraint", kwargs)
    q = f.get("query", "q", False)
    dis = f.get("disable", "dis", False)
    given = {}
    for long, short, _d in _SC_FLAGS:
        v = f.get(long, short)
        if v is not None:
            given[long] = v
    f.get("stateString", "sts")
    f.done()
    if q:
        if not given:
            return dict(_SC_STATE)
        long = next(iter(given))
        v = _SC_STATE[long]
        return list(v) if isinstance(v, tuple) else v
    if dis:
        _SC_STATE.update({long: default for long, _s, default in _SC_FLAGS})
        return None
    for long, v in given.items():
        if long in _SC_UNSUPPORTED and v:
            raise RuntimeError(f"polySelectConstraint: -{long} is not supported")
        _SC_STATE[long] = tuple(float(x) for x in v) if isinstance(v, (list, tuple)) else v
    mode = int(_SC_STATE["mode"])
    if mode not in (2, 3):
        return None
    kinds = [k for bit, k in _TYPES.items() if int(_SC_STATE["type"]) & bit]
    if int(_SC_STATE["type"]) & ~sum(_TYPES):
        raise RuntimeError("polySelectConstraint: only vertex (0x0001), edge (0x8000) and face (0x0008) types")
    if len(kinds) != 1:
        raise RuntimeError("polySelectConstraint: give one component -type")
    kind = kinds[0]
    if mode == 2:
        picked = [(ob, k, ids) for ob, k, ids in sel.selected_components()]
        if not picked:
            picked = [(ob, kind, None) for ob in _shim._selection() if ob.type == 'MESH']
        picked = [(ob, kind, ids if k == kind else _ops2._convert(ob, k, kind, ids) if kind == "vtx" else None)
                  for ob, k, ids in picked]
    else:
        obs = []
        for ob, _k, _ids in sel.selected_components():
            obs.append(ob)
        for ob in _shim._selection():
            if ob.type == 'MESH' and ob not in obs:
                obs.append(ob)
        picked = [(ob, kind, None) for ob in obs]
    if not picked:
        return None
    items = []
    for ob, k, ids in picked:
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        try:
            items.append((ob, k, constraint_ids(ob, bm, k, ids, _SC_STATE)))
        finally:
            bm.free()
    sel.select_components(items)
    if _SC_STATE["returnSelection"]:
        out = []
        for ob, k, ids in items:
            out += sel.names_of(ob.name, k, ids, False)
        return out
    return None


# --- normals -----------------------------------------------------------------------------------------------------

_NPV_NODE = re.compile(r"^polyNormalPerVertex\d+$")


def _corners_by_vertex(me):
    by_v = {}
    for poly in me.polygons:
        for li in poly.loop_indices:
            by_v.setdefault(me.loops[li].vertex_index, []).append(li)
    return by_v


def polyNormalPerVertex(*args, **kwargs):
    """``polyNormalPerVertex pCube1.vtx[0:3] -fn 1`` = Mesh Display > Lock Normals (``-ufn 1``: Unlock Normals,
    ``-xyz x y z``: Set Vertex Normal, Maya axes) on the named vertices (operators/normals_maya.py: locked normals
    stay as they are when vertices move). ``-q -fn`` lists each vertex's corners' lock state, ``-q -xyz`` their
    normals. Like Maya, edits right after another one change its polyNormalPerVertex node."""
    from ..operators import normals_maya as nm
    f = _Flags("polyNormalPerVertex", kwargs)
    q = f.get("query", "q", False)
    fn = f.get("freezeNormal", "fn")
    ufn = f.get("unFreezeNormal", "ufn")
    xyz = f.get("normalXYZ", "xyz")
    for long, short in (("x", "x"), ("y", "y"), ("z", "z")):
        if f.get(long, short) is not None:
            raise TypeError(f"polyNormalPerVertex: use -normalXYZ, not -{long}")
    f.get("relative", "rel")
    f.get("allLocked", "al")
    ch = f.get("constructionHistory", "ch", True)
    f.done()
    if q:
        out = []
        for ob, ids in _ops2.targets("polyNormalPerVertex", args, "vtx").items():
            if ob.mode == 'EDIT':
                ob.update_from_editmode()
            me = ob.data
            by_v = _corners_by_vertex(me)
            locked = nm.locked_corners(me) if fn or ufn or not xyz else None
            normals = [n.vector for n in me.corner_normals] if xyz else None
            for v in (range(len(me.vertices)) if ids is None else ids):
                for li in by_v.get(v, []):
                    if xyz:
                        out += list(_shim.to_maya(normals[li]))
                    elif ufn:
                        out.append(not locked[li])
                    else:
                        out.append(bool(locked[li]))
        return out
    if xyz is not None:
        b = _shim.from_maya(tuple(float(x) for x in xyz), "LOC")
        opid, props = "allset.set_vertex_normal", {"x": b[0], "y": b[1], "z": b[2]}
    elif ufn is not None and _bool(ufn):
        opid, props = "allset.lock_normals", {"unlock": True}
    elif fn is not None:
        opid, props = "allset.lock_normals", {"unlock": not _bool(fn)}
    else:
        raise RuntimeError("polyNormalPerVertex: give -freezeNormal, -unFreezeNormal or -normalXYZ")
    context = bpy.context
    found = _ops2.targets("polyNormalPerVertex", args, "vtx")
    if not found:
        raise RuntimeError("polyNormalPerVertex: no vertices given or selected")
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = _ops2.inputs(ob)
            with _ops2.edit(context, ob, "vtx", ids):
                _ops2.call(opid, "polyNormalPerVertex", **props)
            if before and _NPV_NODE.match(before[0]):
                out.append(before[0])           # Maya edits the polyNormalPerVertex node right below
                continue
            node = _ops2.finish(context, ob, before, "polyNormalPerVertex", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


def _wrap_make_identity(make_identity):
    def makeIdentity(*args, **kwargs):
        """``makeIdentity -apply 1 ... -n 1`` = Freeze Transformations with Normals: the normals keep their look and
        are locked like Maya's (``-n 2``: only for a non-rigid change: non-uniform scale or shear)."""
        n = 0
        for key in ("normal", "n"):
            if key in kwargs:
                n = int(kwargs[key])
        apply_ = any(_bool(kwargs.get(k, False)) for k in ("apply", "a"))
        lock = []
        if n and apply_:
            from ..operators import freeze
            for ob in freeze.hierarchy(_shim._objects(args)):
                if ob.type != 'MESH':
                    continue
                if n == 1 or not _orthogonal(ob.matrix_world.to_3x3()):
                    lock.append(ob)
        r = make_identity(*args, **kwargs)
        if lock:
            from ..operators import normals_maya as nm
            for ob in lock:
                if ob.mode == 'EDIT':
                    continue
                me = ob.data
                normals = [tuple(c.vector) for c in me.corner_normals]
                nm.write(me, normals, [True] * len(normals))
                me.update()
        return r
    makeIdentity.__doc__ = (make_identity.__doc__ or "") + "\n" + makeIdentity.__doc__
    return makeIdentity


def _orthogonal(m):
    """The 3x3 matrix is a rotation times a uniform scale (Maya's rigid change)."""
    sc = m.col[0].length
    if sc < 1e-12:
        return False
    k = m * (1.0 / sc)
    return all(abs((k.col[i]).dot(k.col[j]) - (1.0 if i == j else 0.0)) < 1e-6 for i in range(3) for j in range(3))


# --- Transfer Attributes / polyTransfer --------------------------------------------------------------------------

class _Source:
    """The evaluated source mesh: vertex positions (world or object space), faces, corner UVs, a BVH tree."""

    def __init__(self, ob, world):
        from mathutils.bvhtree import BVHTree
        dg = bpy.context.evaluated_depsgraph_get()
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        try:
            mw = ob.matrix_world
            self.co = [(mw @ v.co) if world else v.co.copy() for v in me.vertices]
            self.polys = [tuple(p.vertices) for p in me.polygons]
            self.loops = [tuple(p.loop_indices) for p in me.polygons]
            self.uv = {layer.name: [d.uv.copy() for d in layer.data] for layer in me.uv_layers}
            self.active_uv = me.uv_layers.active.name if me.uv_layers.active else None
            self.loop_count = len(me.loops)
        finally:
            ev.to_mesh_clear()
        self.tree = BVHTree.FromPolygons(self.co, self.polys) if self.polys else None

    def nearest(self, p):
        hit = self.tree.find_nearest(p) if self.tree is not None else (None, None, None, None)
        return hit[0], hit[2]

    def along(self, p, n):
        """The nearest surface hit along +/- ``n`` from ``p`` (Maya's closest along normal), else the closest point."""
        best = None
        if self.tree is not None and n.length > 1e-12:
            for d in (n, -n):
                loc, _nrm, idx, dist = self.tree.ray_cast(p, d)
                if loc is not None and (best is None or dist < best[2]):
                    best = (loc, idx, dist)
        if best is None:
            return self.nearest(p)
        return best[0], best[1]

    def uv_at(self, layer, face, p):
        from mathutils.interpolate import poly_3d_calc
        corners = self.loops[face]
        w = poly_3d_calc([self.co[v] for v in self.polys[face]], p)
        uv = Vector((0.0, 0.0))
        for k, li in zip(w, corners):
            uv += self.uv[layer][li] * k
        return uv


def _transfer(dst, src, positions=False, uvs=0, space=0, search=0, src_set=None, dst_set=None):
    """Copy positions / UVs from ``src`` onto ``dst`` (baked; object mode). ``space``: 0 world, 1 object space,
    3 / 4 component (by id); ``search``: 0 closest along the normal, else the closest point."""
    world = space == 0
    by_id = space in (3, 4)
    s = _Source(src, world)
    me = dst.data
    mw = dst.matrix_world
    inv = mw.inverted_safe()
    if positions:
        normals = [v.normal.copy() for v in me.vertices]
        new = []
        for i, v in enumerate(me.vertices):
            if by_id:
                new.append(s.co[i].copy() if i < len(s.co) else v.co.copy())
                continue
            p = (mw @ v.co) if world else v.co.copy()
            n = ((mw.to_3x3() @ normals[i]) if world else normals[i]).normalized()
            loc, _f = s.along(p, n) if search == 0 else s.nearest(p)
            new.append(((inv @ loc) if world else loc) if loc is not None else v.co.copy())
        for v, co in zip(me.vertices, new):
            v.co = co
    if uvs:
        pairs = []
        if uvs == 2:
            pairs = [(name, name) for name in s.uv]
        else:
            pairs = [(src_set or s.active_uv, dst_set or (me.uv_layers.active.name if me.uv_layers.active else None))]
        for sname, dname in pairs:
            if sname not in s.uv:
                raise RuntimeError(f"transferAttributes: {src.name} has no UV set '{sname}'")
            layer = me.uv_layers.get(dname) if dname else None
            if layer is None:
                layer = me.uv_layers.new(name=dname or sname, do_init=False)
            if by_id:
                if s.loop_count != len(me.loops):
                    raise RuntimeError(f"transferAttributes: {src.name} and {dst.name} differ in topology")
                for i, d in enumerate(layer.data):
                    d.uv = s.uv[sname][i]
                continue
            for poly in me.polygons:
                for li in poly.loop_indices:
                    co = me.vertices[me.loops[li].vertex_index].co
                    p = (mw @ co) if world else co.copy()
                    loc, face = s.nearest(p)
                    if loc is not None:
                        layer.data[li].uv = s.uv_at(sname, face, loc)
            from .cmds_poly import EMPTY_UV_SETS
            if dname in (me.get(EMPTY_UV_SETS) or ()):
                _set_empty(me, dname, False)
    me.update()


def _note_source(context, dst, node_type, src):
    from ..operators import prim_history
    if not prim_history.history_on(context):
        return None
    name = prim_history.next_node_name(node_type)
    prim_history.note_node(dst, name, node_type, source=src)
    return name


def _prepare(obs):
    for ob in obs:
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    bpy.context.view_layer.update()


def transferAttributes(*args, **kwargs):
    """``transferAttributes src dst -pos 1 -spa 3`` = Mesh > Transfer Attributes, baked into the target (the source
    stays upstream in its history like Maya's node): -transferPositions (vertex positions; Blender's Data Transfer
    has none, so the kit samples the source itself), -transferUVs 1 (current / -sourceUvSet -> -targetUvSet) or 2
    (all sets); -sampleSpace 0 world, 1 local, 3 / 4 component (by id); -searchMethod 0 closest along the normal,
    else the closest point. Normals and colours are not supported. Returns [transferAttributesN]."""
    f = _Flags("transferAttributes", kwargs)
    pos = int(f.get("transferPositions", "pos", 0))
    uvs = int(f.get("transferUVs", "uvs", 0))
    nml = int(f.get("transferNormals", "nml", 0))
    col = int(f.get("transferColors", "col", 0))
    spa = int(f.get("sampleSpace", "spa", 0))
    sm = int(f.get("searchMethod", "sm", 0))
    sus = f.get("sourceUvSet", "sus")
    tus = f.get("targetUvSet", "tus")
    fuv = int(f.get("flipUVs", "fuv", 0))
    for long, short in (("sourceColorSet", "scs"), ("targetColorSet", "tcs"), ("colorBorders", "clb"),
                        ("searchScaleX", "ssx"), ("searchScaleY", "ssy"), ("searchScaleZ", "ssz"),
                        ("searchDistance", "sd"), ("sourceUvSpace", "suv"), ("targetUvSpace", "tuv"),
                        ("matchChoice", "mch")):
        f.get(long, short)
    _ignored(f, "transferAttributes", _CACHE)
    f.done()
    if nml or col:
        raise RuntimeError("transferAttributes: normals and colours are not supported")
    if fuv:
        raise RuntimeError("transferAttributes: -flipUVs is not supported")
    if spa not in (0, 1, 3, 4):
        raise RuntimeError(f"transferAttributes: -sampleSpace {spa} is not supported")
    obs = _mesh_objects("transferAttributes", args)
    if len(obs) < 2:
        raise RuntimeError("transferAttributes: give the source and then the target mesh")
    src, targets = obs[0], obs[1:]
    _prepare(obs)
    context = bpy.context
    out = []
    for dst in targets:
        listed = _listed(dst)
        _transfer(dst, src, positions=bool(pos), uvs=uvs, space=spa, search=sm, src_set=sus, dst_set=tus)
        _keep_listed(dst, listed)
        name = _note_source(context, dst, "transferAttributes", src)
        if name:
            out.append(name)
    return out


def _listed(ob):
    from ..operators import prim_history
    return prim_history.listed_node(ob)[1] is not None


def _keep_listed(ob, listed):
    """The baked points changed the shape: the creation node stays listed (Maya keeps it upstream)."""
    from ..operators import prim_history
    prim_history.keep_listed(ob, listed)


def polyTransfer(*args, **kwargs):
    """``polyTransfer pPlane2 -ao pPlane1 -v 1 -uv 1`` = copy vertex positions (-vertices) and / or UVs (-uvSets) by id
    from the alternate object (same topology), baked like the kit's other nodes; vertex colours are not supported.
    Returns [polyTransferN]."""
    f = _Flags("polyTransfer", kwargs)
    ao = f.get("alternateObject", "ao")
    v = _bool(f.get("vertices", "v", False))
    uv = _bool(f.get("uvSets", "uv", False))
    vc = _bool(f.get("vertexColor", "vc", False))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyTransfer", _CACHE)
    f.done()
    if vc:
        raise RuntimeError("polyTransfer: -vertexColor is not supported")
    if ao is None:
        raise RuntimeError("polyTransfer: give the -alternateObject")
    src = _mesh_objects("polyTransfer", [ao])[0]
    obs = _mesh_objects("polyTransfer", args)
    _prepare(obs + [src])
    context = bpy.context
    out = []
    with _history(context, ch):
        for dst in obs:
            listed = _listed(dst)
            _transfer(dst, src, positions=v, uvs=2 if uv else 0, space=3)
            _keep_listed(dst, listed)
            name = _note_source(context, dst, "polyTransfer", src) if ch else None
            if name:
                out.append(name)
    return out


# --- Merge Edge --------------------------------------------------------------------------------------------------

def merge_edges(bm, e1, e2, mode=1):
    """Maya polyMergeEdge: border edge ``e2`` welds onto border edge ``e1`` (their ends paired against the run of
    their faces); ``mode`` 0 = at the first edge, 1 = halfway, 2 = at the second. Like Maya what is left keeps its
    order (each removed vertex / edge goes; a remade face keeps its id and first corner). Returns False when the
    edges can't be merged."""
    from ..operators import maya_ids
    if e1 is e2 or not (e1.is_boundary and e2.is_boundary) or set(e1.verts) & set(e2.verts):
        return False
    l1, l2 = e1.link_loops[0], e2.link_loops[0]
    a, b = l1.vert, l1.link_loop_next.vert
    c, d = l2.vert, l2.link_loop_next.vert
    pairs = ((a, d), (b, c))
    for keep, gone in pairs:
        if mode == 1:
            keep.co = (keep.co + gone.co) / 2
        elif mode == 2:
            keep.co = gone.co.copy()
    snap = maya_ids.Snapshot(bm)
    alias = {gone: keep for keep, gone in pairs}
    firsts = {i: alias.get(corners[0], corners[0]) for i, corners, _f in snap.faces}
    sets = {i: frozenset(alias.get(v, v) for v in corners) for i, corners, _f in snap.faces}
    bmesh.ops.weld_verts(bm, targetmap=dict((gone, keep) for keep, gone in pairs))
    known = {f for _i, _c, f in snap.faces if f.is_valid}
    faces = {}
    for f in list(bm.faces):
        if f in known:
            continue
        vs = frozenset(f.verts)
        i = next((k for k, st in sets.items() if st == vs), None)
        if i is None:
            continue
        f = maya_ids.start_at(bm, f, firsts[i])
        faces[f] = i
    for i, _c, f in snap.faces:
        if f.is_valid and f in known and [lp.vert for lp in f.loops][0] is not firsts[i]:
            nf = maya_ids.start_at(bm, f, firsts[i])
            if nf is not f:
                faces[nf] = i
    maya_ids.merge_renumber(bm, snap, alias=alias, faces=faces)
    return True


def polyMergeEdge(*args, **kwargs):
    """``polyMergeEdge pPlane1 -fe 2 -se 5 -mm 1`` = the Merge Edge Tool's command: two border edges of one mesh weld
    together (-mergeMode 0 at the first edge, 1 halfway, 2 at the second), with Maya's numbering. Returns
    [polyMergeEdgeN]."""
    from .cmds_components import _Mesh
    f = _Flags("polyMergeEdge", kwargs)
    fe = f.get("firstEdge", "fe")
    se = f.get("secondEdge", "se")
    mm = int(f.get("mergeMode", "mm", 1))
    f.get("mergeTexture", "mt")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMergeEdge", _CACHE)
    f.done()
    if fe is None or se is None:
        raise RuntimeError("polyMergeEdge: give -firstEdge and -secondEdge")
    obs = _mesh_objects("polyMergeEdge", args)
    _prepare(obs)
    context = bpy.context
    out = []
    with _history(context, ch):
        for ob in obs:
            listed = _listed(ob)
            with _Mesh(ob) as bm:
                n = len(bm.edges)
                if not (0 <= int(fe) < n and 0 <= int(se) < n):
                    raise RuntimeError(f"polyMergeEdge: {ob.name} has no edge {fe} / {se}")
                if not merge_edges(bm, bm.edges[int(fe)], bm.edges[int(se)], mm):
                    raise RuntimeError(f"polyMergeEdge: {ob.name}.e[{fe}] and .e[{se}] are not two separate border "
                                       "edges")
            name = _note(context, ob, "polyMergeEdge", listed) if ch else None
            if name:
                out.append(name)
    return out


# --- Cut Faces ---------------------------------------------------------------------------------------------------

def cut_faces(bm, co, no, delete=False):
    """Maya polyCut: cut every face of ``bm`` along the plane (``co``, ``no``, mesh space) with Maya's numbering:
    old elements keep their ids; the new points follow the cut edges by edge id; a cut edge keeps its id for the
    half at its first vertex, the other halves follow by edge id, then the cuts inside the faces by face id; each
    face keeps its id (and first corner) for the piece holding its first corner, the other pieces follow by face
    id, each starting where its cut runs. ``delete``: the faces behind the plane go (Maya -deleteFaces)."""
    from ..operators import maya_ids
    for seq in (bm.verts, bm.edges, bm.faces):
        seq.index_update()
    nv, ne, nf = len(bm.verts), len(bm.edges), len(bm.faces)
    old_v = {v: v.index for v in bm.verts}
    old_e = [(e.index, e.verts[0], e.verts[1]) for e in bm.edges]
    old_f = {f: (f.index, [lp.vert for lp in f.loops]) for f in bm.faces}
    res = bmesh.ops.bisect_plane(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces), dist=1e-6,
                                 plane_co=co, plane_no=no)
    new_verts = [v for v in res["geom_cut"] if isinstance(v, bmesh.types.BMVert) and v not in old_v]
    split_of = {}           # new vertex -> (old edge id, first end, second end)
    for k, a, b in old_e:
        for v in new_verts:
            if v in split_of:
                continue
            ends = {e.other_vert(v) for e in v.link_edges}
            if a in ends and b in ends:
                split_of[v] = (k, a, b)
    vkey = dict(old_v)
    for v, (k, _a, _b) in split_of.items():
        vkey[v] = nv + k / (ne + 1.0)
    ekey = {}
    for e in bm.edges:
        x, y = e.verts
        hit = None
        for v, other in ((x, y), (y, x)):
            if v in split_of:
                k, a, b = split_of[v]
                if other is a:
                    hit = k
                elif other is b:
                    hit = ne + k
        if hit is not None:
            ekey[e] = hit
    for k, a, b in old_e:
        for e in a.link_edges:
            if e.other_vert(a) is b and e not in ekey:
                ekey[e] = k
    cut_edges = [e for e in bm.edges if e not in ekey]
    fkey, starts = {}, {}
    first_of = {i: corners[0] for i, corners in old_f.values()}
    for f in bm.faces:
        if f in old_f:
            i = old_f[f][0]
        else:
            i = None
            for e in f.edges:
                if e in cut_edges:
                    other = next((g for g in e.link_faces if g is not f and g in old_f), None)
                    if other is not None:
                        i = old_f[other][0]
                        break
            if i is None:
                continue
        if first_of[i] in f.verts:
            fkey[f], starts[f] = i, first_of[i]
            continue
        fkey[f] = nf + i
        loops = list(f.loops)
        starts[f] = next((lp.vert for lp in loops if lp.edge in cut_edges), loops[0].vert)
    for e in cut_edges:
        fs = [fkey[f] for f in e.link_faces if f in fkey]
        i = min((x if x < nf else x - nf) for x in fs) if fs else nf
        ekey[e] = 2 * ne + i
    for f, v in list(starts.items()):
        g = maya_ids.start_at(bm, f, v)
        if g is not f:
            fkey[g] = fkey.pop(f)
    maya_ids.reorder(bm, vkey, ekey, fkey)
    if delete:
        gone = [f for f in bm.faces if (f.calc_center_median() - co).dot(no) < 0]
        bmesh.ops.delete(bm, geom=gone, context='FACES')
        for seq in (bm.verts, bm.edges, bm.faces):
            seq.index_update()
            seq.ensure_lookup_table()
    return len(new_verts)


def polyCut(*args, **kwargs):
    """``polyCut pCube1 -pc 0 0.2 0 -ro 0 0 20`` = Mesh Tools > Cut Faces: every face of the meshes (or the named
    faces' meshes) is cut along the plane through -cutPlaneCenter, turned by -cutPlaneRotate (Maya axes, degrees;
    0 0 0 = the plane facing Z); -deleteFaces 1 removes the faces behind the plane. Maya's numbering. Returns
    [polyCutN]."""
    from mathutils import Euler
    from .cmds_components import _Mesh
    f = _Flags("polyCut", kwargs)
    pc = f.get("cutPlaneCenter", "pc", (0.0, 0.0, 0.0))
    ro = f.get("cutPlaneRotate", "ro", (0.0, 0.0, 0.0))
    df = _bool(f.get("deleteFaces", "df", False))
    ef = _bool(f.get("extractFaces", "ef", False))
    f.get("cutPlaneSize", "ps")
    f.get("cutPlaneWidth", "pw")
    f.get("cutPlaneHeight", "ph")
    f.get("worldSpace", "ws")
    f.get("onObject", "oo")
    eo = f.get("extractOffset", "eo")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyCut", _CACHE)
    f.done()
    if ef or eo is not None and any(float(x) for x in eo):
        raise RuntimeError("polyCut: -extractFaces is not supported")
    obs = _mesh_objects("polyCut", args)
    _prepare(obs)
    rot = Euler([math.radians(float(x)) for x in ro], 'XYZ').to_matrix()
    n_w = Vector(_shim.from_maya(tuple(rot @ Vector((0.0, 0.0, 1.0)))))
    c_w = Vector(_shim.from_maya([_shim._to_bu(float(x)) for x in pc]))
    context = bpy.context
    out = []
    with _history(context, ch):
        for ob in obs:
            mw = ob.matrix_world
            co = mw.inverted_safe() @ c_w
            no = (mw.to_3x3().transposed() @ n_w).normalized()
            listed = _listed(ob)
            with _Mesh(ob) as bm:
                cut_faces(bm, co, no, df)
            name = _note(context, ob, "polyCut", listed) if ch else None
            if name:
                out.append(name)
    _shim._select_only(obs)
    return out


# --- Project Curve on Mesh ---------------------------------------------------------------------------------------

def _curve_points(ob, samples=50):
    """World points along curve object ``ob`` (a polyline's own points; a smooth curve sampled)."""
    mw = ob.matrix_world
    out = []
    for sp in ob.data.splines:
        if sp.type == 'POLY' or (sp.type == 'NURBS' and sp.order_u == 2):
            pts = [mw @ Vector(p.co[:3]) for p in sp.points]
        else:
            dg = bpy.context.evaluated_depsgraph_get()
            ev = ob.evaluated_get(dg)
            me = ev.to_mesh()
            try:
                pts = [mw @ v.co for v in me.vertices]
            finally:
                ev.to_mesh_clear()
        out.append(pts)
    return out


def project_polyline(ob, pts, direction):
    """Maya polyProjectCurve on mesh ``ob`` (world): the polyline ``pts`` projected along ``direction``: its ends and
    every crossing with a mesh edge (a crossing through a vertex once)."""
    from mathutils.bvhtree import BVHTree
    from mathutils import geometry
    mw = ob.matrix_world
    me = ob.data
    co = [mw @ v.co for v in me.vertices]
    tree = BVHTree.FromPolygons(co, [tuple(p.vertices) for p in me.polygons])
    d = direction.normalized()
    u = d.orthogonal().normalized()
    w = d.cross(u)

    def flat(p):
        return Vector((p.dot(u), p.dot(w)))

    def hit(p):
        for sign in (1.0, -1.0):
            loc = tree.ray_cast(p, d * sign)[0]
            if loc is not None:
                return loc
        return None
    out = []
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        fa, fb = flat(a), flat(b)
        seg = []
        for e in me.edges:
            p0, p1 = co[e.vertices[0]], co[e.vertices[1]]
            x = geometry.intersect_line_line_2d(fa, fb, flat(p0), flat(p1))
            if x is None:
                continue
            t = (x - fa).length / max((fb - fa).length, 1e-12)
            s_ = (x - flat(p0)).length / max((flat(p1) - flat(p0)).length, 1e-12)
            seg.append((t, p0.lerp(p1, s_)))
        ends = [(0.0, hit(a)), (1.0, hit(b))] if i == 0 else [(1.0, hit(b))]
        seg += [(t, p) for t, p in ends if p is not None]
        seg.sort(key=lambda tp: tp[0])
        for _t, p in seg:
            if not out or (out[-1] - p).length > 1e-5:
                out.append(p)
    return out


_PROJECT_NODE = "allset_projection_node"


def polyProjectCurve(*args, **kwargs):
    """``polyProjectCurve pPlane1 curve1 -d 0 -1 0`` = Mesh Tools > Project Curve on Mesh: the curve projected along
    -direction (Maya axes) onto the mesh as a linear curve through its ends and every crossing with a mesh edge,
    under a group like Maya's (polyProjectionCurveN / polyProjectionCurveN_1, shape polyProjectionCurveN_Shape1).
    Returns [group, polyProjectCurveN]."""
    f = _Flags("polyProjectCurve", kwargs)
    direction = f.get("direction", "d", (0.0, 0.0, 0.0))
    auto = f.get("automatic", "ao", None)
    f.get("pointsOnEdges", "poe")
    f.get("curveSamples", "cs")
    f.get("tolerance", "tol")
    f.get("addUnderTransform", "aut")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyProjectCurve", _CACHE)
    f.done()
    names = _names(args)
    if len(names) < 2:
        raise RuntimeError("polyProjectCurve: give the mesh and then the curve")
    mesh = _shim._object(names[0])
    curves = [_shim._object(n) for n in names[1:]]
    if mesh.type != 'MESH' or any(c.type != 'CURVE' for c in curves):
        raise RuntimeError("polyProjectCurve: give a polygon mesh and NURBS curves")
    dvec = Vector(_shim.from_maya(tuple(float(x) for x in direction)))
    if dvec.length < 1e-12:
        if auto is not None and not _bool(auto):
            raise RuntimeError("polyProjectCurve: give -direction")
        dvec = Vector(_shim.from_maya((0.0, -1.0, 0.0)))
    _prepare([mesh])
    context = bpy.context
    n = 1
    while f"polyProjectionCurve{n}" in bpy.data.objects:
        n += 1
    base = f"polyProjectionCurve{n}"
    group = bpy.data.objects.new(base, None)
    group.empty_display_size = 0.0
    group["allset_node_type"] = "curveVarGroup"
    coll = context.collection or context.scene.collection
    coll.objects.link(group)
    _shim.new_rotation_mode(group)
    k = 0
    for c in curves:
        for pts in _curve_points(c):
            path = project_polyline(mesh, pts, dvec)
            if len(path) < 2:
                continue
            path.reverse()              # Maya's result runs from the curve's end (parity 698)
            k += 1
            data = bpy.data.curves.new(f"{base}_Shape{k}", 'CURVE')
            data.dimensions = '3D'
            sp = data.splines.new('POLY')
            sp.points.add(len(path) - 1)
            for p, q in zip(sp.points, path):
                p.co = (q[0], q[1], q[2], 1.0)
            ob = bpy.data.objects.new(f"{base}_{k}", data)
            coll.objects.link(ob)
            _shim.new_rotation_mode(ob)
            ob.parent = group
            if data.name != f"{base}_Shape{k}":
                data.name = f"{base}_Shape{k}"
    if not k:
        bpy.data.objects.remove(group)
        raise RuntimeError("polyProjectCurve: the curve doesn't project onto the mesh")
    node = None
    if ch:
        taken = {o.get(_PROJECT_NODE) for o in bpy.data.objects}
        i = 1
        while f"polyProjectCurve{i}" in taken:
            i += 1
        node = group[_PROJECT_NODE] = f"polyProjectCurve{i}"
    _shim._select_only([group])
    return [group.name] + ([node] if node else [])


# --- Offset Edge Loop --------------------------------------------------------------------------------------------

def polyDuplicateEdge(*args, **kwargs):
    """``polyDuplicateEdge pCylinder1.e[8:15] -of 0.5`` = Mesh Tools > Offset Edge Loop (allset.offset_edge_loop) on
    the named edges: -offset (0-1 toward each side). Returns [polyDuplicateEdgeN]."""
    f = _Flags("polyDuplicateEdge", kwargs)
    of = float(f.get("offset", "of", 0.5))
    de = _bool(f.get("deleteEdge", "de", False))
    ch = f.get("constructionHistory", "ch", True)
    for long, short in (("smoothingAngle", "sma"), ("startVertexOffset", "svo"), ("endVertexOffset", "evo"),
                        ("splitType", "stp"), ("insertWithEdgeFlow", "ief"), ("adjustEdgeFlow", "aef")):
        f.get(long, short)
    _ignored(f, "polyDuplicateEdge", _CACHE)
    f.done()
    if de:
        raise RuntimeError("polyDuplicateEdge: -deleteEdge is not supported")
    return _ops2.components("polyDuplicateEdge", args, "e", lambda ob, ids: _ops2.call(
        "allset.offset_edge_loop", "polyDuplicateEdge", object=ob.name, offset=of), "polyDuplicateEdge", ch)


# --- polyInfo ----------------------------------------------------------------------------------------------------

def _info_line(word, i, ids, tail=" "):
    return f"{word} {i:6d}:" + "".join(f" {x:6d}" for x in ids) + tail + "\n"


def polyInfo(*args, **kwargs):
    """``polyInfo pCube1.f[0] -fv`` = Maya's topology report, one line per component like Maya's ("FACE      0:
    0      1      3      2 \\n"): -faceToVertex, -faceToEdge, -edgeToVertex (with Hard / Soft), -edgeToFace,
    -vertexToEdge, -vertexToFace; -nonManifoldEdges / -nonManifoldVertices / -laminaFaces list components;
    -invalidComponents / -invalidEdges / -invalidVertices give None (the kit's meshes have none)."""
    from . import cmds_select_ops as sel
    from ..operators.bevel_hardness_uvs import is_hard
    f = _Flags("polyInfo", kwargs)
    want = None
    for long, short in (("faceToVertex", "fv"), ("faceToEdge", "fe"), ("edgeToVertex", "ev"), ("edgeToFace", "ef"),
                        ("vertexToEdge", "ve"), ("vertexToFace", "vf"), ("nonManifoldEdges", "nme"),
                        ("nonManifoldVertices", "nmv"), ("laminaFaces", "lf"), ("invalidComponents", "ic"),
                        ("invalidEdges", "iel"), ("invalidVertices", "iv"), ("nonManifoldUVEdges", "nue"),
                        ("nonManifoldUVs", "nuv")):
        if _bool(f.get(long, short, False)):
            want = long
    f.done()
    if want is None:
        raise RuntimeError("polyInfo: give one query flag (-faceToVertex, -edgeToVertex ...)")
    if want.startswith("invalid") or want in ("nonManifoldUVEdges", "nonManifoldUVs"):
        return None
    kind = {"face": "f", "edge": "e", "vertex": "vtx"}.get(re.match(r"[a-z]+", want).group(0))
    found = _ops2.targets("polyInfo", args, kind) if kind else {o: None for o in _mesh_objects("polyInfo", args)}
    out = []
    for ob, ids in found.items():
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        try:
            for seq in (bm.verts, bm.edges, bm.faces):
                seq.ensure_lookup_table()
            if want in ("nonManifoldEdges", "nonManifoldVertices", "laminaFaces"):
                if want == "nonManifoldEdges":
                    k, hits = "e", [e.index for e in bm.edges if len(e.link_faces) > 2]
                elif want == "nonManifoldVertices":
                    k, hits = "vtx", [v.index for v in bm.verts if not v.is_manifold and v.link_faces]
                else:
                    seen, hits = {}, []
                    for face in bm.faces:
                        key = frozenset(v.index for v in face.verts)
                        if key in seen:
                            hits += [seen[key], face.index]
                        seen[key] = face.index
                    k, hits = "f", sorted(set(hits))
                out += sel.names_of(ob.name, k, hits, True)
                continue
            seq = {"f": bm.faces, "e": bm.edges, "vtx": bm.verts}[kind]
            for i in (range(len(seq)) if ids is None else ids):
                el = seq[i]
                if want == "faceToVertex":
                    out.append(_info_line("FACE", i, [v.index for v in el.verts]))
                elif want == "faceToEdge":
                    out.append(_info_line("FACE", i, [lp.edge.index for lp in el.loops]))
                elif want == "edgeToVertex":
                    out.append(_info_line("EDGE", i, [v.index for v in el.verts], "  Hard" if is_hard(el) else "  Soft"))
                elif want == "edgeToFace":
                    out.append(_info_line("EDGE", i, [x.index for x in el.link_faces]))
                elif want == "vertexToEdge":
                    out.append(_info_line("VERTEX", i, sorted(e.index for e in el.link_edges)))
                else:
                    out.append(_info_line("VERTEX", i, sorted(x.index for x in el.link_faces)))
        finally:
            bm.free()
    return out


__all__ = ["polySpinEdge", "polyMoveVertex", "polyMoveEdge", "polyMoveFacet", "polySlideEdge",
           "polyUVSet", "polySelectConstraint",
           "polyNormalPerVertex", "transferAttributes", "polyTransfer",
           "polyMergeEdge", "polyCut", "polyProjectCurve",
           "polyDuplicateEdge", "polyInfo"]


def _extend_shim():
    _shim.makeIdentity = _wrap_make_identity(_shim.makeIdentity)
