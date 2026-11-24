# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: polygon editing commands run through the kit's menu operators, so a script gives what the
menu item gives (the same geometry and history node): ``polyBevel3`` / ``polyBevel`` (Edit Mesh > Bevel,
``allset.bevel``), ``polySmooth`` (Mesh > Smooth, ``allset.smooth``), ``polyUnite`` (Mesh > Combine,
``mesh_maya.combine``), ``polyAutoProjection`` (UV > Automatic, ``allset.uv_automatic``) and
``polyPlanarProjection`` (UV > Planar, ``allset.uv_planar``).

Components are named like Maya (``pCube1.e[1]``, ``pCube1.f[0:5]``, ``pCube1.e[*]``); a bare mesh name means all of
its components; no names = the selection (edit-mode components, or whole selected meshes). Each command returns the
history node names it made (Maya: one per mesh), ``-ch 0`` runs with Construction History off (no node).
Flags the kit's operator has no setting for are accepted at Maya's defaults and refused otherwise."""

import re
from contextlib import contextmanager

import bmesh
import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_COMP = re.compile(r"^(.+)\.(f|vtx|e|map)\[(\*|\d+)(?::(\d+))?\]$")
_MODE = {"e": (False, True, False), "f": (False, False, True), "vtx": (True, False, False)}


def _targets(cmd, args, kind):
    """{object: [ids] or None (= every one)} of ``kind`` ("e" / "f") components named in ``args``, in order."""
    names = list(_flatten(args))
    out = {}
    if not names:
        for ob in _shim._selection():
            if ob.type != 'MESH':
                continue
            if ob.mode == 'EDIT':
                ob.update_from_editmode()
                seq = ob.data.edges if kind == "e" else ob.data.polygons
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
        if m.group(2) != kind:
            raise RuntimeError(f"{cmd}: {n} is not {'an edge' if kind == 'e' else 'a face'}")
        if m.group(3) == "*":
            out[ob] = None
            continue
        a = int(m.group(3))
        b = int(m.group(4)) if m.group(4) is not None else a
        if ob in out and out[ob] is None:
            continue
        out.setdefault(ob, []).extend(range(a, b + 1))
    return out


def _all(ob, kind, ids):
    if ids is None:
        return True
    n = len(ob.data.edges if kind == "e" else ob.data.polygons)
    return sorted(set(ids)) == list(range(n))


def _object_mode(context):
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _activate(context, obs):
    _object_mode(context)
    vl = context.view_layer
    for o in vl.objects:
        if o.select_get() and o not in obs:
            o.select_set(False)
    for o in obs:
        o.select_set(True)
    vl.objects.active = obs[0]


@contextmanager
def _edit(context, ob, kind, ids):
    """Edit mode on ``ob`` alone with exactly these components selected (``ids`` None = all); object mode after."""
    _activate(context, [ob])
    bpy.ops.object.mode_set(mode='EDIT')
    context.tool_settings.mesh_select_mode = _MODE[kind]
    try:
        bm = bmesh.from_edit_mesh(ob.data)
        for el in (*bm.verts, *bm.edges, *bm.faces):
            el.select = False
        seq = bm.edges if kind == "e" else bm.faces
        seq.ensure_lookup_table()
        for i in (range(len(seq)) if ids is None else sorted(set(ids))):
            if not 0 <= i < len(seq):
                raise RuntimeError(f"{ob.name}.{kind}[{i}] does not exist")
            seq[i].select = True
        bm.select_flush_mode()
        bmesh.update_edit_mesh(ob.data)
        yield
    finally:
        bpy.ops.object.mode_set(mode='OBJECT')


@contextmanager
def _history(context, ch):
    """``-ch 0``: Construction History off while the operator runs (the Status Line toggle)."""
    wm = context.window_manager
    old = getattr(wm, "allset_construction_history", True)
    if not ch and hasattr(wm, "allset_construction_history"):
        wm.allset_construction_history = False
    try:
        yield
    finally:
        if hasattr(wm, "allset_construction_history"):
            wm.allset_construction_history = old


def _node_after(ob, before):
    """The kit history node the last operator left on ``ob`` (None if it made none)."""
    from ..operators import extrude
    rec = extrude.RECORDS.get(ob.name)
    if rec is None or rec is before or rec.pre is None:
        return None
    return rec.name


def _run(op, label):
    r = op()
    if r != {'FINISHED'}:
        raise RuntimeError(f"{label}: the kit's operator did not run ({', '.join(sorted(r))})")


def _ignored(f, cmd, specs):
    """Flags the kit has no setting for: accepted at Maya's default (``None`` = any value), refused otherwise."""
    for long, short, default in specs:
        v = f.get(long, short)
        if v is not None and default is not None and v != default and not (
                isinstance(default, float) and isinstance(v, (int, float)) and abs(v - default) < 1e-9):
            raise RuntimeError(f"{cmd}: -{long} {v} is not supported (the kit uses {default})")


# --- polyBevel3 / polyBevel -----------------------------------------------------------------------------------

# Maya flag -> (short, allset.bevel property, polyBevel3 command default)
_BEVEL = (("fraction", "f", "fraction", 0.2), ("offsetAsFraction", "oaf", "offset_as_fraction", False),
          ("offset", "o", "offset", 0.2), ("segments", "sg", "segments", 1), ("depth", "d", "depth", 1.0),
          ("chamfer", "c", "chamfer", True), ("worldSpace", "ws", "world_space", False),
          ("smoothingAngle", "sa", "smoothing_angle", 30.0))
_BEVEL_IGNORED = (("autoFit", "af", None), ("mitering", "m", None), ("miterAlong", "ma", None),
                  ("subdivideNgons", "sn", None), ("mergeVertices", "mv", None),
                  ("mergeVertexTolerance", "mvt", None), ("miteringAngle", "mia", None),
                  ("angleTolerance", "at", None), ("fillNgons", "fn", None), ("roundness", "r", None),
                  ("uvAssignment", "ua", None), ("forceParallel", "fp", None), ("caching", "cch", None),
                  ("nodeState", "nds", None))


def _bevel(cmd, args, kwargs):
    f = _Flags(cmd, kwargs)
    props = {}
    given_sa = "smoothingAngle" in kwargs or "sa" in kwargs
    for long, short, prop, default in _BEVEL:
        v = f.get(long, short)
        props[prop] = default if v is None else v
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, cmd, _BEVEL_IGNORED)
    f.done()
    for prop in ("fraction", "offset", "depth", "smoothing_angle"):
        props[prop] = float(props[prop])
    props["segments"] = int(props["segments"])
    for prop in ("offset_as_fraction", "chamfer", "world_space"):
        props[prop] = bool(props[prop])
    from ..operators import extrude
    context = bpy.context
    out = []
    targets = _targets(cmd, args, "e")
    if not targets:
        raise RuntimeError(f"{cmd}: no edges given or selected")
    with _history(context, ch):
        for ob, ids in targets.items():
            before = extrude.RECORDS.get(ob.name)
            run = dict(props)
            if not given_sa and _all_hard(ob):
                # Maya's polyBevel3 command on a mesh with every edge hard (polyCube) leaves every new edge hard,
                # also strip edges under 30 degrees (golden 303_io_bevel_uv: -sg 2, 22.5 degree edges hard)
                run["smoothing_angle"] = 0.0
            with _edit(context, ob, "e", ids):
                _run(lambda: bpy.ops.allset.bevel(**run), cmd)
            node = _node_after(ob, before)
            if node is not None:
                out.append(node)
    _shim._select_only(list(targets))
    return out


def _all_hard(ob):
    """Every edge of ``ob``'s mesh is hard (sharp, or next to a flat-shaded face)."""
    me = ob.data
    flat = {i for i, p in enumerate(me.polygons) if not p.use_smooth}
    if len(flat) == len(me.polygons):
        return True
    by_edge = {}
    for p in me.polygons:
        for k in p.edge_keys:
            by_edge.setdefault(k, []).append(p.index)
    return all(e.use_edge_sharp or any(i in flat for i in by_edge.get(e.key, ())) for e in me.edges)


def polyBevel3(*args, **kwargs):
    """``polyBevel3 pCube1.e[1] -f 0.5 -oaf 1 -sg 1``: Edit Mesh > Bevel on the edges; returns [polyBevelN]."""
    return _bevel("polyBevel3", args, kwargs)


def polyBevel(*args, **kwargs):
    """``polyBevel`` (Maya's older bevel command): the same bevel as ``polyBevel3``."""
    return _bevel("polyBevel", args, kwargs)


# --- polySmooth -----------------------------------------------------------------------------------------------

_SMOOTH_IGNORED = (("keepBorder", "kb", None),
                   ("keepSelectionBorder", "ksb", None),
                   ("keepMapBorders", "kmb", None), ("keepTessellation", "kt", None), ("smoothUVs", "suv", None),
                   ("propagateEdgeHardness", "peh", None), ("subdivisionType", "sdt", None),
                   ("osdVertBoundary", "ovb", None), ("osdFvarBoundary", "ofb", None),
                   ("osdFvarPropagateCorners", "ofc", None), ("osdSmoothTriangles", "ost", None),
                   ("osdCreaseMethod", "ocr", None), ("osdIndependentUVChannels", "oiu", None),
                   ("pushStrength", "ps", None), ("roundness", "ro", None), ("degree", "deg", None),
                   ("divisionsPerEdge", "dpe", None),
                   ("caching", "cch", None), ("nodeState", "nds", None))


def polySmooth(*args, **kwargs):
    """``polySmooth pCube1 -dv 1`` = Mesh > Smooth (the kit's Catmull-Clark) on whole meshes or the named faces:
    -divisions levels (-method 1 linear: -subdivisionLevels levels), -continuity 0-1, -keepHardEdge; returns
    [polySmoothFaceN]."""
    from ..operators import extrude
    f = _Flags("polySmooth", kwargs)
    dv = int(f.get("divisions", "dv", 1))
    mth = int(f.get("method", "mth", 0))
    sl = f.get("subdivisionLevels", "sl")
    if mth == 1:
        dv = int(sl) if sl is not None else 1      # Maya: the linear method subdivides -sl levels
    c = float(f.get("continuity", "c", 1.0))
    khe = bool(f.get("keepHardEdge", "khe", False))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polySmooth", _SMOOTH_IGNORED)
    f.done()
    context = bpy.context
    targets = _targets("polySmooth", args, "f")
    if not targets:
        raise RuntimeError("polySmooth: no mesh or faces given or selected")
    out = []
    with _history(context, ch):
        for ob, ids in targets.items():
            before = extrude.RECORDS.get(ob.name)
            if _all(ob, "f", ids):
                _activate(context, [ob])
                _run(lambda: bpy.ops.allset.smooth(divisions=dv, continuity=c, method=1 if mth == 1 else 0, keep_hard=khe), "polySmooth")
            else:
                with _edit(context, ob, "f", ids):
                    _run(lambda: bpy.ops.allset.smooth(divisions=dv, continuity=c, method=1 if mth == 1 else 0, keep_hard=khe), "polySmooth")
            node = _node_after(ob, before)
            if node is not None:
                out.append(node)
    _shim._select_only(list(targets))
    return out


# --- polyTriangulate / polyReduce ----------------------------------------------------------------------------

def _history_after(ob, before):
    """The node a kit operator left on ``ob``: its own record, else the newest noted / modifier node (INPUTS)."""
    node = _node_after(ob, before)
    if node is not None:
        return node
    from ..marking import rmb_nodes
    nodes = rmb_nodes.input_nodes(ob)
    return nodes[0][0] if nodes else None


def _whole_or_faces(cmd, args, run, ch):
    from ..operators import extrude
    context = bpy.context
    targets = _targets(cmd, args, "f")
    if not targets:
        raise RuntimeError(f"{cmd}: no mesh or faces given or selected")
    out = []
    with _history(context, ch):
        for ob, ids in targets.items():
            before = extrude.RECORDS.get(ob.name)
            if _all(ob, "f", ids):
                _activate(context, [ob])
                _run(run, cmd)
            else:
                with _edit(context, ob, "f", ids):
                    _run(run, cmd)
            node = _history_after(ob, before)
            if node is not None:
                out.append(node)
    _shim._select_only(list(targets))
    return out


def polyTriangulate(*args, **kwargs):
    """``polyTriangulate pCube1`` = Mesh > Triangulate (``allset.triangulate``); returns [polyTriangulateN]."""
    f = _Flags("polyTriangulate", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyTriangulate", (("caching", "cch", None), ("nodeState", "nds", None)))
    f.done()
    return _whole_or_faces("polyTriangulate", args, lambda: bpy.ops.allset.triangulate(), ch)


def polyReduce(*args, **kwargs):
    """``polyReduce pSphere1 -p 50`` = Mesh > Reduce (``allset.reduce``, by percentage); returns [polyReduceN]."""
    f = _Flags("polyReduce", kwargs)
    pct = f.get("percentage", "p")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyReduce", (("version", "ver", None), ("termination", "trm", 0), ("caching", "cch", None),
                               ("nodeState", "nds", None), ("keepBorder", "kb", None),
                               ("keepMapBorder", "kmb", None), ("keepHardEdge", "khe", None),
                               ("keepQuadsWeight", "kqw", None), ("symmetryPlaneX", "sx", None),
                               ("symmetryPlaneY", "sy", None), ("symmetryPlaneZ", "sz", None),
                               ("symmetryPlaneW", "sw", None), ("preserveTopology", "top", None),
                               ("triangulate", "t", None), ("cachingReduce", "cr", None)))
    f.done()
    props = {} if pct is None else {"percentage": float(pct)}
    return _whole_or_faces("polyReduce", args, lambda: bpy.ops.allset.reduce(**props), ch)


# --- polyUnite ------------------------------------------------------------------------------------------------

_UNITE_SRC = "~unite_src"


def _separate_uv_sets(obs):
    """polyUnite -mergeUVSets 0: each input after the first gets its UV sets renamed (``map1`` -> ``map11``,
    ``map12`` ...) and its faces tagged, so the joined mesh keeps one set per input. Returns {set name: input
    index} for every set."""
    sets = {}
    for i, ob in enumerate(obs):
        if ob.data.users > 1:
            ob.data = ob.data.copy()
        me = ob.data
        if i:
            for uv in me.uv_layers:
                uv.name = f"{uv.name}{i}"
        att = me.attributes.get(_UNITE_SRC) or me.attributes.new(_UNITE_SRC, 'INT', 'FACE')
        att.data.foreach_set("value", [i] * len(me.polygons))
        for uv in me.uv_layers:
            sets[uv.name] = i
    return sets


def _split_uv_sets(ob, sets):
    """After the join: a face has UVs only in its own input's sets (Maya: no UVs in the others)."""
    from ..operators import mesh_maya, uv_modify
    me = ob.data
    for o in [ob] + mesh_maya.history_inputs(ob):          # the kept inputs get their own names back
        att = o.data.attributes.get(_UNITE_SRC)
        if att is None:
            continue
        if o is not ob:
            idx = att.data[0].value if len(att.data) else 0
            if idx:
                for uv in o.data.uv_layers:
                    if uv.name.endswith(str(idx)):
                        uv.name = uv.name[:-len(str(idx))]
            o.data.attributes.remove(att)
    bm = bmesh.new()
    bm.from_mesh(me)
    src = bm.faces.layers.int.get(_UNITE_SRC)
    if src is not None:
        for name, i in sets.items():
            uv = bm.loops.layers.uv.get(name)
            if uv is None:
                continue
            other = [f for f in bm.faces if f[src] != i]
            for f in other:
                for lp in f.loops:
                    lp[uv].uv = (0.0, 0.0)
            if other:
                uv_modify.mark_unmapped(bm, uv, other)
                src = bm.faces.layers.int.get(_UNITE_SRC)      # a new layer invalidates the old reference
        bm.faces.layers.int.remove(bm.faces.layers.int.get(_UNITE_SRC))
    bm.to_mesh(me)
    bm.free()
    me.update()


def polyUnite(*args, **kwargs):
    """``polyUnite pCube1 pCube2`` = Mesh > Combine: one new mesh ``polySurfaceN`` with the first object's vertices
    first, its pivot at the world origin (``-cp`` the bounding-box centre, ``-op`` the last object's pivot, Maya's
    Pivot Location Last Object; ``-muv 0`` keeps each input's UVs in a set of its own: map1, map11 ...);
    selected. Returns [polySurfaceN, polyUniteN] (``-ch 0``: [polySurfaceN]). The kit joins the meshes (the old
    transforms go, as after Maya's Delete History); polyUniteN is listed by ``listHistory`` / ``nodeType`` until
    ``delete -ch``."""
    from ..operators import mesh_maya, pivot, prim_history
    from .cmds_nodes import HISTORY_PROP, _all_names, _extrusion_nodes, unique_node_name
    f = _Flags("polyUnite", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    name = f.get("name", "n")
    cp = f.get("centerPivot", "cp", False)
    op = f.get("objectPivot", "op", False)
    merge_uvs = int(f.get("mergeUVSets", "muv", 1))
    f.done()
    obs = [_shim._object(n) for n in _flatten(args)] or _shim._selection()
    seen = []
    for ob in obs:
        if ob.type != 'MESH':
            raise RuntimeError(f"polyUnite: {ob.name} is not a polygon mesh")
        if ob not in seen:
            seen.append(ob)
    if len(seen) < 2:
        raise RuntimeError("polyUnite: needs at least two polygon meshes")
    context = bpy.context
    _shim._view_layer()
    last_pivot = seen[-1].matrix_world.translation.copy()
    _activate(context, seen)         # the first one active: Blender's join keeps its vertices first
    node = None
    if ch and prim_history.history_on(context):
        taken = _all_names() | {n for o in bpy.data.objects if o.type == 'MESH' for n, _t, _v in _extrusion_nodes(o)}
        node = unique_node_name("polyUnite1", taken)
    sets = _separate_uv_sets(seen) if merge_uvs == 0 else None
    ob = mesh_maya.combine(context, seen, node)
    if sets:
        _split_uv_sets(ob, sets)
    context.view_layer.update()
    if op:
        pivot.match_pivot(ob, last_pivot)
    elif not cp:
        pivot.reset_pivot(ob, orientation=False)
    mesh_maya._maya_rename(ob, "polySurface")
    if name:
        _shim.set_name(ob, str(name))
    out = [ob.name]
    if node is not None:
        ob.data[HISTORY_PROP] = [{"name": node, "type": "polyUnite", "values": {}}]
        out.append(node)
    _shim._view_layer()
    _shim._select_only([ob])
    return out


# --- UV projections -------------------------------------------------------------------------------------------

def _project(cmd, args, run):
    from ..operators import extrude
    context = bpy.context
    targets = _targets(cmd, args, "f")
    if not targets:
        raise RuntimeError(f"{cmd}: no mesh or faces given or selected")
    out = []
    for ob, ids in targets.items():
        before = extrude.RECORDS.get(ob.name)
        if _all(ob, "f", ids):
            # every face: the menu item on the object in object mode, so its node stays after the run
            _activate(context, [ob])
            _run(run, cmd)
        else:
            with _edit(context, ob, "f", ids):
                _run(run, cmd)
        node = _node_after(ob, before)
        if node is not None:
            out.append(node)
    _shim._select_only(list(targets))
    return out


_AUTO_IGNORED = (("layoutMethod", "lm", 0), ("projectBothDirections", "pb", False),
                 ("insertBeforeDeformers", "ibd", None),
                 ("createNewMap", "cm", False), ("layout", "l", 2), ("scaleMode", "sc", 1), ("worldSpace", "ws", None),
                 ("uvSetName", "uvs", None), ("caching", "cch", None), ("nodeState", "nds", None))


def polyAutoProjection(*args, **kwargs):
    """``polyAutoProjection pCube1.f[0:5] -p 6 -ps 0.2`` = UV > Automatic (the command's -ps default is 0; the menu
    passes its own); returns [polyAutoProjN]."""
    from ..operators.uv_projection import PLANE_COUNTS
    f = _Flags("polyAutoProjection", kwargs)
    planes = int(f.get("planes", "p", 6))
    ps = float(f.get("percentageSpace", "ps", 0.0))
    optimize = f.get("optimize", "o", 1)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyAutoProjection", _AUTO_IGNORED)
    f.done()
    if planes not in PLANE_COUNTS:
        counts = ", ".join(map(str, PLANE_COUNTS))
        raise RuntimeError(f"polyAutoProjection: -planes {planes} is not supported ({counts})")

    def run():
        r = bpy.ops.allset.uv_automatic(planes=str(planes), spacing=ps)
        if r == {'FINISHED'} and int(optimize) != 1:
            bpy.ops.allset.uv_automatic_edit(planes=planes, optimize=float(optimize), percentage_space=ps)
        return r
    with _history(bpy.context, ch):
        return _project("polyAutoProjection", args, run)


_PLANAR_IGNORED = (("insertBeforeDeformers", "ibd", None), ("keepImageRatio", "kir", False),
                   ("createNewMap", "cm", False), ("uvSetName", "uvs", None), ("caching", "cch", None),
                   ("projectionHorizontalSweep", "phs", None),     # cylindrical only: no effect on a plane
                   ("nodeState", "nds", None))
_MAP_DIRECTION = {"x": 'X', "y": 'Y', "z": 'Z', "p": 'NORMAL', "c": 'NORMAL'}


def polyPlanarProjection(*args, **kwargs):
    """``polyPlanarProjection pCube1.f[0:5] -md y`` = UV > Planar along the Channel Box's X / Y / Z (``-md p`` / ``c``:
    the faces' own plane), fit to the bounding box; returns [polyPlanarProjN]."""
    f = _Flags("polyPlanarProjection", kwargs)
    md = str(f.get("mapDirection", "md", "z")).lower()      # no -md: Maya 2027 projects along Z (u = x, v = y)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyPlanarProjection", _PLANAR_IGNORED)
    f.done()
    if md not in _MAP_DIRECTION:
        raise RuntimeError(f"polyPlanarProjection: -mapDirection {md} is not supported (x, y, z, p, c)")
    axis = _MAP_DIRECTION[md]
    with _history(bpy.context, ch):
        return _project("polyPlanarProjection", args, lambda: bpy.ops.allset.uv_planar(axis=axis))


__all__ = ["polyBevel3", "polyBevel", "polySmooth", "polyTriangulate", "polyReduce", "polyUnite", "polyAutoProjection",
           "polyPlanarProjection"]
