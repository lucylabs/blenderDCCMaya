# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: polygon commands. ``polyExtrudeFacet`` extrudes faces through the kit's extrusion, keeps
Maya's face ids and records a polyExtrudeFaceN node on the mesh (``HISTORY_PROP``); ``listHistory`` lists a
shape's extrusions and creation node, newest first; ``polyEvaluate`` counts vertices, edges, faces, triangles, UVs
and shells; ``compact_components`` writes Maya component ranges. Re-exported by cmds_misc.py."""

import re

import bmesh
import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from .cmds_nodes import HISTORY_PROP, _extrusion_nodes, select_nodes, unique_node_name

# --- polygon commands ------------------------------------------------------------------------------------------------

_COMPONENT = re.compile(r"^(.+)\.(f|vtx|e|map)\[(\d+)(?::(\d+))?\]$")


def _faces_of(args):
    """{object: [face ids]} of ``pCube1.f[1]`` / ``pCube1.f[0:2]`` names (the edit-mode selection without any)."""
    out = {}
    names = list(_flatten(args))
    if not names:
        for ob in _shim._selection():
            if ob.type == 'MESH':
                if ob.mode == 'EDIT':
                    bm = bmesh.from_edit_mesh(ob.data)
                    ids = [f.index for f in bm.faces if f.select]
                else:
                    ids = [p.index for p in ob.data.polygons if p.select]
                if ids:
                    out[ob] = ids
        return out
    for n in names:
        m = _COMPONENT.match(str(n))
        if m is None:
            ob = _shim._object(n)          # a whole mesh: every face (Maya extrudes them all)
            if ob.type == 'MESH':
                out.setdefault(ob, []).extend(range(len(ob.data.polygons)))
            continue
        ob = _shim._object(m.group(1))
        if m.group(2) != "f":
            raise RuntimeError(f"polyExtrudeFacet: {n} is not a face")
        a = int(m.group(3))
        b = int(m.group(4)) if m.group(4) is not None else a
        out.setdefault(ob, []).extend(range(a, b + 1))
    return out


def compact_components(ob_name, kind, ids):
    """Maya's component names: consecutive ids merge into ``f[a:b]``."""
    ids = sorted(set(ids))
    out, i = [], 0
    while i < len(ids):
        j = i
        while j + 1 < len(ids) and ids[j + 1] == ids[j] + 1:
            j += 1
        out.append(f"{ob_name}.{kind}[{ids[i]}]" if i == j else f"{ob_name}.{kind}[{ids[i]}:{ids[j]}]")
        i = j + 1
    return out


def _extrude_object(context, ob, ids, params, world_t, name, history):
    """Maya polyExtrudeFace on faces ``ids`` of ``ob`` (``operators/extrude_face.extrude``: geometry and Maya's
    vertex / edge / face order). Returns the node name (None without history)."""
    from ..operators import extrude, units
    me = ob.data
    in_edit = ob.mode == 'EDIT'
    if in_edit:
        bm = bmesh.from_edit_mesh(me)
    else:
        bm = bmesh.new()
        bm.from_mesh(me)
    try:
        bm.faces.ensure_lookup_table()
        bm.faces.index_update()
        faces = [bm.faces[i] for i in sorted(set(ids)) if 0 <= i < len(bm.faces)]
        if not faces:
            raise RuntimeError("polyExtrudeFacet: no faces to extrude")
        pre = bm.copy()
        unit = units.maya_unit(context.scene)
        # the kit's polyExtrudeFace (operators/extrude_face.extrude): Maya's vertex / edge / face order
        # (maya_plan / renumber), the caps selected
        for el in (*bm.verts, *bm.edges, *bm.faces):
            el.select = False
        for fc in faces:
            fc.select = True
        caps, moved = extrude.extrude(bm, faces, params["thickness"], params["local_translate_z"], params["offset"],
                                      params["divisions"], params["keep_faces_together"], unit,
                                      **extrude.extrude_axes(ob), **{k: params[k] for k in extrude.MANIP_FIELDS})
        if world_t.length:
            local = ob.matrix_world.to_3x3().inverted_safe() @ (_shim.from_maya(world_t) * unit)
            for v in {v for cap in caps for v in cap.verts}:
                v.co += local
            bm.normal_update()
        node = None
        if history:
            node = extrude.next_name(context.scene)
            if name:
                node = unique_node_name(str(name))
            rec = extrude.Record(node, pre, {k: params[k] for k in extrude.FACE.all_fields})
            rec.mesh_uid = me.session_uid
            extrude._store(rec, bm, caps, moved, rec.params)
            old = extrude.RECORDS.get(ob.name)
            if old is not None and old is not rec:
                old.free()
            extrude.keep(context, ob, rec)
            if extrude.RECORDS.get(ob.name) is not rec:
                node = None                  # Construction History off
        else:
            pre.free()
        if in_edit:
            bmesh.update_edit_mesh(me)
        else:
            bm.to_mesh(me)
            me.update()
    finally:
        if not in_edit:
            bm.free()
    if node is not None:
        entries = [e.to_dict() if hasattr(e, "to_dict") else dict(e) for e in me.get(HISTORY_PROP, ())]
        values = dict(params, translate_x=world_t.x, translate_y=world_t.y, translate_z=world_t.z)
        entries.append({"name": node, "type": extrude.NODE, "values": values})
        me[HISTORY_PROP] = entries
    return node


def _extrude_curve(context, ob, ids, curve_ob, values, history):
    """Edit Mesh > Extrude of faces ``ids`` along ``curve_ob`` (``operators/extrude_curve.run``: Divisions, Taper,
    Twist ...). Returns the node name (None without history)."""
    from ..operators import extrude_curve, units
    from .cmds_poly_ops import _edit, _history
    if curve_ob.type != 'CURVE':
        raise RuntimeError(f"polyExtrudeFacet: -inputCurve {curve_ob.name} is not a curve")
    with _history(context, history), _edit(context, ob, "f", ids):
        bm = bmesh.from_edit_mesh(ob.data)
        rec = extrude_curve.run(context, ob, bm, curve_ob, units.maya_unit(context.scene), **values)
        bmesh.update_edit_mesh(ob.data)
    return rec.name if rec is not None and history else None


def polyExtrudeFacet(*args, **kwargs):
    """``polyExtrudeFacet pCube1.f[1] -ltz 2`` = Maya polyExtrudeFace through the kit's extrusion (the In-View
    Editor / Channel Box INPUTS show the node); returns [polyExtrudeFaceN]. ``-t`` / ``-tx`` … is a world move of
    the extruded faces in the Channel Box's axes (like ``move``); the faces stay selected."""
    from ..operators import extrude
    f = _Flags("polyExtrudeFacet", kwargs)
    params = dict(extrude.DEFAULTS, **extrude.MANIP_DEFAULTS)
    for long, short, key in (("localTranslateZ", "ltz", "local_translate_z"),
                             ("localTranslateX", "ltx", "local_translate_x"),
                             ("localTranslateY", "lty", "local_translate_y"),
                             ("thickness", "tk", "thickness"), ("offset", "off", "offset"),
                             ("divisions", "dv", "divisions"), ("keepFacesTogether", "kft", "keep_faces_together")):
        v = f.get(long, short)
        if v is None and short == "tk":
            v = f.get("thk")
        if v is not None:
            params[key] = v
    ls = f.get("localScale", "ls")
    if ls is not None:
        params.update(local_scale_x=ls[0], local_scale_y=ls[1], local_scale_z=ls[2])
    t = Vector(f.get("translate", "t") or (0.0, 0.0, 0.0))
    for i, (long, short) in enumerate((("translateX", "tx"), ("translateY", "ty"), ("translateZ", "tz"))):
        v = f.get(long, short)
        if v is not None:
            t[i] = float(v)
    name = f.get("name", "n")
    history = f.get("constructionHistory", "ch", True)
    curve = f.get("inputCurve", "inc")
    taper = float(f.get("taper", "tp", 1.0))
    twist = float(f.get("twist", "twt", 0.0))
    for long, short in (("taperCurve_FloatValue", "cfv"), ("taperCurve_Position", "cp"),
                        ("taperCurve_Interp", "ci")):
        f.get(long, short)
    for long, short in (("worldSpace", "ws"), ("smoothingAngle", "sma"), ("localCenter", "lc"),
                        ("localDirection", "ld"), ("random", "ran"), ("pivot", "pvt"), ("rotate", "ro"),
                        ("scale", "s"), ("caching", "cch"), ("nodeState", "nds"), ("reverseAllFaces", "raf")):
        f.get(long, short)
    f.done()
    params["divisions"] = max(1, int(params["divisions"]))
    params["keep_faces_together"] = bool(params["keep_faces_together"])
    for k in params:
        if k not in ("divisions", "keep_faces_together"):
            params[k] = float(params[k])
    targets = _faces_of(args)
    if not targets:
        raise RuntimeError("polyExtrudeFacet: no faces given or selected")
    context = bpy.context
    from ..operators import prim_history
    history = bool(history) and prim_history.history_on(context)
    context.view_layer.update()          # matrix_world after a scale just set (world-length extrusion)
    if curve is not None:
        values = {k: params[k] for k in ("local_translate_z", "offset", "keep_faces_together", "divisions",
                                          "thickness")}
        out = [n for ob, ids in targets.items()
               if (n := _extrude_curve(context, ob, ids, _shim._object(curve), dict(values, taper=taper,
                                                                                   twist=twist), history))]
        _shim._select_only([_shim._object(curve), *targets])     # Maya: the curve stays selected with the mesh
        return out
    out, picked = [], []
    for ob, ids in targets.items():
        node = _extrude_object(context, ob, ids, params, t, name, history)
        if node is not None:
            out.append(node)
        picked += compact_components(ob.name, "f", ids)
    sel = _shim._selection()
    select_nodes([o.name for o in sel] + picked, keep_objects=True)
    return out


# UV sets made by polyUVSet -create (Maya: a set with no UVs yet; Blender's UV maps always have one per corner)
EMPTY_UV_SETS = "allset_empty_uv_sets"


def polyEvaluate(*args, **kwargs):
    """``polyEvaluate -v / -e / -f / -t / -uv``: counts of the mesh (Maya's shape = the kit's mesh without its
    display-only smooth preview); several flags / none = a dict like Maya's."""
    f = _Flags("polyEvaluate", kwargs)
    wanted = []
    for long, short, key in (("vertex", "v", "vertex"), ("edge", "e", "edge"), ("face", "f", "face"),
                             ("triangle", "t", "triangle"), ("uvcoord", "uv", "uvcoord"),
                             ("shell", "s", "shell"), ("uvShell", "uvs", "uvShell")):
        if f.get(long, short, False):
            wanted.append(key)
    f.done()
    obs = _shim._objects(args)
    counts = {"vertex": 0, "edge": 0, "face": 0, "triangle": 0, "uvcoord": 0, "shell": 0, "uvShell": 0}
    for ob in obs:
        if ob.type != 'MESH':
            raise RuntimeError(f"polyEvaluate: {ob.name} is not a polygon mesh")
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
        me, ev = _shape_mesh(ob)
        counts["vertex"] += len(me.vertices)
        counts["edge"] += len(me.edges)
        counts["face"] += len(me.polygons)
        counts["triangle"] += sum(len(p.vertices) - 2 for p in me.polygons)
        uv = me.uv_layers.active
        if uv is not None and uv.name not in (ob.data.get(EMPTY_UV_SETS) or ()):      # polyUVSet -create: no UVs
            from ..operators.uv_modify import unmapped_faces
            gone = unmapped_faces(me, uv)        # polyMapDel: faces without UVs
            skip = {li for fi in gone for li in me.polygons[fi].loop_indices}
            counts["uvcoord"] += len({(p.vertex_index, round(d.uv[0], 6), round(d.uv[1], 6))
                                      for li, (p, d) in enumerate(zip(me.loops, uv.data)) if li not in skip})
        counts["shell"] += _shells(me)
        counts["uvShell"] += _uv_shells(me)
        if ev is not None:
            ev.to_mesh_clear()
    if len(wanted) == 1:
        return counts[wanted[0]]
    return {k: counts[k] for k in (wanted or [k for k in counts if k != "uvShell"])}


def _shape_mesh(ob):
    """(mesh, evaluated object or None) of Maya's shape: the mesh after the kit's history modifiers (Reduce ...),
    without the display-only Smooth Mesh Preview."""
    from ..operators import history
    live = [md for md in ob.modifiers if md.show_viewport]
    if not any(not history.is_preview(md) for md in live):
        return ob.data, None
    hidden = [md for md in live if history.is_preview(md)]
    for md in hidden:
        md.show_viewport = False
    try:
        bpy.context.view_layer.update()
        ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
        return ev.to_mesh(), ev
    finally:
        for md in hidden:
            md.show_viewport = True


def _shells(me):
    parent = list(range(len(me.vertices)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for e in me.edges:
        a, b = find(e.vertices[0]), find(e.vertices[1])
        if a != b:
            parent[a] = b
    return len({find(i) for i in range(len(me.vertices))})


def _uv_shells(me):
    """UV shells of the active UV set: faces joined across an edge whose two ends have the same UVs on both
    sides (Maya polyEvaluate -uvShell)."""
    uv = me.uv_layers.active
    if uv is None or not me.polygons:
        return 0
    parent = list(range(len(me.polygons)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    from ..operators.uv_modify import unmapped_faces
    gone = unmapped_faces(me, uv)            # polyMapDel: a face without UVs is in no shell
    seen = {}
    for p in me.polygons:
        if p.index in gone:
            continue
        n = p.loop_total
        for k in range(n):
            a, b = p.loop_start + k, p.loop_start + (k + 1) % n
            va, vb = me.loops[a].vertex_index, me.loops[b].vertex_index
            ua = tuple(round(c, 5) for c in uv.data[a].uv)
            ub = tuple(round(c, 5) for c in uv.data[b].uv)
            key = (min(va, vb), max(va, vb))
            ends = {va: ua, vb: ub}
            for q, other in seen.get(key, ()):
                if other == ends:
                    x, y = find(p.index), find(q)
                    if x != y:
                        parent[x] = y
            seen.setdefault(key, []).append((p.index, ends))
    return len({find(i) for i in range(len(me.polygons)) if i not in gone})


def listHistory(*args, **kwargs):
    """``listHistory`` = the shape, then its history newest first: the extrusions the kit made, then the creation
    node (Maya: -pdo polyExtrudeFace3 2 1 polyCube1). ``-pdo`` leaves the DAG nodes out."""
    from ..operators import prim_history
    f = _Flags("listHistory", kwargs)
    pdo = f.get("pruneDagObjects", "pdo", False)
    f.get("future", "f", False)
    f.get("levels", "lv")
    f.done()
    from ..marking import rmb_nodes
    out = []
    for ob in _shim._objects(args):
        shape = _shim.shape_of(ob)
        if shape and not pdo:
            out.append(shape)
        # the Channel Box INPUTS nodes (kit record, modifiers, noted nodes, creation node, a polyCBoolOp's /
        # polyUnite's inputs' history); the command-made extrusions not among them go in before the creation node
        listed = [e[0] for e in rmb_nodes.input_nodes(ob) if not e[3].startswith("C:")]
        extra = [n for n, _t, _v in reversed(_extrusion_nodes(ob)) if n not in listed] if ob.type == 'MESH' else []
        node = prim_history.node_dict(prim_history.owner_of(ob))
        if extra:
            at = listed.index(node["name"]) if node is not None and node.get("name") in listed else len(listed)
            listed[at:at] = extra
        if node is not None and node.get("name") and node["name"] not in listed:
            listed.append(node["name"])
        out += [n for n in listed if n not in out]
    return out or None
