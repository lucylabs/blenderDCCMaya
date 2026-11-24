# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 6 (mesh / Edit Mesh / Mesh Display commands):

- polyAverageVertex = Edit Mesh > Average Vertices (allset.average_vertices, -iterations); returns
  [polyAverageVertexN].
- polySetToFaceNormal = Mesh Display > Set to Face (allset.set_to_face_normal, -setUserNormal); Maya's node is a
  polySoftEdgeN. polyAverageNormal = Mesh Display > Average (allset.average_normals, -distance); node
  polyNormalPerVertexN.
- polyMergeVertex -mergeToComponents (Mesh Tools > Target Weld): the vertices merge onto the named component (its
  centre) instead of their own centre; everything else goes on to the kit's polyMergeVertex.
- Runtime commands on the selection: MergeToCenter (Edit Mesh > Merge to Center: the vertices move to their centre,
  polyTweakN, then merge, polyMergeVertN; the merged vertex stays selected), DetachComponent (Edit Mesh > Detach:
  vertices split per face, polySplitVertN, the new vertices selected with the old one; edges split open,
  polySplitEdgeN), ChamferVertex (Edit Mesh > Chamfer Vertices, width 0.25 of each edge: every selected vertex
  becomes a face; Maya's point / edge / face numbering; polyChamferN then deleteComponentN), ConformPolygon (Mesh >
  Conform: the selected meshes' vertices go to the nearest point of the live surface; with no live surface Maya
  only warns and nothing changes).
- Deform runtime commands: Solidify (the meshes and solidifyN selected), CreateTextureDeformer (textureDeformerN with
  its textureDeformerHandleN; the node selected).
- polyClipboard = Mesh > Clipboard Actions (-copy / -paste / -clear with -uvCoordinates / -shader; pasted UVs
  make a polyTweakUVN).
- OffsetEdgeLoopTool = Mesh Tools > Offset Edge Loop: the tool becomes active (nothing changes until a drag).
- symmetricModelling = the Status Line's Symmetry (operators/symmetry.py, one scene-wide state like Maya's):
  -symmetry, -about object / world / topo, -axis x / y / z; -q of each.

Loaded by cmds_shim.py (``__all__`` are new commands, ``_extend_shim`` keeps the commands it wraps)."""

import json

import bmesh
import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from . import cmds_poly_ops2 as _ops2
from .cmds_shim import _Flags, _flatten
from .cmds_poly_ops import _activate, _ignored

_BASE = {}
_CACHE = _ops2._CACHE
CHAMFER_WIDTH = 0.25        # Maya's Chamfer Vertices default width (fraction of each edge)


def _warn(text):
    print(f"# Warning: {text}")


# --- Average Vertices / Set to Face / Average normals ---------------------------------------------------------------

def polyAverageVertex(*args, **kwargs):
    """``polyAverageVertex pCube1.vtx[*] -i 10`` = Edit Mesh > Average Vertices; returns [polyAverageVertexN]."""
    f = _Flags("polyAverageVertex", kwargs)
    iterations = int(f.get("iterations", "i", 10))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyAverageVertex", _CACHE)
    f.done()
    out = _ops2.components("polyAverageVertex", args, "vtx", lambda ob, ids: _ops2.call(
        "allset.average_vertices", "polyAverageVertex", iterations=iterations), "polyAverageVertex", ch)
    names = [str(n) for n in _flatten(args)]
    if names:
        # Maya: the mesh and the vertices end up selected
        _shim.select([n.split(".")[0] for n in names if "." in n][:1] + names, replace=True)
    return out


def _whole(cmd, args, op, node_type, ch, **props):
    """Run ``op`` on every face of the named (or selected) meshes; returns [node per mesh]."""
    return _ops2.components(cmd, args, "f", lambda ob, ids: _ops2.call(op, cmd, **props), node_type, ch)


def polySetToFaceNormal(*args, **kwargs):
    """``polySetToFaceNormal pSphere1`` = Mesh Display > Set to Face (``-setUserNormal``: locked); returns
    [polySoftEdgeN] (Maya's node)."""
    f = _Flags("polySetToFaceNormal", kwargs)
    user = bool(f.get("setUserNormal", "su", False))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polySetToFaceNormal", _CACHE)
    f.done()
    return _whole("polySetToFaceNormal", args, "allset.set_to_face_normal", "polySoftEdge", ch, user_normal=user)


def polyAverageNormal(*args, **kwargs):
    """``polyAverageNormal pCube1 -d 0.1`` = Mesh Display > Average (vertices closer than -distance share one
    normal); returns [polyNormalPerVertexN] (Maya's node)."""
    f = _Flags("polyAverageNormal", kwargs)
    distance = float(f.get("distance", "d", 0.0))
    _ignored(f, "polyAverageNormal", (("prenormalize", "pre", None), ("postnormalize", "pos", None),
                                      ("allowZeroNormal", "azn", None), ("replaceNormalXYZ", "rnxyz", None),
                                      ("replaceNormal", "rn", None)))
    f.done()
    names = list(_flatten(args))
    kind = "vtx" if any(".vtx[" in str(n) for n in names) else "f"
    return _ops2.components("polyAverageNormal", args, kind, lambda ob, ids: _ops2.call(
        "allset.average_normals", "polyAverageNormal", distance=distance * _unit()), "polyNormalPerVertex", True,
        others=("vtx", "e", "f"))


def _unit():
    """Blender units per Maya unit of the scene (Maya Units: 1)."""
    from ..operators import units
    return units.maya_unit(bpy.context.scene)


# --- Target Weld (polyMergeVertex -mergeToComponents) / Merge to Center ----------------------------------------------

def _component_centre(name):
    """(object, centre in mesh space) of a component name (``pPlane1.vtx[1]``)."""
    found = _ops2.targets("polyMergeVertex", [name], "vtx", others=("e", "f"))
    if len(found) != 1:
        raise RuntimeError(f"polyMergeVertex: -mergeToComponents {name}: one mesh's components")
    (ob, ids), = found.items()
    me = ob.data
    ids = range(len(me.vertices)) if ids is None else ids
    pts = [me.vertices[i].co for i in ids]
    return ob, sum(pts, Vector()) / len(pts)


def _move_selected_to(ob, point):
    bm = bmesh.from_edit_mesh(ob.data)
    for v in bm.verts:
        if v.select:
            v.co = point
    bmesh.update_edit_mesh(ob.data)


def polyMergeVertex(*args, **kwargs):
    """``polyMergeVertex ... -mergeToComponents pPlane1.vtx[1]`` = Mesh Tools > Target Weld: the vertices merge onto
    the target's centre; returns [polyMergeVertN]. Without -mergeToComponents: the kit's polyMergeVertex."""
    target = kwargs.pop("mergeToComponents", kwargs.pop("mtc", None))
    if not target:
        return _BASE["polyMergeVertex"](*args, **kwargs)
    f = _Flags("polyMergeVertex", kwargs)
    d = float(f.get("distance", "d", 0.0))
    am = _ops2._bool(f.get("alwaysMergeTwoVertices", "am", False))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMergeVertex", (("texture", "tx", None), ("worldSpace", "ws", None), *_CACHE))
    f.done()
    tob, centre = _component_centre(str(target))

    def run(ob, ids):
        if ob is not tob:
            raise RuntimeError(f"polyMergeVertex: -mergeToComponents {target} is on another mesh")
        _move_selected_to(ob, centre)
        _ops2.call("allset.merge", "polyMergeVertex", threshold=max(d, 1e-5), always_two=am)
    return _ops2.components("polyMergeVertex", args, "vtx", run, "polyMergeVert", ch, others=("e", "f"))


def _note_tweak(ob):
    from ..operators import prim_history
    if prim_history.history_on(bpy.context):
        prim_history.note_node(ob, prim_history.next_node_name("polyTweak"), "polyTweak")


def _merge_uvs(ob):
    """Maya's merge also merges the UVs: per UV island (corners of the selected vertices joined by a shared UV or a
    face edge between two of them), every corner takes the mean UV of the island's vertices."""
    bm = bmesh.from_edit_mesh(ob.data)
    sel = {v for v in bm.verts if v.select}
    for layer in bm.loops.layers.uv.values():
        loops = [lp for v in sel for lp in v.link_loops]
        up = {lp: lp for lp in loops}

        def root(x):
            while up[x] is not x:
                up[x] = up[up[x]]
                x = up[x]
            return x
        for lp in loops:
            for other in loops:
                if other is lp or root(other) is root(lp):
                    continue
                same_vertex = other.vert is lp.vert and (other[layer].uv - lp[layer].uv).length < 1e-6
                if same_vertex or other is lp.link_loop_next or other is lp.link_loop_prev:
                    up[root(other)] = root(lp)
        groups = {}
        for lp in loops:
            groups.setdefault(root(lp), []).append(lp)
        for members in groups.values():
            per_vertex = {}
            for lp in members:
                per_vertex.setdefault(lp.vert, []).append(Vector(lp[layer].uv))
            means = [sum(uvs, Vector((0.0, 0.0))) / len(uvs) for uvs in per_vertex.values()]
            mean = sum(means, Vector((0.0, 0.0))) / len(means)
            for lp in members:
                lp[layer].uv = mean
    bmesh.update_edit_mesh(ob.data)


def _keep_edge_order(ob, old_edges, old_to_new):
    """Maya keeps the edges in their order through a merge (an edge whose ends merged goes, a doubled one is kept
    once); Blender rebuilds the merged vertices' edges at the end: sort them back."""
    rank = {}
    for a, b in old_edges:
        key = frozenset((old_to_new[a], old_to_new[b]))
        if len(key) == 2 and key not in rank:
            rank[key] = len(rank)
    me = ob.data
    bm = bmesh.new()
    try:
        bm.from_mesh(me)
        bm.edges.sort(key=lambda e: rank.get(frozenset(v.index for v in e.verts), len(rank) + e.index))
        bm.to_mesh(me)
    finally:
        bm.free()
    me.update()


def MergeToCenter(*args, **kwargs):
    """Edit Mesh > Merge to Center on the selected vertices (edges / faces: their vertices): they move to their
    centre (polyTweakN) and merge with their UVs (polyMergeVertN); the merged vertex is selected."""
    if args or kwargs:
        raise TypeError("MergeToCenter takes no arguments")
    found = _ops2.targets("MergeToCenter", [], "vtx")
    if not found:
        raise RuntimeError("MergeToCenter: no vertices selected")
    context = bpy.context
    picks = []
    for ob, ids in found.items():
        me = ob.data
        ids = sorted(range(len(me.vertices)) if ids is None else ids)
        centre = sum((me.vertices[i].co for i in ids), Vector()) / len(ids)
        old_edges = [tuple(e.vertices) for e in me.edges]
        merged = set(ids)
        old_to_new, n = {}, 0
        for i in range(len(me.vertices)):
            if i in merged and i != ids[0]:
                continue
            old_to_new[i] = n
            n += 1
        for i in ids:
            old_to_new[i] = old_to_new[ids[0]]
        before = _ops2.inputs(ob)
        _note_tweak(ob)
        with _ops2.edit(context, ob, "vtx", ids):
            _move_selected_to(ob, centre)
            _merge_uvs(ob)
            _ops2.call("allset.noted", "MergeToCenter", op="mesh.merge", node="polyMergeVert",
                       props=json.dumps({"type": 'CENTER', "uvs": False}))
        _ops2.finish(context, ob, before, "polyMergeVert")
        if len(ob.data.vertices) == n:
            _keep_edge_order(ob, old_edges, old_to_new)
        picks.append(f"{ob.name}.vtx[{old_to_new[ids[0]]}]")
    if picks:
        _shim.select(picks, replace=True)


# --- Detach ----------------------------------------------------------------------------------------------------------

def DetachComponent(*args, **kwargs):
    """Edit Mesh > Detach on the selection: vertices (polySplitVertN; the new vertices are selected with the old
    ones), edges (polySplitEdgeN) or faces (the kit's Detach)."""
    if args or kwargs:
        raise TypeError("DetachComponent takes no arguments")
    context = bpy.context
    mode = tuple(context.tool_settings.mesh_select_mode)
    kind = "vtx" if mode[0] else "e" if mode[1] else "f"
    found = _ops2.targets("DetachComponent", [], kind)
    if not found:
        _warn("No vertices or edges selected to detach.")
        return
    node_type = {"vtx": "polySplitVert", "e": "polySplitEdge", "f": "polyChipOff"}[kind]
    picks = []
    for ob, ids in found.items():
        n0 = len(ob.data.vertices)
        before = _ops2.inputs(ob)
        with _ops2.edit(context, ob, kind, ids):
            _ops2.call("allset.detach", "DetachComponent")
        _ops2.finish(context, ob, before, node_type)
        n1 = len(ob.data.vertices)
        if kind == "vtx":
            picks += [f"{ob.name}.vtx[{i}]" for i in sorted(ids or ())]
            if n1 > n0:
                picks.append(f"{ob.name}.vtx[{n0}:{n1 - 1}]" if n1 - 1 > n0 else f"{ob.name}.vtx[{n0}]")
        else:
            picks += [f"{ob.name}.{kind}[{i}]" for i in sorted(ids or ())]
    if picks:
        _shim.select(picks, replace=True)


# --- Chamfer Vertices ------------------------------------------------------------------------------------------------

def chamfer_vertices(me, chosen, width=CHAMFER_WIDTH):
    """Maya Chamfer Vertices on mesh ``me`` (object mode): each vertex of ``chosen`` (manifold, not on a border)
    is replaced by a face whose corners sit ``width`` along each of its edges. Numbering as Maya leaves it: the other
    points in order, then the new ones (per vertex, by edge id); faces untouched, the new faces, then the changed
    ones (the vertex replaced in place by its two new corners); edges that start elsewhere keep their place (the
    vertex replaced), edges that start at a chamfered vertex go to the end, then the new faces' edges. UVs follow
    the edges."""
    chosen = sorted(set(chosen))
    vset = set(chosen)
    verts = me.vertices
    edges = [tuple(e.vertices) for e in me.edges]
    polys = [list(p.vertices) for p in me.polygons]
    for a, b in edges:
        if a in vset and b in vset:
            raise RuntimeError("ChamferVertex: two neighbouring vertices can't both be chamfered")
    keep = [i for i in range(len(verts)) if i not in vset]
    index = {old: n for n, old in enumerate(keep)}
    pos = [Vector(verts[i].co) for i in keep]
    new_of = {}                                    # (vertex, neighbour) -> new point index
    for v in chosen:
        for a, b in edges:
            if v in (a, b):
                other = b if a == v else a
                new_of[(v, other)] = len(pos)
                pos.append(verts[v].co.lerp(verts[other].co, width))

    def pt(i):
        return index[i]

    faces, corners = [], []                         # corners: per new face corner (old polygon, old loop, toward)
    pairs = {v: [] for v in chosen}
    touched = []
    for fi, pv in enumerate(polys):
        if not vset.intersection(pv):
            faces.append([pt(i) for i in pv])
            corners.append([(fi, k, None) for k in range(len(pv))])
            continue
        touched.append(fi)
    caps = []
    for v in chosen:
        for fi in touched:
            pv = polys[fi]
            if v in pv:
                k = pv.index(v)
                prev, nxt = pv[k - 1], pv[(k + 1) % len(pv)]
                pairs[v].append((new_of[(v, prev)], new_of[(v, nxt)], fi, k))
        # the new face runs against the changed faces: from a face's first new corner to the face whose second one
        # it is
        by_second = {n: (p, fi, k) for p, n, fi, k in pairs[v]}
        start = pairs[v][0][0]
        ring, x = [], start
        while True:
            ring.append(x)
            hit = by_second.get(x)
            if hit is None:
                raise RuntimeError("ChamferVertex: only vertices inside a closed surface can be chamfered")
            x = hit[0]
            if x == start or len(ring) > len(pairs[v]):
                break
        caps.append((v, ring))
    for v, ring in caps:
        faces.append(ring)
        corner_of = {}
        for p, n, fi, k in pairs[v]:
            corner_of.setdefault(p, (fi, k, p))
            corner_of.setdefault(n, (fi, k, n))
        corners.append([corner_of[x] for x in ring])
    ordered = []
    for _v, ring in caps:
        # the changed faces follow the new face's edges from its second corner (Maya's order)
        by_pair = {(p, n): fi for p, n, fi, _k in pairs[_v]}
        n_ring = len(ring)
        for i in range(n_ring):
            fi = by_pair.get((ring[(i + 2) % n_ring], ring[(i + 1) % n_ring]))
            if fi is not None and fi not in ordered:
                ordered.append(fi)
    ordered += [fi for fi in touched if fi not in ordered]
    for fi in ordered:
        pv = polys[fi]
        face, cs = [], []
        for k, i in enumerate(pv):
            if i in vset:
                prev, nxt = pv[k - 1], pv[(k + 1) % len(pv)]
                a, b = new_of[(i, prev)], new_of[(i, nxt)]
                face += [a, b]
                cs += [(fi, k, a), (fi, k, b)]
            else:
                face.append(pt(i))
                cs.append((fi, k, None))
        faces.append(face)
        corners.append(cs)

    def remap(e):
        a, b = e
        if a in vset:
            a = new_of[(a, b)]
        else:
            a = pt(a)
        if b in vset:
            b = new_of[(b, e[0])]
        else:
            b = pt(b)
        return a, b
    out_edges = [remap(e) for e in edges if e[0] not in vset]
    out_edges += [remap(e) for e in edges if e[0] in vset]
    for _v, ring in caps:
        n = len(ring)
        out_edges += [(ring[(i + 1) % n], ring[(i + 2) % n]) for i in range(n)]

    # UVs per corner: an old corner keeps its UV, a new one lies ``width`` from the old corner toward its neighbour
    old_uv = {}
    for layer in me.uv_layers:
        old_uv[layer.name] = [Vector(d.uv) for d in layer.data]
    loop_start = [p.loop_start for p in me.polygons]
    smooth = [p.use_smooth for p in me.polygons]
    mats = [p.material_index for p in me.polygons]
    other_of = {n: o for (_v, o), n in new_of.items()}

    def corner_uv(name, fi, k, toward):
        uvs = old_uv[name]
        here = uvs[loop_start[fi] + k]
        if toward is None:
            return here
        pv = polys[fi]
        o = other_of[toward]
        j = pv.index(o) if o in pv else None
        if j is None:
            return here
        return here.lerp(uvs[loop_start[fi] + j], width)

    bm = bmesh.new()
    try:
        uv_layers = [(layer.name, bm.loops.layers.uv.new(layer.name)) for layer in me.uv_layers]
        bverts = [bm.verts.new(p) for p in pos]
        bm.verts.ensure_lookup_table()
        for a, b in out_edges:
            bm.edges.new((bverts[a], bverts[b]))
        for face, cs in zip(faces, corners):
            bf = bm.faces.new([bverts[i] for i in face])
            src = cs[0][0]
            bf.smooth = smooth[src]
            bf.material_index = mats[src]
            for loop, (fi, k, toward) in zip(bf.loops, cs):
                for name, lay in uv_layers:
                    loop[lay].uv = corner_uv(name, fi, k, toward)
        active = me.uv_layers.active.name if me.uv_layers.active is not None else None
        bm.to_mesh(me)
        if active is not None and active in me.uv_layers:
            me.uv_layers.active = me.uv_layers[active]
    finally:
        bm.free()
    me.update()


def ChamferVertex(*args, **kwargs):
    """Edit Mesh > Chamfer Vertices on the selected vertices (width 0.25, delete face off): polyChamferN and
    deleteComponentN, like Maya."""
    if args or kwargs:
        raise TypeError("ChamferVertex takes no arguments")
    found = _ops2.targets("ChamferVertex", [], "vtx")
    if not found:
        raise RuntimeError("ChamferVertex: no vertices selected")
    from ..operators import prim_history
    context = bpy.context
    nodes = []
    for ob, ids in found.items():
        me = ob.data
        ids = range(len(me.vertices)) if ids is None else ids
        _activate(context, [ob])
        if ob.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        chamfer_vertices(me, ids)
        if prim_history.history_on(context):
            for node_type, base in (("polyExtrudeVertex", "polyChamfer"), ("deleteComponent", "deleteComponent")):
                name = prim_history.next_node_name(base)
                prim_history.note_node(ob, name, node_type)
                if base == "polyChamfer":
                    nodes.append(name)
    from .cmds_nodes import select_nodes
    if nodes:
        select_nodes(nodes)                  # Maya: the polyChamfer node ends up selected
    else:
        _shim._select_only(list(found))
    return nodes


# --- Conform ---------------------------------------------------------------------------------------------------------

def ConformPolygon(*args, **kwargs):
    """Mesh > Conform: each vertex of the selected meshes moves to the nearest point of the live surface (Make Live);
    with no live surface Maya only warns."""
    if args or kwargs:
        raise TypeError("ConformPolygon takes no arguments")
    from ..operators import live
    context = bpy.context
    targets = live.objects(context.scene)
    if not targets:
        _warn("No live surface: make a mesh live (Modify > Make Live) to conform to it.")
        return
    for ob in _shim._selection():
        if ob.type != 'MESH' or ob in targets:
            continue
        mw, inv = ob.matrix_world, ob.matrix_world.inverted_safe()
        for v in ob.data.vertices:
            hit = live.nearest(context, mw @ v.co, targets)
            if hit is not None:
                v.co = inv @ hit[0]
        ob.data.update()


# --- Deform menu runtime commands -------------------------------------------------------------------------------------

def _deform_selected(cmd, create):
    """Run the kit's Deform builder ``create(context)`` on the selected meshes; returns (meshes, node)."""
    from . import cmds_deform_ops2 as _deform
    obs = [o for o in _shim._selection() if o.type == 'MESH']
    node, _pairs = _deform._make(cmd, [o.name for o in obs], create, {}, None)
    return obs, node


def Solidify(*args, **kwargs):
    """Deform > Solidify on the selected meshes (default options); the meshes and the solidifyN node end up
    selected, like Maya."""
    if args or kwargs:
        raise TypeError("Solidify takes no arguments")
    from ..operators import deformers_205a
    from .cmds_nodes import select_nodes
    obs, node = _deform_selected("Solidify", lambda c: deformers_205a.create(c, 'SOLIDIFY'))
    select_nodes([o.name for o in obs] + [node])


def CreateTextureDeformer(*args, **kwargs):
    """Deform > Texture on the selected meshes (default options): textureDeformerN and its
    textureDeformerHandleN; the node ends up selected, like Maya."""
    if args or kwargs:
        raise TypeError("CreateTextureDeformer takes no arguments")
    from ..operators import deformers
    from .cmds_nodes import select_nodes
    _obs, node = _deform_selected("CreateTextureDeformer", lambda c: deformers.create(c, 'TEXTURE'))
    select_nodes([node])


# --- Clipboard Actions -----------------------------------------------------------------------------------------------

def polyClipboard(*args, **kwargs):
    """``polyClipboard -copy -uv -sh`` / ``-paste`` / ``-clear`` = Mesh > Clipboard Actions (operators/attr_clipboard.py:
    the first selected face's UVs and shader; pasted on the selected faces or every face of the selected meshes,
    polyTweakUVN for pasted UVs). -uvCoordinates / -shader pick what is copied and pasted (-color: the kit keeps no
    colours on the clipboard)."""
    from ..operators import attr_clipboard as clip
    f = _Flags("polyClipboard", kwargs)
    do_copy = f.get("copy", "cp", False)
    do_paste = f.get("paste", "ps", False)
    do_clear = f.get("clear", "cl", False)
    uv = bool(f.get("uvCoordinates", "uv", False))
    shader = bool(f.get("shader", "sh", False))
    color = bool(f.get("color", "clr", False))
    f.done()
    if sum(bool(x) for x in (do_copy, do_paste, do_clear)) != 1:
        raise RuntimeError("polyClipboard: give one of -copy, -paste or -clear")
    if do_clear:
        clip.CLIPBOARD.clear()
        return True
    if not (uv or shader or color):
        raise RuntimeError("polyClipboard: give -uvCoordinates, -shader or -color")
    names = [str(n) for n in _flatten(args)]
    if names:
        _shim.select(names, replace=True)
    context = bpy.context
    if do_copy:
        if not clip.copy(context):
            raise RuntimeError(f"polyClipboard: {clip.NO_FACES}")
        if not uv:
            clip.CLIPBOARD["uvs"] = None
        if not shader:
            clip.CLIPBOARD["material"] = None
        return True
    if not clip.CLIPBOARD:
        _warn(clip.NO_PASTE)
        return False
    kept = dict(clip.CLIPBOARD)
    if not uv:
        clip.CLIPBOARD["uvs"] = None
    if not shader:
        clip.CLIPBOARD["material"] = None
    meshes = [o for o in _shim._selection() if o.type == 'MESH']
    before = {o.name: _ops2.inputs(o) for o in meshes}
    try:
        done = clip.paste(context)
    finally:
        clip.CLIPBOARD.clear()
        clip.CLIPBOARD.update(kept)
    if done and uv and clip.CLIPBOARD.get("uvs"):
        for ob in meshes:
            if ob.mode == 'EDIT':
                ob.update_from_editmode()
            _ops2.finish(context, ob, before[ob.name], "polyTweakUV")
    return bool(done)


# --- tools ---------------------------------------------------------------------------------------------------------

def _enter_tool(menu_path):
    """Make the kit's tool of Maya menu item ``menu_path`` the active tool of the 3D View, like the menu item; a
    script with no 3D View (Blender run in the background, Maya's mayapy) only keeps the selection."""
    from ..ui import menu_map
    item = menu_map.MAP[menu_path]
    context = bpy.context
    screen = context.window.screen if context.window is not None else None
    area = next((a for a in (screen.areas if screen else ()) if a.type == 'VIEW_3D'), None)
    if area is None:
        return
    region = next((r for r in area.regions if r.type == 'WINDOW'), None)
    with context.temp_override(area=area, region=region):
        try:
            bpy.ops.wm.tool_set_by_id(name=item[1], space_type='VIEW_3D')
        except RuntimeError as ex:
            _warn(str(ex).strip())


def OffsetEdgeLoopTool(*args, **kwargs):
    """Mesh Tools > Offset Edge Loop: the kit's Offset Edge Loop tool becomes active (drag on an edge to offset);
    the mesh stays as it is."""
    if args or kwargs:
        raise TypeError("OffsetEdgeLoopTool takes no arguments")
    _enter_tool("Mesh Tools/Offset Edge Loop")


# --- symmetricModelling ----------------------------------------------------------------------------------------------

_ABOUT = {"object": 'OBJECT', "world": 'WORLD', "topo": 'TOPOLOGY', "topology": 'TOPOLOGY'}


def symmetricModelling(*args, **kwargs):
    """``symmetricModelling -symmetry 1 -about object -axis x`` = the Status Line's Symmetry (Maya's scene-wide
    state; meshes in edit mode take it at once); ``-q`` with -symmetry / -about / -axis reads it."""
    from ..operators import symmetry
    f = _Flags("symmetricModelling", kwargs)
    query = f.get("query", "q", False)
    on = f.get("symmetry", "s")
    about = f.get("about", "a")
    axis = f.get("axis", "ax")
    f.get("edit", "e", False)
    f.get("tolerance", "t")
    f.get("preserveSeam", "ps")
    f.get("seamTolerance", "st")
    f.get("seamFalloffCurve", "sfc")
    f.get("reset", "r")
    f.get("topoSymmetry", "ts")
    f.done()
    if args:
        raise TypeError("symmetricModelling takes no objects")
    sym = symmetry.state(bpy.context.scene)
    if query:
        if about is not None:
            return {"OBJECT": "object", "WORLD": "world", "TOPOLOGY": "topo"}[sym.about]
        if axis is not None:
            return sym.axis.lower()
        return bool(sym.on)
    if about is not None:
        key = str(about).lower()
        if key not in _ABOUT:
            raise RuntimeError(f"symmetricModelling: invalid -about '{about}' (object, world or topo)")
        sym.about = _ABOUT[key]
    if axis is not None:
        if str(axis).upper() not in symmetry.AXES:
            raise RuntimeError(f"symmetricModelling: invalid -axis '{axis}' (x, y or z)")
        sym.axis = str(axis).upper()
    if on is not None:
        sym.on = bool(on)
    if sym.on:
        sym.last = symmetry.mode_of(sym)
    symmetry.apply(sym, symmetry.edit_meshes(bpy.context.scene))
    return None


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in ("polyMergeVertex",):
        _BASE.setdefault(name, getattr(_shim, name))


__all__ = ["polyAverageVertex", "polySetToFaceNormal", "polyAverageNormal", "polyMergeVertex", "MergeToCenter",
           "DetachComponent", "ChamferVertex", "ConformPolygon", "Solidify", "CreateTextureDeformer",
           "symmetricModelling", "OffsetEdgeLoopTool", "polyClipboard"]
