# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's Smooth Proxy (Mesh > Smooth Proxy > Subdiv Proxy): a second, smoothed mesh driven by the original.

What Maya 2027.3 builds (measured in mayapy with public cmds; default options):

- ``<obj>SmoothProxyGroup``: a new group at the world origin with its pivot at the object's world pivot; the object
  (the proxy cage) goes under it, keeping its own transform;
- ``<obj>N`` (Maya's next free name, ``box`` -> ``box1``) with shape ``<obj>NShape``: same parent and local transform
  as the cage, its mesh one Catmull-Clark level of the cage (``polySmoothProxyN``, exponential level 1), kept up to
  date while the cage changes (here: a depsgraph handler rebuilds it when the cage's points or topology change). Its
  history is ``polySmoothProxyN`` over the cage's history; it keeps the cage's material;
- the cage gets a new grey ``lambertN`` with transparency 0.75 (``lambertNSG``); the cage's shape and the smooth
  mesh's faces end up selected (here: both objects, the smooth one last). With several meshes picked, Maya makes
  a proxy for the first one only;
- border: edge points at the edge middles, border vertices (M1 + 6P + M2) / 8, border corners kept (keepBorder);
- vertex order of the smooth mesh: the cage's vertices, one point per cage edge, one per face. The edge points
  follow the order in which the faces first use the cage edges, rotated left by (edges - faces) (measured on a
  cube, 2x1 and 2x2 planes and a three-sided prism). Faces: per cage face, one quad per corner (corner, next edge
  point, face point, previous edge point, each later quad starting one step further back); edges: both halves of
  each cage edge in the cage's edge order, then the inner edges as the faces make them.

Display (``smoothingDisplayToggle``): the shape visibility (Maya ``<shape>.visibility``, the transform's Visibility
untouched) is the view-layer eye here (``SHAPE_HIDDEN`` marks it). Toggle Proxy Display on a picked side: with both
shown the picked side's shape hides, else the two swap; Both Proxy and Subdiv Display shows both.

Remove Subdiv Proxy Mirror (``polyUnmirrorSmoothProxy``) on a proxy without a mirror: the cage gets a mirrored copy
of itself across its bounding box's +X side (the faces wound the other way, not stitched: "Cannot stitch closed
objects"), the smooth mesh is deleted, the cage's history goes; the group stays.
"""

import bpy
import bmesh
from bpy.app.handlers import persistent
from mathutils import Vector

CAGE = "allset_proxy_smooth"        # cage object -> its smooth object (ID property)
SMOOTH = "allset_proxy_cage"        # smooth object -> its cage object
NODE = "allset_proxy_node"          # smooth object: its polySmoothProxyN name
SHAPE_HIDDEN = "allset_shape_hidden"
GROUP_SUFFIX = "SmoothProxyGroup"
TRANSPARENCY = 0.75

_SIGS = {}


def smooth_of(ob):
    s = ob.get(CAGE) if ob is not None else None
    return s if isinstance(s, bpy.types.Object) and s.name in bpy.data.objects else None


def cage_of(ob):
    c = ob.get(SMOOTH) if ob is not None else None
    return c if isinstance(c, bpy.types.Object) and c.name in bpy.data.objects else None


def pair(ob):
    """(cage, smooth) of a proxy side, or None."""
    s = smooth_of(ob)
    if s is not None:
        return ob, s
    c = cage_of(ob)
    if c is not None:
        return c, ob
    return None


# --- one Catmull-Clark level, Maya's proxy numbering ----------------------------------------------------------------

def _source_bmesh(cage):
    if cage.mode == 'EDIT' and cage.data.is_editmode:
        bm = bmesh.from_edit_mesh(cage.data).copy()
    else:
        bm = bmesh.new()
        bm.from_mesh(cage.data)
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    return bm


def smooth_mesh_data(bm):
    """(points, faces, face materials, corner uvs or None, first edges) of one Catmull-Clark level of ``bm``; the first
    edges are the halves of each cage edge in the cage's edge order (Maya's edge order: then the inner edges as the
    faces make them)."""
    nv, ne = len(bm.verts), len(bm.edges)
    fpts = [f.calc_center_median() for f in bm.faces]
    epts = []
    for e in bm.edges:
        a, b = e.verts[0].co, e.verts[1].co
        if len(e.link_faces) == 2:
            epts.append((a + b + fpts[e.link_faces[0].index] + fpts[e.link_faces[1].index]) / 4.0)
        else:
            epts.append((a + b) / 2.0)
    vpts = []
    for v in bm.verts:
        border = [e for e in v.link_edges if len(e.link_faces) < 2]
        if border:
            if len(v.link_edges) == 2:
                vpts.append(v.co.copy())        # Maya keepBorder: a border corner stays where it is
            elif len(border) == 2:
                m = sum((e.other_vert(v).co for e in border), Vector()) / 2.0
                vpts.append(v.co * 0.75 + m * 0.25)
            else:
                vpts.append(v.co.copy())
            continue
        n = len(v.link_edges)
        if n < 3 or not v.link_faces:
            vpts.append(v.co.copy())
            continue
        f_avg = sum((fpts[f.index] for f in v.link_faces), Vector()) / len(v.link_faces)
        r_avg = sum(((e.verts[0].co + e.verts[1].co) / 2.0 for e in v.link_edges), Vector()) / n
        vpts.append((f_avg + 2.0 * r_avg + (n - 3) * v.co) / n)
    # Maya's edge-point numbering (measured on a cube, two planes and a prism): the cage edges in the order the faces
    # first use them, rotated left by (edges - faces)
    seen = []
    for f in bm.faces:
        for lp in f.loops:
            if lp.edge.index not in seen:
                seen.append(lp.edge.index)
    seen += [e.index for e in bm.edges if e.index not in seen]
    if seen:
        k = (len(bm.edges) - len(bm.faces)) % len(seen)
        seen = seen[k:] + seen[:k]
    slot = {e: i for i, e in enumerate(seen)}
    points = vpts + [epts[e] for e in seen] + fpts
    uv_layer = bm.loops.layers.uv.active
    faces, mats, uvs = [], [], ([] if uv_layer is not None else None)
    for f in bm.faces:
        loops = list(f.loops)
        k = len(loops)
        fp = nv + ne + f.index
        if uvs is not None:
            fuv = sum((lp[uv_layer].uv for lp in loops), Vector((0.0, 0.0))) / k
        for i, lp in enumerate(loops):
            prev = loops[i - 1]
            cyc = [lp.vert.index, nv + slot[lp.edge.index], fp, nv + slot[prev.edge.index]]
            s = (-i) % 4
            faces.append(cyc[s:] + cyc[:s])
            mats.append(f.material_index)
            if uvs is not None:
                c = lp[uv_layer].uv
                nxt = loops[(i + 1) % k][uv_layer].uv
                pre = prev[uv_layer].uv
                cuv = [c.copy(), (c + nxt) / 2.0, fuv.copy(), (c + pre) / 2.0]
                uvs.append(cuv[s:] + cuv[:s])
    halves = []
    for e in bm.edges:
        ep = nv + slot[e.index]
        halves += [(e.verts[0].index, ep), (ep, e.verts[1].index)]
    return points, faces, mats, uvs, halves


def write_smooth(cage, smooth):
    """Rebuild the smooth object's mesh from the cage (in the cage's own space)."""
    bm = _source_bmesh(cage)
    try:
        points, faces, mats, uvs, halves = smooth_mesh_data(bm)
        uv_name = bm.loops.layers.uv.active.name if bm.loops.layers.uv.active is not None else None
    finally:
        bm.free()
    me = smooth.data
    out = bmesh.new()
    verts = [out.verts.new(p) for p in points]
    layer = out.loops.layers.uv.new(uv_name) if uvs is not None else None
    for a, b in halves:
        out.edges.new((verts[a], verts[b]))
    for i, f in enumerate(faces):
        face = out.faces.new([verts[j] for j in f])
        face.material_index = mats[i]
        if layer is not None:
            for lp, uv in zip(face.loops, uvs[i]):
                lp[layer].uv = uv
    out.to_mesh(me)
    out.free()
    me.update()
    _SIGS[cage.as_pointer()] = _signature(cage)


def _signature(cage):
    me = cage.data
    n = len(me.vertices)
    co = [0.0] * (3 * n)
    me.vertices.foreach_get("co", co)
    return (n, len(me.edges), len(me.polygons), hash(tuple(round(c, 7) for c in co)))


# --- Subdiv Proxy -------------------------------------------------------------------------------------------------

def _proxy_material(cage):
    from . import material
    mat = material.new_material("lambert")
    # Maya transparency 0.75 grey: kept as the material's Maya attribute and shown as Principled Alpha 0.25 (the
    # kit's lambert transparency, command_line/cmds_material_ops)
    store = dict(mat.get("allset_maya_attrs") or {})
    store["transparency"] = [TRANSPARENCY] * 3
    mat["allset_maya_attrs"] = store
    bsdf = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if mat.node_tree else None
    if bsdf is not None and "Alpha" in bsdf.inputs:
        bsdf.inputs["Alpha"].default_value = 1.0 - TRANSPARENCY
    material.sync_display(mat)
    cage.data.materials.clear()
    cage.data.materials.append(mat)
    for p in cage.data.polygons:
        p.material_index = 0
    return mat


def _smooth_name(cage):
    from . import naming
    base = naming.base_name(cage.name)
    taken = {o.name for o in bpy.data.objects}
    shapes = {m.name for m in bpy.data.meshes}
    n = naming.next_number(base, taken)
    while f"{base}{n}" in taken or f"{base}{n}Shape" in shapes:
        n += 1
    return f"{base}{n}"


def create(context, cage):
    """Maya Subdiv Proxy on mesh ``cage``: returns the smooth object (the existing one when it has a proxy)."""
    from . import group as grp_ops
    from . import pivot, prim_history
    have = smooth_of(cage)
    if have is not None:
        return have
    pivot_ws = cage.matrix_world.translation.copy()
    grp = grp_ops.make_group(context, [cage])
    grp.name = f"{cage.name}{GROUP_SUFFIX}"
    from .. import axis_display
    grp.rotation_mode = axis_display.default_rotation_mode()       # Maya's rotate order xyz
    context.view_layer.update()
    if pivot_ws.length > 1e-9:
        pivot.match_pivot(grp, pivot_ws)
    name = _smooth_name(cage)
    me = bpy.data.meshes.new(f"{name}Shape")
    smooth = bpy.data.objects.new(name, me)
    for coll in cage.users_collection:
        coll.objects.link(smooth)
    smooth.parent = cage.parent
    smooth.matrix_parent_inverse = cage.matrix_parent_inverse.copy()
    smooth.rotation_mode = cage.rotation_mode
    smooth.matrix_basis = cage.matrix_basis.copy()
    old_mats = [m for m in cage.data.materials]
    for m in old_mats:
        me.materials.append(m)
    write_smooth(cage, smooth)
    if not old_mats:
        from . import material
        material.give_default(smooth)
    _proxy_material(cage)
    node = prim_history.any_node_name("polySmoothProxy")
    prim_history.set_input_node(me, node, "polySmoothProxy", upstream=[{"source": cage.name}])
    cage[CAGE] = smooth
    smooth[SMOOTH] = cage
    smooth[NODE] = node
    # Maya: the cage's shape stays selected and the smooth mesh's faces are added to the selection
    for o in context.view_layer.objects:
        if o.select_get():
            o.select_set(False)
    cage.select_set(True)
    smooth.select_set(True)
    context.view_layer.objects.active = smooth
    context.view_layer.update()
    return smooth


# --- display ------------------------------------------------------------------------------------------------------

def shape_visible(ob):
    return not ob.get(SHAPE_HIDDEN)


def set_shape_visible(ob, on):
    if on:
        if SHAPE_HIDDEN in ob:
            del ob[SHAPE_HIDDEN]
    else:
        ob[SHAPE_HIDDEN] = 1
    try:
        ob.hide_set(not on)
    except RuntimeError:        # not in this view layer
        pass


def toggle(ob):
    """Toggle Proxy Display with ``ob`` (either side) picked."""
    p = pair(ob)
    if p is None:
        return False
    cage, smooth = p
    other = smooth if ob is cage else cage
    if shape_visible(ob) and shape_visible(other):
        set_shape_visible(ob, False)
    else:
        a, b = shape_visible(cage), shape_visible(smooth)
        set_shape_visible(cage, not a)
        set_shape_visible(smooth, not b)
    return True


def show_both(ob):
    p = pair(ob)
    if p is None:
        return False
    for side in p:
        set_shape_visible(side, True)
    return True


# --- Remove Subdiv Proxy Mirror -------------------------------------------------------------------------------------

def unmirror(context, ob):
    """Remove Subdiv Proxy Mirror on a proxy without a mirror (see the module notes). Returns the cage or None."""
    from . import history
    p = pair(ob)
    if p is None:
        return None
    cage, smooth = p
    me = cage.data
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    xmax = max((v.co.x for v in bm.verts), default=0.0)
    old = list(bm.verts)
    new = [bm.verts.new((2.0 * xmax - v.co.x, v.co.y, v.co.z)) for v in old]
    bm.verts.index_update()
    made = []
    for f in list(bm.faces):          # Maya: the copy's faces made as the cage's (edges in that order), then flipped
        ring = [new[v.index] for v in f.verts]
        for a, b in zip(ring, ring[1:] + ring[:1]):
            if bm.edges.get((a, b)) is None:
                bm.edges.new((a, b))
        nf = bm.faces.new(ring)
        nf.material_index = f.material_index
        made.append(nf)
    bmesh.ops.reverse_faces(bm, faces=made)
    bm.to_mesh(me)
    bm.free()
    me.update()
    smesh = smooth.data
    bpy.data.objects.remove(smooth)
    if smesh.users == 0:
        bpy.data.meshes.remove(smesh)
    if CAGE in cage:
        del cage[CAGE]
    set_shape_visible(cage, True)
    history.delete_history(context, [cage])
    for o in context.view_layer.objects:
        if o.select_get():
            o.select_set(False)
    cage.select_set(True)
    context.view_layer.objects.active = cage
    _SIGS.pop(cage.as_pointer(), None)
    return cage


# --- keeping the smooth side current ----------------------------------------------------------------------------------

@persistent
def _on_depsgraph(scene, depsgraph):
    """Rebuild a smooth side whose cage's geometry changed (a reporter: ``update_summary.wrote()`` before writing)."""
    if not _SIGS or not (depsgraph.id_type_updated('OBJECT') or depsgraph.id_type_updated('MESH')):
        return
    from .. import update_summary
    for upd in update_summary.updates(depsgraph, _on_depsgraph):
        if not upd.is_updated_geometry:
            continue
        idb = upd.id
        if not isinstance(idb, bpy.types.Object):
            continue
        cage = bpy.data.objects.get(idb.name)
        smooth = smooth_of(cage)
        if smooth is None or smooth.data is None:
            continue
        if _SIGS.get(cage.as_pointer()) == _signature(cage) and not cage.data.is_editmode:
            continue
        update_summary.wrote()
        write_smooth(cage, smooth)


@persistent
def _on_load(*_args):
    """Know the proxies of a loaded file (the handler above only looks while there are any)."""
    _SIGS.clear()
    for ob in bpy.data.objects:
        if smooth_of(ob) is not None and ob.type == 'MESH':
            _SIGS[ob.as_pointer()] = _signature(ob)


def register_handlers():
    if _on_depsgraph not in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.append(_on_depsgraph)
    if _on_load not in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.append(_on_load)


def unregister_handlers():
    if _on_depsgraph in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.remove(_on_depsgraph)
    if _on_load in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.remove(_on_load)
