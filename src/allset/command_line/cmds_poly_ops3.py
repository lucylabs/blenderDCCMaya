# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: more polygon commands run through the kit's menu operators: ``pointPosition`` (a vertex's
position on the evaluated mesh), ``displaySmoothness`` (Display > Polygons smooth preview 1 / 2 / 3),
``polyEditEdgeFlow`` (Edit Mesh > Edit Edge Flow), ``polyClean`` (Mesh > Cleanup basics), ``polyRemesh`` /
``polyRetopo`` (Mesh > Remesh / Retopologize, Blender's own remeshers: counts differ from Maya's) and
``xform -q`` on components (their vertices' positions). Numbers are in Maya axes and units."""

import re

import bmesh
import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from .cmds_poly_ops import _activate, _history
from . import cmds_poly_ops2 as _ops2

_VERTEX = re.compile(r"^(.+)\.(?:vtx|pt|cv)\[(\d+)\]$")
_COMP = re.compile(r"^(.+)\.(f|vtx|e|pt)\[(\*|\d+)(?::(\d+))?\]$")
_CACHE = (("caching", "cch"), ("nodeState", "nds"))


def _evaluated_points(ob, ids, world):
    """Maya-axis positions (Maya units) of vertices ``ids`` of ``ob``'s evaluated mesh (deformers included)."""
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        out = []
        for i in ids:
            if not 0 <= i < len(me.vertices):
                raise RuntimeError(f"{ob.name}.vtx[{i}] does not exist")
            co = me.vertices[i].co
            co = ev.matrix_world @ co if world else co.copy()
            out.append([_shim._from_bu(x) for x in _shim.to_maya(co)])
        return out
    finally:
        ev.to_mesh_clear()


def pointPosition(*args, **kwargs):
    """``pointPosition pCube1.vtx[0] -w``: the vertex's position (world by default, ``-l`` local) on the evaluated
    mesh, in Maya axes and units."""
    f = _Flags("pointPosition", kwargs)
    world = f.get("world", "w", False)
    local = f.get("local", "l", False)
    f.done()
    names = list(_flatten(args))
    if not names:
        raise RuntimeError("pointPosition: give one vertex")
    m = _VERTEX.match(str(names[0]))
    if not m:
        raise RuntimeError(f"pointPosition: {names[0]} is not a single vertex")
    ob = _shim._object(m.group(1))
    if ob.type != 'MESH':
        raise RuntimeError(f"pointPosition: {ob.name} is not a polygon mesh")
    if ob.mode == 'EDIT':
        ob.update_from_editmode()
    bpy.context.view_layer.update()
    return _evaluated_points(ob, [int(m.group(2))], world or not local)[0]


_DISPLAY_IGNORED = (("divisionsU", "du"), ("divisionsV", "dv"), ("pointsWire", "pw"), ("pointsShaded", "ps"),
                    ("hull", "hl"), ("full", "f"), ("boundary", "bn"), ("simplifyU", "su"), ("simplifyV", "sv"),
                    ("renderTessellation", "rt"), ("all", "all"))


def displaySmoothness(*args, **kwargs):
    """``displaySmoothness pCube1 -po 3``: smooth mesh preview off (1) / cage + smooth (2) / smooth (3) like the
    1 / 2 / 3 keys (``allset.smooth_preview``); the NURBS tessellation flags are accepted and ignored.
    ``-q -po`` gives the first mesh's level."""
    from ..operators import display
    f = _Flags("displaySmoothness", kwargs)
    query = f.get("query", "q", False)
    level = f.get("polygonObject", "po")
    for long, short in _DISPLAY_IGNORED:
        f.get(long, short)
    f.done()
    obs = [o for o in _shim._objects(args) if o.type == 'MESH']
    if query:
        if not obs:
            return None
        ob = obs[0]
        mod = display.preview_modifier(ob, create=False)
        on = mod is not None and mod.show_viewport
        return [3 if on and not ob.get(display._WIRE_FLAG) else 2 if on else 1]
    if level is None:
        return None
    level = int(level)
    if level not in (1, 2, 3):
        raise RuntimeError("displaySmoothness: -polygonObject is 1, 2 or 3")
    for ob in obs:
        display.set_smooth_preview(ob, level)
    return None


def polyEditEdgeFlow(*args, **kwargs):
    """``polyEditEdgeFlow pCube1.e[4:7] -adp 1``: Edit Mesh > Edit Edge Flow (``allset.edge_flow``) on the edges;
    ``-adjustEdgeFlow`` = its Edge Flow. Returns [polyEditEdgeFlowN]."""
    f = _Flags("polyEditEdgeFlow", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    flow = float(f.get("adjustEdgeFlow", "adp", 1.0))
    f.get("edgeFlow", "ef")
    for long, short in _CACHE:
        f.get(long, short)
    f.done()
    return _ops2.components("polyEditEdgeFlow", args, "e",
                            lambda ob, ids: _ops2.call("allset.edge_flow", "polyEditEdgeFlow", flow=flow),
                            "polyEditEdgeFlow", ch)


def _clean(ob, edges, verts):
    """Mesh > Cleanup basics on ``ob``'s mesh: edges without faces (``edges``), vertices without edges and
    zero-length edges (``verts``). Returns the number of elements removed."""
    me = ob.data
    bm = bmesh.new()
    try:
        bm.from_mesh(me)
        n = len(bm.verts) + len(bm.edges)
        if edges:
            loose = [e for e in bm.edges if not e.link_faces]
            if loose:
                bmesh.ops.delete(bm, geom=loose, context='EDGES')
        if verts:
            short = [e for e in bm.edges if e.calc_length() < 1e-9]
            if short:
                bmesh.ops.collapse(bm, edges=short)
            lone = [v for v in bm.verts if not v.link_edges]
            if lone:
                bmesh.ops.delete(bm, geom=lone, context='VERTS')
        gone = n - len(bm.verts) - len(bm.edges)
        if gone:
            bm.to_mesh(me)
            me.update()
        return gone
    finally:
        bm.free()


def polyClean(*args, **kwargs):
    """``polyClean pPlane1 -ce 1 -cv 1``: Mesh > Cleanup basics (loose edges, lone vertices, zero-length edges);
    Maya keeps two-edge (winged) vertices of a face border, so does this. Returns [polyCleanN]."""
    from ..operators import prim_history
    f = _Flags("polyClean", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    edges = f.get("cleanEdges", "ce", True)
    verts = f.get("cleanVertices", "cv", True)
    for long, short in (("cleanPartialUVMapping", "cpm"), ("cleanUVs", "cuv"), *_CACHE):
        f.get(long, short)
    f.done()
    found = _ops2.targets("polyClean", args, "vtx", others=("e", "f"))
    if not found:
        raise RuntimeError("polyClean: no mesh given or selected")
    context = bpy.context
    out = []
    for ob in found:
        if ob.mode == 'EDIT':
            bpy.ops.object.mode_set(mode='OBJECT')
        _clean(ob, edges, verts)
        if ch and prim_history.history_on(context):
            name = prim_history.next_node_name("polyClean")
            prim_history.note_node(ob, name, "polyClean")
            out.append(name)
    _shim._select_only(list(found))
    return out


def _remesh_run(cmd, args, kwargs, flags, run, node_type):
    from ..operators import prim_history
    f = _Flags(cmd, kwargs)
    ch = f.get("constructionHistory", "ch", True)
    values = {key: f.get(long, short) for long, short, key in flags}
    for long, short in _CACHE:
        f.get(long, short)
    f.done()
    obs = [o for o in _shim._objects(args) if o.type == 'MESH']
    if not obs:
        raise RuntimeError(f"{cmd}: no polygon mesh given or selected")
    context = bpy.context
    out = []
    with _history(context, ch):
        for ob in obs:
            if ob.data.users > 1:
                raise RuntimeError(f"{cmd}: {ob.name}'s mesh is shared (an instance)")
            _activate(context, [ob])
            run(context, ob, values)
            if ch and prim_history.history_on(context):
                name = prim_history.next_node_name(node_type)
                prim_history.note_node(ob, name, node_type)
                out.append(name)
    _shim._select_only(obs)
    return out


def _remesh(context, ob, values):
    """Maya Remesh (triangles of an even size): the mesh triangulated, then every edge longer than ``maxEdgeLength``
    (Maya default 1 cm) split at its middle, the faces triangulated again, until none is longer (probes/p56: a 2 cm
    cube -> 50 points / 96 triangles, edges 1 and 0.707; a mesh whose edges are all short is only triangulated)."""
    me = ob.data
    bm = bmesh.new()
    try:
        bm.from_mesh(me)
        bmesh.ops.triangulate(bm, faces=bm.faces[:])
        limit = values.get("max_edge")
        limit = _shim._to_bu(float(limit if limit is not None else 1.0))
        for _round in range(16):
            if limit <= 0.0:
                break
            long_edges = [e for e in bm.edges if e.calc_length() > limit * (1.0 + 1e-6)]
            if not long_edges:
                break
            bmesh.ops.subdivide_edges(bm, edges=long_edges, cuts=1, use_grid_fill=True)
            bmesh.ops.triangulate(bm, faces=[fc for fc in bm.faces if len(fc.verts) > 3])
        bm.to_mesh(me)
        me.update()
    finally:
        bm.free()


def polyRemesh(*args, **kwargs):
    """``polyRemesh pCube1``: Mesh > Remesh as evenly split triangles: edges over ``maxEdgeLength``
    (default 1) split in two until none is longer (Maya's counts on cubes and planes; no point relaxation).
    Returns [polyRemeshN]."""
    flags = (("maxEdgeLength", "mel", "max_edge"), ("refineThreshold", "rft", "refine"),
             ("reduceThreshold", "rdt", "reduce"), ("smoothStrength", "smt", "smooth"),
             ("collapseThreshold", "cot", "collapse"), ("interpolationType", "ipt", "interp"),
             ("tessellateBorders", "tsb", "borders"))
    return _remesh_run("polyRemesh", args, kwargs, flags, _remesh, "polyRemesh")


def _retopo(context, ob, values):
    target = int(values.get("faces") or 1000)
    with context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
        r = bpy.ops.object.quadriflow_remesh(target_faces=max(4, target), use_preserve_boundary=True,
                                             use_mesh_symmetry=False, mode='FACES')
    if 'FINISHED' not in r:
        raise RuntimeError("polyRetopo: Blender's QuadriFlow remesher did not run")


def polyRetopo(*args, **kwargs):
    """``polyRetopo pSphere1 -targetFaceCount 200``: Mesh > Retopologize through Blender's QuadriFlow remesher
    (quads near the target count; not Maya's algorithm). Returns [polyRetopoN]."""
    flags = (("targetFaceCount", "tfc", "faces"), ("featureTags", "ftg", "tags"),
             ("preprocessMesh", "ppm", "pre"), ("symmetry", "sym", "sym"), ("topologyRegularity", "trg", "reg"),
             ("faceUniformity", "fu", "uni"), ("anisotropy", "ani", "ani"), ("featureTagsWeights", "ftw", "w"),
             ("hardEdgeWeight", "hew", "hew"), ("replaceOriginal", "rpo", "rpo"))
    return _remesh_run("polyRetopo", args, kwargs, flags, _retopo, "polyRetopo")


# --- xform -q on components ----------------------------------------------------------------------------------

def _component_vertices(name):
    """(object, [vertex ids]) of a component name (``pCube1.f[2]``, ``.e[0:3]``, ``.vtx[*]``), Maya's order:
    a face's vertices in corner order, an edge's two ends; None for an object name."""
    m = _COMP.match(str(name))
    if m is None:
        return None
    ob = _shim._object(m.group(1))
    if ob.type != 'MESH':
        raise RuntimeError(f"xform: {ob.name} is not a polygon mesh")
    me = ob.data
    kind = {"pt": "vtx"}.get(m.group(2), m.group(2))
    seq = me.vertices if kind == "vtx" else me.edges if kind == "e" else me.polygons
    ids = range(len(seq)) if m.group(3) == "*" else range(
        int(m.group(3)), (int(m.group(4)) if m.group(4) is not None else int(m.group(3))) + 1)
    out = []
    for i in ids:
        if not 0 <= i < len(seq):
            raise RuntimeError(f"xform: {name} does not exist")
        out += [i] if kind == "vtx" else list(seq[i].vertices)
    return ob, out


def _wrap_xform(xform):
    def wrapped(*args, **kwargs):
        names = list(_flatten(args))
        query = kwargs.get("query", kwargs.get("q", False))
        comps = [_component_vertices(n) for n in names] if names and query else []
        if not comps or any(c is None for c in comps):
            return xform(*args, **kwargs)
        f = _Flags("xform", dict(kwargs))
        f.get("query", "q")
        t = f.get("translation", "t", False)
        ws = f.get("worldSpace", "ws", False)
        f.get("objectSpace", "os", False)
        f.get("absolute", "a", False)
        bb = f.get("boundingBox", "bb", False)
        f.done()
        bpy.context.view_layer.update()
        pts = []
        for ob, ids in comps:
            if ob.mode == 'EDIT':
                ob.update_from_editmode()
            pts += _evaluated_points(ob, ids, ws)
        if bb:
            return [min(p[i] for p in pts) for i in range(3)] + [max(p[i] for p in pts) for i in range(3)]
        if not t:
            raise RuntimeError("xform -query on components needs -translation or -boundingBox")
        return [x for p in pts for x in p]
    wrapped.__name__ = xform.__name__
    wrapped.__doc__ = xform.__doc__
    return wrapped


def _extend_shim():
    _shim.xform = _wrap_xform(_shim.xform)


__all__ = ["pointPosition", "displaySmoothness", "polyEditEdgeFlow", "polyClean", "polyRemesh", "polyRetopo"]
