# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 12a (option variants of batch 13; values from Maya 2027.3):

- ``parentConstraint -skipTranslate / -skipRotate``: Maya computes the whole constrained matrix (offset x target),
  then connects only the channels not skipped: a skipped channel keeps its own value, the others are the full
  matrix's translate / Euler angles (with ``-mo`` too: the translate still carries the target's turn). Blender's Child
  Of with some channels off drops those parts of the parent matrix before it is applied, which moves the rest; the kit
  keeps the Child Of whole and adds a Limit Location / Limit Rotation (local space, the owner's rotate order) that
  holds each skipped channel at its own value: ``entry["limits"]`` lists them, they go with the node.
- ``aimConstraint -worldUpType objectrotation -worldUpObject o``: world up = the up object's matrix times the world up
  vector (rig_tools.aim "Object rotation up": a Track To with Target Z at a helper turned with the up object).
- ``polySplitRing`` splits only the faces between two of the given edges: one edge alone (``box.e[0]``) changes
  nothing in Maya, whatever the split type; its polySplitRing node is still made. The kit's Insert Edge Loop walks
  the whole ring of the first edge, so such a call only notes the node here.
- ``polyPoke`` / ``polyChipOff -localTranslateZ``: the new vertices move along the normal of the faces they belong
  to (a vertex shared by extracted faces kept together: the mean of their normals, Maya's 0.15 0.15 for 0.3 on two
  faces at a right angle), in object space.
- ``polyMergeVertex -distance``: the vertices within the distance of each other form groups (chains included);
  when merging them would leave no face at all (a 4 x 4 plane at 0.6 with its vertices 0.5 apart: one group), Maya
  changes nothing and still makes its polyMergeVert node.
- ``polyCollapseEdge`` of joined edges: Maya collapses them one by one in id order, each to the midpoint of its two
  current ends (a chain at z 2 / 1 / 0 ends at 0.75); Blender's Collapse takes the mean of the joined vertices.
- ``polySoftEdge``: Maya's soft-edge corner normals are weighted by corner angle x face area (mesh vertexNormalMethod
  "Angle and Area Weighted"); Blender's by corner angle only, which differs where the faces of a fan differ in size
  (a sphere's pole triangles). When they differ the kit writes Maya's as custom normals, unlocked (normals_maya's
  lock attribute all zero: moving vertices later goes back to Blender's computed normals).
- ``ikHandle -solver ikSCsolver`` (2-joint chain): the handle starts turned like the effector, i.e. the end joint's
  parent joint in Maya's axes (its jointOrient: ``cmds.joint`` without -orientJoint makes 0 0 0, so the handle's
  rotate is 0 0 0); the solve keeps its end frame relative to the handle (ik_rp ``SC_FRAME`` re-expressed).
- ``cluster -relative``: only the handle's own transform deforms. The kit's cluster is a Hook, which deforms by the
  handle's matrix relative to the deformed object, so what the handle shares with the object's parents (the usual
  relative rig: the handle parented under the mesh's group, the group moved) already leaves the points alone; the
  flag is kept on the handle (``allset_cluster_relative``). A handle under other moving parents still deforms by
  them (Blender's Hook has no relative mode).
- ``polySubdivideFacet -mode 1`` (Add Divisions, triangles): each level pokes every face at its perimeter centre (the
  edge midpoints weighted by edge length: a quad corner triangle's point sits at 0.3536, not at its centroid 0.3333)
  into the triangles (centre, v_k, v_k+1); the new edges (v_k, centre) in face order, the pieces in the face's id
  slot (the faces after it move up), the new vertices and edges appended in order (Maya 2027's ids).

Loaded by cmds_shim.py (``__all__`` are the commands it wraps, ``_extend_shim`` keeps them as registered before)."""

import bmesh
import bpy
from mathutils import Vector

from . import cmds_shim as _shim

_WRAPPED = ["parentConstraint", "aimConstraint", "polySplitRing", "polyPoke", "polyChipOff", "polyMergeVertex",
            "polyCollapseEdge", "polySoftEdge", "ikHandle", "cluster", "polySubdivideFacet"]
__all__ = list(_WRAPPED)
MEL_PROCS = ()

_BASE = {}
_MODES = ("query", "q", "edit", "e", "remove", "rm")


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _pop(kw, long, short):
    out = None
    for k in (long, short):
        if k in kw:
            out = kw.pop(k)
    return out


# --- parentConstraint -skipTranslate / -skipRotate ------------------------------------------------------------------

def _limit(owner, node, kind, axes):
    """The Limit Location / Rotation of ``node`` holding the Blender ``axes`` (indices) at the owner's own values."""
    cname = f"{node} skip {kind}"
    con = owner.constraints.get(cname)
    if con is None:
        con = owner.constraints.new('LIMIT_LOCATION' if kind == "t" else 'LIMIT_ROTATION')
        con.name = cname
    con.owner_space = 'LOCAL'
    for i, a in enumerate("xyz"):
        on = i in axes
        if kind == "t":
            v = float(owner.location[i])
            setattr(con, "use_min_" + a, on)
            setattr(con, "use_max_" + a, on)
        else:
            v = float(owner.rotation_euler[i])
            setattr(con, "use_limit_" + a, on)
        setattr(con, "min_" + a, v)
        setattr(con, "max_" + a, v)
    if kind == "r":
        con.euler_order = 'AUTO'
    return con


def _blender_axes(letters):
    from .cmds_constraints import _maya_letter
    return {i for i in range(3) if _maya_letter(i) in letters}


def parentConstraint(*args, **kwargs):
    """``parentConstraint -st / -sr``: the node without skips, then Limit constraints at the end of the stack."""
    if any(kwargs.get(k) for k in _MODES):
        return _BASE["parentConstraint"](*args, **kwargs)
    kw = dict(kwargs)
    from .cmds_constraints import _axes
    st = set(_axes(_pop(kw, "skipTranslate", "st")))
    sr = set(_axes(_pop(kw, "skipRotate", "sr")))
    if not st and not sr:
        return _BASE["parentConstraint"](*args, **kwargs)
    if (st | sr) - set("xyz"):
        raise RuntimeError(f"parentConstraint: invalid skip axis '{sorted((st | sr) - set('xyz'))[0]}'")
    out = _BASE["parentConstraint"](*args, **kw)
    from .cmds_rig_common import find_node, _registry, _store
    hit = find_node(out[0])
    if hit is None:
        return out
    owner, node, entry = hit
    names = list(entry.get("limits", []))
    for kind, letters in (("t", st), ("r", sr)):
        if letters:
            con = _limit(owner, node, kind, _blender_axes(letters))
            if con.name not in names:
                names.append(con.name)
    for cname in names:          # after the node's (and any later node's) Child Of
        i = owner.constraints.find(cname)
        if i >= 0:
            owner.constraints.move(i, len(owner.constraints) - 1)
    reg = _registry(owner)
    reg[node]["limits"] = names
    reg[node]["skip_t"], reg[node]["skip_r"] = sorted(st), sorted(sr)
    _store(owner, reg)
    _shim._view_layer()
    return out


# --- aimConstraint -worldUpType objectrotation -----------------------------------------------------------------------

def aimConstraint(*args, **kwargs):
    """``aimConstraint -wut objectrotation -wuo up``: the up vector towards the up object's turned world up vector."""
    kw = dict(kwargs)
    wut = kw.get("worldUpType", kw.get("wut"))
    if any(kw.get(k) for k in _MODES) or str(wut or "").lower() != "objectrotation":
        return _BASE["aimConstraint"](*args, **kwargs)
    wuo = _pop(kw, "worldUpObject", "wuo")
    _pop(kw, "worldUpType", "wut")
    if wuo is None:          # no up object: Maya's worldUpMatrix is the identity, the vector as it is
        kw["worldUpType"] = "vector"
        return _BASE["aimConstraint"](*args, **kw)
    up_ob = _shim._object(wuo)
    wu = [float(x) for x in (_pop(kw, "worldUpVector", "wu") or (0.0, 1.0, 0.0))]
    up = [float(x) for x in (kw.get("upVector", kw.get("u")) or (0.0, 1.0, 0.0))]
    kw["worldUpType"] = "none"
    from . import cmds_constraints
    from .cmds_rig_common import find_node, _registry, _store
    from ..operators import rig_tools
    out = cmds_constraints.aimConstraint(*args, **kw)
    owner, node, entry = find_node(out[0])
    damped = owner.constraints.get(node)
    cons = owner.constraints
    con = cons.new('TRACK_TO')
    con.target, con.influence = damped.target, damped.influence
    at = cons.find(damped.name)
    cons.remove(damped)
    con.name = node
    cons.move(cons.find(con.name), at)
    rig_tools.aim(cons, con, tuple(cmds_constraints._local(owner, entry["aim"])),
                  tuple(cmds_constraints._local(owner, up)), "Object rotation up", up_object=up_ob,
                  world_up_vector=tuple(wu))
    reg = _registry(owner)
    reg[node].update(wut="objectrotation", up=up, wu=wu, wuo=up_ob.name)
    _store(owner, reg)
    _shim._view_layer()
    return out


# --- polySplitRing: the faces between the given edges -----------------------------------------------------------------

def _ring_faces(ob, ids):
    """How many faces of ``ob`` hold two of the edges ``ids`` (None = every edge)."""
    if ids is None:
        return len(ob.data.polygons)
    want = set(ids)
    keys = {tuple(sorted(e.vertices)): e.index for e in ob.data.edges}
    return sum(1 for p in ob.data.polygons
               if sum(1 for k in p.edge_keys if keys.get(tuple(sorted(k))) in want) >= 2)


def polySplitRing(*args, **kwargs):
    """``polySplitRing`` of edges no face holds two of: Maya's node, the mesh unchanged; else the kit's command."""
    from . import cmds_poly_ops2 as _p2
    found = _p2.targets("polySplitRing", args, "e")
    if not found or any(_ring_faces(ob, ids) for ob, ids in found.items()):
        return _BASE["polySplitRing"](*args, **kwargs)
    ch = kwargs.get("constructionHistory", kwargs.get("ch", True))
    context = bpy.context
    out = []
    with _p2._history(context, ch):
        for ob in found:
            node = _p2.finish(context, ob, _p2.inputs(ob), "polySplitRing", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


# --- polyPoke / polyChipOff -localTranslateZ ----------------------------------------------------------------------

def _local_z(cmd, kw):
    """Pop ``-localTranslateZ`` (also as ``-localTranslate 0 0 z``) from ``kw``: z, or 0 when not given."""
    z = _pop(kw, "localTranslateZ", "ltz")
    lt = kw.get("localTranslate", kw.get("lt"))
    if lt is not None:
        v = [float(x) for x in lt]
        if len(v) == 3 and not v[0] and not v[1]:
            _pop(kw, "localTranslate", "lt")
            z = v[2] if z is None else z
    return float(z or 0.0)


def _push_new(ob, first, z):
    """Move ``ob``'s vertices from index ``first`` on by ``z`` along the mean normal of their faces."""
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    off = _shim._to_bu(z)
    moves = []
    for v in bm.verts[first:]:
        ns = [fa.normal for fa in v.link_faces]
        if ns:
            moves.append((v, sum(ns, Vector()) / len(ns)))
    for v, n in moves:
        v.co += n * off
    bm.to_mesh(me)
    bm.free()
    me.update()


def _with_local_z(cmd, args, kwargs):
    kw = dict(kwargs)
    z = _local_z(cmd, kw)
    if not z or any(kw.get(k) for k in ("query", "q", "edit", "e")):
        return _BASE[cmd](*args, **kwargs)
    from . import cmds_poly_ops2 as _p2
    before = {ob: len(ob.data.vertices) for ob in _p2.targets(cmd, args, "f")}
    out = _BASE[cmd](*args, **kw)
    for ob, n in before.items():
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
            bpy.ops.object.mode_set(mode='OBJECT')
            _push_new(ob, n, z)
            bpy.ops.object.mode_set(mode='EDIT')
        else:
            _push_new(ob, n, z)
    _shim._view_layer()
    return out


def polyPoke(*args, **kwargs):
    """``polyPoke -localTranslateZ``: the centre vertices off the faces along their normals."""
    return _with_local_z("polyPoke", args, kwargs)


def polyChipOff(*args, **kwargs):
    """``polyChipOff -localTranslateZ``: the extracted / duplicated faces off along their normals."""
    return _with_local_z("polyChipOff", args, kwargs)


# --- polyMergeVertex: a merge that would leave no face ----------------------------------------------------------------

def _kills_every_face(ob, ids, d):
    me = ob.data
    if not len(me.polygons):
        return False
    pts = [v.co.copy() for v in me.vertices]
    sel = list(range(len(pts))) if ids is None else sorted(set(ids))
    up = {i: i for i in sel}

    def root(i):
        while up[i] != i:
            up[i] = up[up[i]]
            i = up[i]
        return i
    from mathutils.kdtree import KDTree
    tree = KDTree(len(sel))
    for i in sel:
        tree.insert(pts[i], i)
    tree.balance()
    lim = _shim._to_bu(d)
    for i in sel:
        for _co, j, _dist in tree.find_range(pts[i], lim):
            if j != i:
                up[root(j)] = root(i)
    for p in me.polygons:
        if len({root(v) if v in up else ("v", v) for v in p.vertices}) >= 3:
            return False
    return True


def polyMergeVertex(*args, **kwargs):
    """``polyMergeVertex -d`` whose merge would leave no face: the node only, the mesh unchanged (Maya)."""
    kw = dict(kwargs)
    d = kw.get("distance", kw.get("d"))
    if d is None or float(d) <= 0 or kw.get("mergeToComponents", kw.get("mtc")) or \
            kw.get("alwaysMergeTwoVertices", kw.get("am")):
        return _BASE["polyMergeVertex"](*args, **kwargs)
    from . import cmds_poly_ops2 as _p2
    found = _p2.targets("polyMergeVertex", args, "vtx")
    if not found or not all(_kills_every_face(ob, ids, float(d)) for ob, ids in found.items()):
        return _BASE["polyMergeVertex"](*args, **kwargs)
    ch = kw.get("constructionHistory", kw.get("ch", True))
    context = bpy.context
    out = []
    with _p2._history(context, ch):
        for ob in found:
            node = _p2.finish(context, ob, _p2.inputs(ob), "polyMergeVert", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


# --- polyCollapseEdge: one edge after another -----------------------------------------------------------------------

def _sequential_points(ob, ids):
    """[(mean of the original vertices, Maya's point)] per group of joined edges ``ids``."""
    me = ob.data
    pos = {}
    up = {}

    def root(i):
        while up[i] != i:
            up[i] = up[up[i]]
            i = up[i]
        return i
    members = {}
    for e in sorted(set(ids)):
        a, b = me.edges[e].vertices
        for v in (a, b):
            if v not in up:
                up[v] = v
                pos[v] = me.vertices[v].co.copy()
                members[v] = [v]
        ra, rb = root(a), root(b)
        if ra == rb:
            continue
        up[rb] = ra
        pos[ra] = (pos[ra] + pos[rb]) / 2
        members[ra] += members.pop(rb)
    out = []
    for r, vs in members.items():
        if len(vs) > 2:
            out.append((sum((me.vertices[v].co for v in vs), Vector()) / len(vs), pos[r]))
    return out


def polyCollapseEdge(*args, **kwargs):
    """``polyCollapseEdge`` of joined edges: Maya's midpoint after midpoint."""
    from . import cmds_poly_ops2 as _p2
    found = _p2.targets("polyCollapseEdge", args, "e")
    fix = {ob: _sequential_points(ob, ids) for ob, ids in found.items() if ids is not None}
    out = _BASE["polyCollapseEdge"](*args, **kwargs)
    for ob, pairs in fix.items():
        if not pairs:
            continue
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
        for mean, point in pairs:
            hit = [v for v in ob.data.vertices if (v.co - mean).length < 1e-5]
            if len(hit) == 1:
                hit[0].co = point
        ob.data.update()
    _shim._view_layer()
    return out


# --- polySoftEdge: Maya's angle x area weighted normals ---------------------------------------------------------------

def maya_corner_normals(me):
    """Per corner of ``me``: the normalised sum over its smooth fan (faces around the vertex joined by edges that
    are not sharp, no sharp face) of face normal x corner angle x face area."""
    ek = {tuple(sorted(e.vertices)): e.index for e in me.edges}
    sharp_attr = me.attributes.get("sharp_edge")
    sharp = [False] * len(me.edges)
    if sharp_attr is not None:
        sharp_attr.data.foreach_get("value", sharp)
    fs_attr = me.attributes.get("sharp_face")
    sharp_f = [False] * len(me.polygons)
    if fs_attr is not None:
        fs_attr.data.foreach_get("value", sharp_f)
    edge_faces = {}
    for p in me.polygons:
        for k in p.edge_keys:
            edge_faces.setdefault(ek[tuple(sorted(k))], []).append(p.index)
    up = {}

    def root(x):
        while up[x] != x:
            up[x] = up[up[x]]
            x = up[x]
        return x
    for p in me.polygons:
        for v in p.vertices:
            up[(v, p.index)] = (v, p.index)
    for e, faces in edge_faces.items():
        if len(faces) < 2 or sharp[e] or any(sharp_f[f] for f in faces):
            continue
        for v in me.edges[e].vertices:
            for f in faces[1:]:
                a, b = root((v, faces[0])), root((v, f))
                if a != b:
                    up[a] = b
    acc = {}
    co = [v.co for v in me.vertices]
    for p in me.polygons:
        vs = list(p.vertices)
        n = len(vs)
        for i, v in enumerate(vs):
            a, c = co[vs[i - 1]] - co[v], co[vs[(i + 1) % n]] - co[v]
            w = (a.angle(c) if a.length and c.length else 0.0) * p.area
            key = root((v, p.index))
            acc[key] = acc.get(key, Vector()) + p.normal * w
    out = []
    for p in me.polygons:
        for v, li in zip(p.vertices, p.loop_indices):
            s_ = acc[root((v, p.index))]
            out.append(tuple(s_.normalized()) if s_.length > 1e-20 else tuple(p.normal))
    return out


def _maya_normals(ob):
    from ..operators import normals_maya
    me = ob.data
    if me.attributes.get(normals_maya.LOCK_ATTR) is not None and any(normals_maya.locked_corners(me)):
        return                    # locked normals stay as they are
    want = maya_corner_normals(me)
    have = [tuple(n.vector) for n in me.corner_normals]
    if all((Vector(a) - Vector(b)).length < 1e-6 for a, b in zip(want, have)):
        return
    me.normals_split_custom_set(want)
    lock = me.attributes.get(normals_maya.LOCK_ATTR) or me.attributes.new(normals_maya.LOCK_ATTR, 'FLOAT_VECTOR',
                                                                          'CORNER')
    lock.data.foreach_set("vector", [0.0] * (3 * len(me.loops)))


def polySoftEdge(*args, **kwargs):
    """``polySoftEdge``: the kit's soft / hard edges, then Maya's corner normals."""
    from . import cmds_poly_ops2 as _p2
    if any(kwargs.get(k) for k in ("query", "q")):
        return _BASE["polySoftEdge"](*args, **kwargs)
    found = list(_p2.targets("polySoftEdge", args, "e"))
    out = _BASE["polySoftEdge"](*args, **kwargs)
    for ob in found:
        edit = ob.mode == 'EDIT'
        if edit:
            ob.update_from_editmode()
            continue                # Edit Mode: Blender's normals (the custom ones are written in Object Mode)
        _maya_normals(ob)
    _shim._view_layer()
    return out


# --- ikHandle -solver ikSCsolver: the handle turned like the effector's joint ------------------------------------------

def ikHandle(*args, **kwargs):
    """``ikHandle -sol ikSCsolver``: the kit's handle, turned to the effector joint's Maya axes."""
    out = _BASE["ikHandle"](*args, **kwargs)
    kw = dict(kwargs)
    if any(kw.get(k) for k in _MODES + ("disableHandles", "dh", "enableHandles", "eh")) or \
            kw.get("solver", kw.get("sol")) != "ikSCsolver" or not out:
        return out
    from ..operators.ik_rp import SC_FRAME
    from .cmds_rig_common import find_joint, joint_world
    from mathutils import Matrix
    handle = bpy.data.objects.get(str(out[0]))
    ee = kw.get("endEffector", kw.get("ee"))
    names = [str(n) for n in _shim._flatten(args)]
    if ee is None and len(names) == 2:
        ee = names[1]
    hit = find_joint(ee) if ee is not None else None
    if handle is None or hit is None or hit[1].parent is None:
        return out
    q = handle.get(SC_FRAME)
    if q is None or len(q) != 9:
        return out              # longer chains: Blender's IK follows the handle's rotation as it is
    arm, bone = hit
    _shim._view_layer()
    old = handle.matrix_world.to_3x3().normalized()
    new = joint_world(arm, bone.parent).to_3x3().normalized()
    frame = Matrix((q[0:3], q[3:6], q[6:9]))
    q2 = new.inverted() @ old @ frame
    loc = handle.matrix_world.translation.copy()
    handle.rotation_euler = new.to_euler(handle.rotation_mode, handle.rotation_euler)
    handle[SC_FRAME] = [v for row in q2 for v in row]
    _shim._view_layer()
    handle.matrix_world.translation = loc
    from ..operators import ik_rp
    ik_rp.update_handle(handle)
    _shim._view_layer()
    return out


# --- cluster -relative ------------------------------------------------------------------------------------------------

CLUSTER_RELATIVE = "allset_cluster_relative"     # cluster handle: made with -relative


def cluster(*args, **kwargs):
    """``cluster -relative``: the kit's cluster, the flag kept on its handle (``-q -relative`` reads it)."""
    kw = dict(kwargs)
    rel = _pop(kw, "relative", "rel")
    if rel is None:
        return _BASE["cluster"](*args, **kwargs)
    if any(kw.get(k) for k in ("query", "q")):
        hd = _cluster_handle(args)
        return bool(hd.get(CLUSTER_RELATIVE, False)) if hd is not None else False
    out = _BASE["cluster"](*args, **kw)
    hd = bpy.data.objects.get(str(out[1])) if out and len(out) > 1 else None
    if hd is not None:
        hd[CLUSTER_RELATIVE] = bool(rel)
    return out


def _cluster_handle(args):
    for n in _shim._flatten(args):
        ob = bpy.data.objects.get(str(n)) or bpy.data.objects.get(str(n) + "Handle")
        if ob is not None:
            return ob
    return None


# --- polySubdivideFacet -mode 1: triangles -----------------------------------------------------------------------------

def _perimeter_weights(verts):
    """Weights of a face's corners for its perimeter centre (each edge's midpoint x its length)."""
    n = len(verts)
    w = [0.0] * n
    for k in range(n):
        ln = (verts[(k + 1) % n].co - verts[k].co).length
        w[k] += ln / 2
        w[(k + 1) % n] += ln / 2
    total = sum(w)
    return [x / total for x in w] if total > 0 else [1.0 / n] * n


def _poke(bm, face, uv_layers):
    """Maya's triangle subdivision step of one face: [new faces] in Maya's order."""
    vs = list(face.verts)
    loops = list(face.loops)
    w = _perimeter_weights(vs)
    c = bm.verts.new(sum((v.co * x for v, x in zip(vs, w)), Vector()))
    uvs = [{v: lp[lay].uv.copy() for v, lp in zip(vs, loops)} for lay in uv_layers]
    centre_uv = [sum((lp[lay].uv * x for lp, x in zip(loops, w)), Vector((0.0, 0.0))) for lay in uv_layers]
    for v in vs:
        if bm.edges.get((v, c)) is None:
            bm.edges.new((v, c), face.edges[0])
    new = []
    n = len(vs)
    for k in range(n):
        f = bm.faces.new((c, vs[k], vs[(k + 1) % n]), face)
        for lp in f.loops:
            for i, lay in enumerate(uv_layers):
                lp[lay].uv = centre_uv[i] if lp.vert is c else uvs[i][lp.vert]
        new.append(f)
    bm.faces.remove(face)
    return new


def _subdivide_triangles(bm, faces, levels):
    """The faces subdivided ``levels`` times; the pieces take their face's id slot and are selected."""
    bm.faces.index_update()
    uv_layers = list(bm.loops.layers.uv.values())
    step = 1 << 24
    rank = {f: f.index * step for f in bm.faces}
    pieces = []
    for face in sorted(faces, key=lambda f: f.index):
        slot = face.index
        current = [face]
        for _lv in range(max(1, levels)):
            nxt = []
            for f in current:
                nxt += _poke(bm, f, uv_layers)
            current = nxt
        for i, f in enumerate(current):
            rank[f] = slot * step + i
        pieces += current
    bm.faces.sort(key=lambda f: rank[f])
    bm.verts.index_update()
    bm.edges.index_update()
    bm.faces.index_update()
    for f in pieces:
        f.select = True


def polySubdivideFacet(*args, **kwargs):
    """``polySubdivideFacet -mode 1``: Maya's triangle subdivision; other modes: the kit's command."""
    kw = dict(kwargs)
    mode = _pop(kw, "mode", "m")
    if mode is None or int(mode) != 1 or int(kw.get("subdMethod", kw.get("sbm", 0)) or 0) != 0:
        return _BASE["polySubdivideFacet"](*args, **kwargs)
    from . import cmds_poly_ops2 as _p2
    f = _shim._Flags("polySubdivideFacet", kw)
    dv = int(f.get("divisions", "dv", 1))
    ch = f.get("constructionHistory", "ch", True)
    f.get("subdMethod", "sbm")
    for long, short in (("divisionsU", "duv"), ("divisionsV", "dvv"), ("caching", "cch"),
                        ("nodeState", "nds")):
        f.get(long, short)
    f.done()

    def run(ob, ids):
        bm = bmesh.from_edit_mesh(ob.data)
        sel = [fa for fa in bm.faces if fa.select]
        for el in (*bm.verts, *bm.edges, *bm.faces):
            el.select = False
        _subdivide_triangles(bm, sel, dv)
        bmesh.update_edit_mesh(ob.data)
    return _p2.components("polySubdivideFacet", args, "f", run, "polySubdFace", ch)
