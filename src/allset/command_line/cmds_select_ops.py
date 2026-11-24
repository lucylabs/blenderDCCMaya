# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: selection. Extends the shim's ``select`` / ``ls`` and adds ``polySelect`` and
``polyListComponentConversion``.

- Components (``pPlane1.f[5]``, ``.e[0:3]``, ``.vtx[*]``) are the kit's component selection: the mesh in Edit Mode,
  the select mode of the component type (Maya's vertex / edge / face mode), those elements selected. ``ls -sl`` reads
  them back in Maya's form (``pPlane1.f[0:15]``; ``-fl`` one per id), so the kit's own tools (Grow, Shrink, Convert
  Selection) and a script see the same selection.
- ``select``: ``-all`` (every DAG object and the creation nodes, Maya's order), ``-hi`` (the nodes below, shapes
  included, in Maya's order), ``-add`` / ``-af`` (add first) / ``-tgl`` / ``-d`` / ``-r``. The pick order is kept like
  Maya's selection list (the lead last; ``-af`` puts the new ones first).
- ``ls``: ``-fl`` (flatten), ``-o`` (objects only: a component's shape), ``-geometry``, ``-sl`` with the pick order.
- ``polySelect``: ``-edgeLoop`` / ``-edgeRing`` / ``-edgeBorder`` / ``-edgeLoopOrBorder`` / ``-shortestEdgePath`` /
  ``-edgeLoopPath`` / ``-edgeRingPath``; returns the ids in Maya's walk order and selects them (``-ns`` doesn't,
  ``-add`` / ``-d`` / ``-tgl`` like select).
- ``polyListComponentConversion``: from / to vertices, edges, faces, UVs (Maya UV ids, ``uv_modify.all_points``),
  ``-border`` / ``-internal``.

Maya's rules come from its documentation and the parity goldens (parity/scenarios 130-148)."""

import re

import bmesh
import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from .cmds_components import COMPONENT

_MODE_OF = {"vtx": 'VERT', "e": 'EDGE', "f": 'FACE'}
_KIND_OF = {v: k for k, v in _MODE_OF.items()}
_SELECT_MODES = {'VERT': (True, False, False), 'EDGE': (False, True, False), 'FACE': (False, False, True)}

# The selection list beside Blender's flags: pick order (session_uid), shapes picked with their transform (select
# -hi) and nodes listed first (select -all's creation nodes). Kept while the object selection stays what it was.
_STATE = {"order": [], "shapes": set(), "front": [], "sig": None, "shape_only": set()}


# --- components -----------------------------------------------------------------------------------------------------

def is_component(name):
    return isinstance(name, str) and COMPONENT.match(name.rsplit("|", 1)[-1]) is not None


def parse(names):
    """[(object, kind, ids or None for all)] of component names, in the order given (one entry per object / kind)."""
    out = {}
    for n in names:
        m = COMPONENT.match(str(n).rsplit("|", 1)[-1])
        if m is None:
            raise RuntimeError(f"{n} is not a component")
        ob = _shim._object(m.group(1))
        key = (ob.name, m.group(2))
        entry = out.setdefault(key, [ob, m.group(2), []])
        if m.group(3) == "*":
            entry[2] = None
        elif entry[2] is not None:
            a = int(m.group(3))
            b = int(m.group(4)) if m.group(4) is not None else a
            entry[2].extend(range(a, b + 1))
    return [tuple(v) for v in out.values()]


def names_of(ob_name, kind, ids, flat):
    """Maya's component names: ``ob.kind[a:b]`` ranges, or one per id with ``flat`` (ls -fl)."""
    ids = sorted(set(ids))
    if flat:
        return [f"{ob_name}.{kind}[{i}]" for i in ids]
    from .cmds_poly import compact_components
    return compact_components(ob_name, kind, ids)


def _count(ob, kind):
    """How many components of type ``kind`` mesh ``ob`` has (its Edit Mode mesh while it is in Edit Mode)."""
    if kind == "map" or ob.mode == 'EDIT':
        with _Bm(ob) as bm:
            if kind != "map":
                return len(_seq(bm, kind))
            from ..operators import uv_modify
            uv = bm.loops.layers.uv.active
            return len(uv_modify.all_points(bm, uv)[0]) if uv is not None else 0
    me = ob.data
    return {"vtx": len(me.vertices), "e": len(me.edges), "f": len(me.polygons)}.get(kind, 0)


class _Bm:
    """bmesh of a mesh in object or edit mode (read; ``write`` puts the selection back)."""

    def __init__(self, ob, write=False):
        if ob.type != 'MESH':
            raise RuntimeError(f"{ob.name}: components of a {ob.type.lower()} are not supported")
        self.ob, self.write, self.edit = ob, write, ob.mode == 'EDIT'

    def __enter__(self):
        if self.edit:
            self.bm = bmesh.from_edit_mesh(self.ob.data)
        else:
            self.bm = bmesh.new()
            self.bm.from_mesh(self.ob.data)
        for seq in (self.bm.verts, self.bm.edges, self.bm.faces):
            seq.ensure_lookup_table()
        return self.bm

    def __exit__(self, exc, *_rest):
        if self.edit:
            if self.write and exc is None:
                bmesh.update_edit_mesh(self.ob.data, loop_triangles=False, destructive=False)
        else:
            if self.write and exc is None:
                self.bm.to_mesh(self.ob.data)
            self.bm.free()
        return False


def _seq(bm, kind):
    return {"vtx": bm.verts, "e": bm.edges, "f": bm.faces}[kind]


def _ids_or_all(bm, kind, ids, ob):
    seq = _seq(bm, kind)
    if ids is None:
        return list(range(len(seq)))
    for i in ids:
        if not 0 <= i < len(seq):
            raise RuntimeError(f"{ob.name}.{kind}[{i}] does not exist")
    return sorted(set(ids))


# --- the selection list ---------------------------------------------------------------------------------------------

def _signature():
    vl = bpy.context.view_layer
    return tuple(sorted(o.session_uid for o in vl.objects if o is not None and o.select_get()))


def _remember(order, shapes=(), front=(), shape_only=()):
    """Keep Maya's selection list beside Blender's: the pick ``order``, the objects ``shapes`` whose shape follows
    them (select -hi), the nodes listed ``front`` (select -all), and ``shape_only``: objects picked as their shape
    (``select box0Shape``, hyperShade -objects), which Maya lists as the shape alone."""
    _STATE["order"] = [o.session_uid for o in order]
    _STATE["shapes"] = {o.session_uid for o in shapes}
    _STATE["front"] = list(front)
    _STATE["shape_only"] = {o.session_uid for o in shape_only}
    _STATE["sig"] = _signature()


def _state_valid():
    return _STATE["sig"] is not None and _STATE["sig"] == _signature()


def selection_in_order(base):
    """Selected objects in Maya's order: the pick order select kept, then the others as the shim lists them."""
    sel = base()
    order = _STATE["order"]
    if not order:
        return sel
    pos = {uid: i for i, uid in enumerate(order)}
    known = sorted((o for o in sel if o.session_uid in pos), key=lambda o: pos[o.session_uid])
    return known + [o for o in sel if o.session_uid not in pos]


def _edit_objects():
    vl = bpy.context.view_layer
    return [o for o in vl.objects if o is not None and o.type == 'MESH' and o.mode == 'EDIT']


def _object_mode():
    if bpy.context.mode != 'OBJECT' and bpy.context.view_layer.objects.active is not None:
        bpy.ops.object.mode_set(mode='OBJECT')


def _set_objects(obs):
    """Select exactly ``obs`` (pick order, the last one active)."""
    vl = _shim._view_layer()
    for o in vl.objects:
        if o is not None and o.select_get():
            o.select_set(False)
    for o in obs:
        try:
            o.select_set(True)
        except RuntimeError:
            continue
    vl.objects.active = obs[-1] if obs else None


def _enter_edit(obs, mode):
    """Edit Mode on the meshes ``obs`` (only them), select mode ``mode``."""
    vl = bpy.context.view_layer
    ts = bpy.context.scene.tool_settings
    current = _edit_objects()
    if set(current) != set(obs) or bpy.context.mode != 'EDIT_MESH':
        _object_mode()
        _set_objects(obs)
        vl.objects.active = obs[-1]
        bpy.ops.object.mode_set(mode='EDIT')
    if tuple(ts.mesh_select_mode) != _SELECT_MODES[mode]:
        ts.mesh_select_mode = _SELECT_MODES[mode]


def current_mode():
    return {(True, False, False): 'VERT', (False, True, False): 'EDGE'}.get(
        tuple(bpy.context.scene.tool_settings.mesh_select_mode), 'FACE' if
        bpy.context.scene.tool_settings.mesh_select_mode[2] else 'VERT')


def _uv_mode():
    """The kit's Maya UV component (UV Sync Selection off, every face shown): the selection is UVs."""
    from ..operators import uv_components
    return uv_components.in_uv_mode(bpy.context.scene)


def _leave_uv_mode():
    """A vertex / edge / face pick ends the kit's UV component mode (UV Sync Selection back on)."""
    from ..operators import uv_components
    if _uv_mode():
        uv_components.forget_mesh_selection()
        uv_components._UV_MODE.discard(bpy.context.scene.as_pointer())
        bpy.context.scene.tool_settings.use_uv_select_sync = True


def _uv_points(bm):
    from ..operators import uv_modify
    uv = bm.loops.layers.uv.active
    if uv is None:
        return None, [], {}
    pts, where = uv_modify.all_points(bm, uv)
    return uv, pts, where


def selected_components():
    """[(object, kind, ids)] of the component selection (meshes in Edit Mode, the select mode's type; Maya UV ids
    in the kit's UV component mode)."""
    obs = _edit_objects()
    if not obs:
        return []
    if _uv_mode():
        from ..operators import uv_modify
        order = selection_in_order(_ORIG["_selection"])
        obs.sort(key=lambda o: order.index(o) if o in order else len(order))
        out = []
        for ob in obs:
            with _Bm(ob) as bm:
                uv, pts, _where = _uv_points(bm)
                ids = uv_modify.selected_ids(bm, uv, False, pts) if uv is not None else []
            if ids:
                out.append((ob, "map", ids))
        return out
    mode = current_mode()
    kind = _KIND_OF[mode]
    order = selection_in_order(_ORIG["_selection"])
    obs.sort(key=lambda o: order.index(o) if o in order else len(order))
    out = []
    for ob in obs:
        with _Bm(ob) as bm:
            ids = [el.index for el in _seq(bm, kind) if el.select and not el.hide]
        if ids:
            out.append((ob, kind, ids))
    return out


def select_components(items, how="replace"):
    """Make ``items`` [(object, kind, ids or None)] the component selection (``how``: replace / add / deselect /
    toggle). Vertices / edges / faces only (Maya's UVs are a UV Editor selection)."""
    kinds = {k for _o, k, _i in items}
    if "map" in kinds:
        if kinds != {"map"}:
            raise RuntimeError("select: UVs can't be selected together with vertices / edges / faces")
        return _select_uvs(items, how)
    if kinds - set(_MODE_OF):
        raise RuntimeError(f"select: components of type {sorted(kinds - set(_MODE_OF))} are not supported")
    for ob, k, ids in items:           # check before the mode changes
        if ob.type != 'MESH':
            raise RuntimeError(f"select: {ob.name} is not a mesh: its components are not supported")
        n = _count(ob, k)
        bad = [i for i in (ids or ()) if not 0 <= i < n]
        if bad:
            raise RuntimeError(f"select: {ob.name}.{k}[{bad[0]}] does not exist")
    kind = items[-1][1]
    mode = _MODE_OF[kind]
    obs = []
    for ob, _k, _i in items:
        if ob not in obs:
            obs.append(ob)
    keep = how != "replace" and bpy.context.mode == 'EDIT_MESH' and not _uv_mode()
    if keep:
        obs = [o for o in _edit_objects() if o not in obs] + obs
    _leave_uv_mode()
    _enter_edit(obs, mode)
    for ob in obs:
        with _Bm(ob, write=True) as bm:
            bm.select_mode = {mode}
            if not keep:
                for seq in (bm.verts, bm.edges, bm.faces):
                    for el in seq:
                        el.select = False
            for o, k, ids in items:
                if o is not ob:
                    continue
                seq = _seq(bm, k)
                for i in _ids_or_all(bm, k, ids, ob):
                    el = seq[i]
                    state = (not el.select) if how == "toggle" else how != "deselect"
                    el.select_set(state)
            bm.select_flush_mode()
    _remember(obs)


def _select_uvs(items, how):
    """Maya UV components (``pPlane1.map[6]``): the kit's UV component mode (``uv_components.set_component('UV')``:
    UV Sync Selection off, every face shown) with those UVs (all their face corners) picked."""
    from .. import compat
    from ..operators import uv_components
    for ob, _k, ids in items:
        if ob.type != 'MESH':
            raise RuntimeError(f"select: {ob.name} is not a mesh: its UVs are not supported")
        if ob.data.uv_layers.active is None:
            raise RuntimeError(f"select: {ob.name} has no UVs")
        n = _count(ob, "map")
        bad = [i for i in (ids or ()) if not 0 <= i < n]
        if bad:
            raise RuntimeError(f"select: {ob.name}.map[{bad[0]}] does not exist")
    obs = []
    for ob, _k, _i in items:
        if ob not in obs:
            obs.append(ob)
    keep = how != "replace" and bpy.context.mode == 'EDIT_MESH' and _uv_mode()
    if keep:
        obs = [o for o in _edit_objects() if o not in obs] + obs
    _enter_edit(obs, 'VERT')
    if not keep:
        if not _uv_mode():
            uv_components.remember_mesh_selection(bpy.context)
        uv_components.set_component(bpy.context, 'UV')       # (selects every face: the UV picks are set after)
    for ob in obs:
        with _Bm(ob, write=True) as bm:
            uv, pts, _where = _uv_points(bm)
            if uv is None:
                continue
            if not keep:
                for f in bm.faces:
                    for lp in f.loops:
                        compat.set_uv_vert_selected(lp, uv, False)
            for o, _k, ids in items:
                if o is not ob:
                    continue
                for i in (range(len(pts)) if ids is None else sorted(set(ids))):
                    state = (not compat.uv_vert_selected(pts[i][0], uv)) if how == "toggle" else how != "deselect"
                    for lp in pts[i]:
                        compat.set_uv_vert_selected(lp, uv, state)
            for f in bm.faces:
                for lp in f.loops:
                    compat.set_uv_edge_selected(lp, uv, compat.uv_vert_selected(lp, uv) and
                                                compat.uv_vert_selected(lp.link_loop_next, uv))
                f.uv_select = all(compat.uv_vert_selected(lp, uv) for lp in f.loops)
    _remember(obs)


# --- NURBS CVs ------------------------------------------------------------------------------------------------------
# ``crv.cv[3]``, ``crv.cv[0:4]``, ``srf.cv[1:5][1:5]``, ``srf.cv[*][0]``: the CVs picked in edit mode of the curves /
# surfaces (operators/nurbs_select.py: a surface spline's point j * nu + i = Maya cv[i][j]). NURBS splines; a curve the
# kit wrote as Bezier points has no CV numbering here.

_CV = re.compile(r"^(.+)\.(?:cv|controlPoints)\[(\*|\d+)(?::(\d+))?\](?:\[(\*|\d+)(?::(\d+))?\])?$")
_CURVE_MODES = ('EDIT_CURVE', 'EDIT_SURFACE')


def _cv_match(name):
    """(object, (i range or None), (j range or None)) of a NURBS curve / surface CV name, else None."""
    if not isinstance(name, str):
        return None
    m = _CV.match(name.rsplit("|", 1)[-1])
    if m is None:
        return None
    try:
        ob = _shim._object(m.group(1))
    except (ValueError, RuntimeError):
        return None
    if ob.type not in ('CURVE', 'SURFACE'):
        return None

    def rng(a, b):
        if a is None or a == "*":
            return None
        return range(int(a), int(b if b is not None else a) + 1)
    return ob, rng(m.group(2), m.group(3)), rng(m.group(4), m.group(5))


_BEZIER_PROP = "allset_bezier_curve"      # cmds_curve_ops.BEZIER_PROP: a Maya bezierCurve (curve -bezier)


def _is_bezier(ob):
    """A Maya bezierCurve the kit keeps as one Blender Bezier spline: cv[3k] = anchor k, cv[3k + 1] its out
    tangent (right handle), cv[3k - 1] its in tangent (left handle)."""
    sp = ob.data.splines[0] if ob.type == 'CURVE' and ob.data.splines else None
    return sp is not None and sp.type == 'BEZIER' and bool(ob.data.get(_BEZIER_PROP))


def _nurbs_spline(ob):
    sp = ob.data.splines[0] if ob.data.splines else None
    if sp is None or (sp.type == 'BEZIER' and not _is_bezier(ob)):
        raise RuntimeError(f"select: {ob.name}'s CVs are not supported (no NURBS spline)")
    return sp


def _bezier_flags(bps, cv):
    """(bezier point, flag attribute) of Maya bezierCurve CV ``cv``."""
    k, r = divmod(cv, 3)
    if r == 0:
        return bps[k], "select_control_point"
    if r == 1:
        return bps[k], "select_right_handle"
    return bps[k + 1], "select_left_handle"


def _cv_indices(ob, ir, jr):
    """Point indices of the CVs ``ir`` x ``jr`` (None = all) of ``ob``'s spline (a bezierCurve: Maya CV ids)."""
    sp = _nurbs_spline(ob)
    if ob.type == 'CURVE':
        n = len(sp.points) if sp.type != 'BEZIER' else 3 * len(sp.bezier_points) - 2
        ids = list(range(n)) if ir is None else list(ir)
        if any(not 0 <= i < n for i in ids):
            raise RuntimeError(f"select: {ob.name}.cv[{ids[-1]}] does not exist")
        return ids
    nu, nv = sp.point_count_u, max(sp.point_count_v, 1)
    us = list(range(nu)) if ir is None else list(ir)
    vs = list(range(nv)) if jr is None else list(jr)
    if any(not 0 <= i < nu for i in us) or any(not 0 <= j < nv for j in vs):
        raise RuntimeError(f"select: {ob.name}.cv[{us[-1]}][{vs[-1]}] does not exist")
    return [j * nu + i for i in us for j in vs]


def _select_cvs(names, how):
    picks = {}
    for n in names:
        ob, ir, jr = _cv_match(n)
        picks.setdefault(ob, []).extend(_cv_indices(ob, ir, jr))
    obs = list(picks)
    if len({o.type for o in obs}) > 1:
        raise RuntimeError("select: Blender edits curves and surfaces one type at a time: pick CVs of one type")
    context = bpy.context
    keep = how != "replace" and context.mode in _CURVE_MODES and all(o.mode == 'EDIT' for o in obs) and \
        context.view_layer.objects.active is not None and context.view_layer.objects.active.type == obs[0].type
    if not keep:
        _object_mode()
        _set_objects(obs)
        for ob in obs:
            for sp in ob.data.splines:
                for p in _nurbs_points(sp):
                    p.select = False
                if sp.type == 'BEZIER':
                    for bp in sp.bezier_points:
                        bp.select_control_point = bp.select_left_handle = bp.select_right_handle = False
    for ob, ids in picks.items():
        sp = _nurbs_spline(ob)
        for i in ids:
            if sp.type == 'BEZIER':
                bp, attr = _bezier_flags(sp.bezier_points, i)
                setattr(bp, attr, (not getattr(bp, attr)) if how == "toggle" else how != "deselect")
                continue
            pts = sp.points
            pts[i].select = (not pts[i].select) if how == "toggle" else how != "deselect"
    if not keep:
        bpy.ops.object.mode_set(mode='EDIT')
    _remember(obs)


def _nurbs_points(sp):
    return sp.points if sp.type != 'BEZIER' else ()


def selected_cvs(flat):
    """Maya names of the CVs picked on the curves / surfaces in edit mode (``ls -sl``)."""
    from .cmds_poly import compact_components
    out = []
    obs = [o for o in bpy.context.view_layer.objects if o is not None and o.mode == 'EDIT'
           and o.type in ('CURVE', 'SURFACE') and o.select_get()]
    order = selection_in_order(_ORIG["_selection"])
    obs.sort(key=lambda o: order.index(o) if o in order else len(order))
    for ob in obs:
        sp = ob.data.splines[0] if ob.data.splines else None
        if sp is None or (sp.type == 'BEZIER' and not _is_bezier(ob)):
            continue
        if sp.type == 'BEZIER':
            bps = sp.bezier_points
            n = 3 * len(bps) - 2
            ids = [i for i in range(n) if getattr(*_bezier_flags(bps, i))]
        else:
            ids = [k for k, p in enumerate(sp.points) if p.select]
        if not ids:
            continue
        if ob.type == 'CURVE':
            out += names_of(ob.name, "cv", ids, flat)
            continue
        nu = sp.point_count_u
        by_u = {}
        for k in ids:
            by_u.setdefault(k % nu, []).append(k // nu)
        for i in sorted(by_u):
            js = sorted(by_u[i])
            if flat:
                out += [f"{ob.name}.cv[{i}][{j}]" for j in js]
            else:
                out += [n.replace(f"{ob.name}.cv[", f"{ob.name}.cv[{i}][", 1)
                        for n in compact_components(ob.name, "cv", js)]
    return out


# --- select ---------------------------------------------------------------------------------------------------------

def _hierarchy_items(ob):
    """``ob`` and everything below it, Maya's order: a transform, its shape, then its children's branches."""
    from .cmds_dag import _children
    order = dag_order()
    out = [ob]
    kids = _children(ob)
    kids = [k for k in kids if k[0] == 'S'] + sorted((k for k in kids if k[0] != 'S'),
                                                     key=lambda k: order.get(k[1], 0))
    for kind, child in kids:
        out += [('S', child)] if kind == 'S' else _hierarchy_items(child)
    return out


def dag_order():
    """{object: Maya creation-order number} (the kit Outliner's order, ui/outliner_order.py)."""
    from ..ui import outliner_order
    return dict(outliner_order.numbers(list(bpy.context.scene.objects)))


def _all_nodes():
    """(creation node names, objects) of select -all: Maya lists the creation nodes first, then the DAG objects."""
    from ..operators import prim_history
    order = dag_order()
    obs = sorted((o for o in bpy.context.scene.objects if o.name not in _shim.DEFAULT_CAMERAS and o.visible_get()),
                 key=lambda o: order.get(o, 0))
    nodes = []
    for o in obs:
        node = prim_history.node_dict(prim_history.owner_of(o))
        if node is not None and node.get("name") and node["name"] not in nodes:
            nodes.append(node["name"])
    return nodes, obs


def _select_character_nodes(names, how):
    """``select charA charB``: character set nodes (Key > Select Character Set Node, operators/character_sets.py
    picks); the objects are deselected like Maya's one selection. False when a name isn't a character set."""
    from ..operators import character_sets as cs
    scene = bpy.context.scene
    if bpy.data.objects.get(str(names[0])) is not None or \
            not all(cs.find(scene, str(n)) is not None for n in names):
        return False
    wm = bpy.context.window_manager
    old = [n for n in getattr(wm, cs.PICKED, "").split(",") if n]
    new = [str(n) for n in names]
    if how == "replace":
        _object_mode()
        _ORIG["select"](clear=True)
        picked = new
    elif how == "deselect":
        picked = [n for n in old if n not in new]
    elif how == "toggle":
        picked = [n for n in old if n not in new] + [n for n in new if n not in old]
    else:
        picked = old + [n for n in new if n not in old]
    setattr(wm, cs.PICKED, ",".join(picked))
    return True


def _drop_character_nodes():
    from ..operators import character_sets as cs
    wm = bpy.context.window_manager
    if getattr(wm, cs.PICKED, ""):
        setattr(wm, cs.PICKED, "")


def select(*args, **kwargs):
    """Maya ``select``: objects, components, -all, -hi, -add / -af / -tgl / -d / -r / -cl / -ne."""
    kw = dict(kwargs)
    f = _Flags("select", {})
    for k in ("all", "hierarchy", "hi", "addFirst", "af", "noExpand", "ne", "allDependencyNodes", "adn",
              "allDagObjects", "ado", "visible", "vis", "replace", "r"):
        if k in kw:
            f.kw[k] = kw.pop(k)
    all_ = f.get("all", None, False) or f.get("allDagObjects", "ado", False) or \
        f.get("allDependencyNodes", "adn", False)
    hi = f.get("hierarchy", "hi", False)
    add_first = f.get("addFirst", "af", False)
    f.get("noExpand", "ne", False)
    f.get("visible", "vis", False)
    f.get("replace", "r", False)
    names = list(_flatten(args))
    clear = kw.get("clear", kw.get("cl", False))
    deselect = kw.get("deselect", kw.get("d", False))
    toggle = kw.get("toggle", kw.get("tgl", False))
    add = kw.get("add", False) or add_first
    if add_first:
        kw["add"] = True
    how = "deselect" if deselect else "toggle" if toggle else "add" if add else "replace"
    if names and not clear and _select_character_nodes(names, how):
        return None
    if clear or how == "replace":
        _drop_character_nodes()
    cvs = [n for n in names if _cv_match(n) is not None]
    if cvs and not clear:
        rest = [n for n in names if n not in cvs]
        if rest:
            _object_mode()
            _ORIG["select"](*rest, **_plain_flags(how))
            how = "add" if how == "replace" else how
        _select_cvs(cvs, how)
        return None
    parts = [n for n in names if is_component(str(n))]
    if parts and not clear:
        rest = [n for n in names if n not in parts]
        if rest:
            _object_mode()
            _ORIG["select"](*rest, **_plain_flags(how))
            how = "add" if how == "replace" else how
        select_components(parse(parts), how)
        return None
    if all_:
        _object_mode()
        nodes, obs = _all_nodes()
        _set_objects(obs)
        from .cmds_nodes import _EXTRA
        _EXTRA["items"], _EXTRA["sig"] = [], None
        _remember(obs, front=nodes)
        return None
    before = selection_in_order(_ORIG["_selection"]) if bpy.context.mode == 'OBJECT' else []
    if bpy.context.mode in ('EDIT_MESH',) + _CURVE_MODES:      # picking objects leaves component selection
        _object_mode()
        before = []
    if hi and names:
        items = []
        for n in names:
            ob = _shim._object(n)
            items += _hierarchy_items(ob)
        obs = [x for x in items if not isinstance(x, tuple)]
        shapes = [x[1] for x in items if isinstance(x, tuple)]
        _ORIG["select"](*[o.name for o in obs], **kw)
        after = _ORIG["_selection"]()
        order = [o for o in before if o in after] if how != "replace" else []
        order += [o for o in obs if o in after and o not in order]
        _remember(order, shapes=[s for s in shapes if s in after])
        return None
    kept_before = kept_hidden()
    was_shapes = set(_STATE["shape_only"]) if _state_valid() else set()
    result = _ORIG["select"](*args, **kw)
    picked, as_shape, as_transform = [], set(), set()
    for n in names:
        try:
            hits = _shim._match(n)
        except (ValueError, RuntimeError):
            continue
        picked += [o for _k, o in hits]
        for k, o in hits:
            (as_shape if k == 'S' else as_transform).add(o.session_uid)
    _keep_hidden(kept_before, picked, "replace" if clear or not names else how)
    after = set(_ORIG["_selection"]()) | set(kept_hidden())
    if how == "replace" or clear or not names:
        order = [o for o in picked if o in after]
    else:
        old = [o for o in before if o in after]
        new = [o for o in picked if o in after and o not in old]
        order = new + old if add_first else old + new
    seen = []
    for o in order:
        if o not in seen:
            seen.append(o)
    seen += [o for o in _ORIG["_selection"]() if o not in seen]
    if seen:
        bpy.context.view_layer.objects.active = seen[-1]
    shape_only = set() if how == "replace" or clear or not names else was_shapes - as_transform
    shape_only = (shape_only | (as_shape - as_transform)) if how in ("replace", "add") else shape_only - as_shape
    _remember(seen, shape_only=[o for o in seen if o.session_uid in shape_only])
    return result


def kept_hidden():
    """Hidden objects still in Maya's selection list (Blender can't select a hidden object: the kit keeps them like
    Toggle Visibility's, ``visibility.KEPT`` signed with the visible selection)."""
    from ..operators import visibility
    vl = bpy.context.view_layer
    sig = visibility._signature(vl)
    return [o for o in vl.objects if o is not None and o.hide_viewport and visibility._kept(o, sig)]


def _keep_hidden(before, picked, how):
    """After ``select``: the hidden objects it picked join (``-d`` leave, ``-tgl`` flip) the kept selection; a
    replacing select drops the others. Every kept one is signed with the new visible selection."""
    from ..operators import visibility
    keep = [] if how == "replace" else list(before)
    for o in picked:
        if not o.hide_viewport:
            continue
        if how == "deselect" or (how == "toggle" and o in keep):
            keep = [k for k in keep if k is not o]
        elif o not in keep:
            keep.append(o)
    vl = bpy.context.view_layer
    sig = visibility._signature(vl)
    for o in vl.objects:
        if o is None:
            continue
        if o in keep:
            o[visibility.KEPT] = sig
        elif visibility.KEPT in o and o.hide_viewport:
            del o[visibility.KEPT]


def _plain_flags(how):
    return {"deselect": {"d": True}, "toggle": {"tgl": True}, "add": {"add": True}}.get(how, {})


# --- ls -------------------------------------------------------------------------------------------------------------

_GEOMETRY = ("mesh", "nurbsCurve", "nurbsSurface", "locator", "lattice", "subdiv")


def _expand(names, flat, objects_only=False):
    """Component names (and others as they are) -> Maya's form; ``objects_only``: each component's shape."""
    out = []
    for n in names:
        if is_component(str(n)):
            for ob, kind, ids in parse([n]):
                if objects_only:
                    sh = _shim.shape_of(ob) or ob.name
                    if sh not in out:
                        out.append(sh)
                    continue
                if ids is None:
                    ids = range(_count(ob, kind))
                for x in names_of(ob.name, kind, ids, flat):
                    if x not in out:
                        out.append(x)
        elif n not in out:
            out.append(n)
    return out


def ls(*args, **kwargs):
    """Maya ``ls`` with components (``-fl``, ``-o``), ``-geometry`` and the selection in pick order."""
    kw = dict(kwargs)
    flat = kw.pop("flatten", kw.pop("fl", False))
    objects_only = kw.pop("objectsOnly", kw.pop("o", False))
    geometry = kw.pop("geometry", kw.pop("g", False))
    sl = kw.get("selection", kw.get("sl", False))
    names = list(_flatten(args))
    if geometry:
        kw.pop("type", None)
        kw.pop("typ", None)
        kw["type"] = list(_GEOMETRY)
    parts = [n for n in names if is_component(str(n))]
    if parts:
        out = []
        for n in names:
            if n in parts:
                out += _expand([n], flat, objects_only)
            else:
                out += [x for x in (_ORIG["ls"](n, **kw) or []) if x not in out]
        return out
    if sl and not names and bpy.context.mode in _CURVE_MODES and not kw.get("type", kw.get("typ")):
        cvs = selected_cvs(flat)
        if cvs and objects_only:
            return list(dict.fromkeys(_shim.shape_of(_shim._object(n.split(".")[0])) for n in cvs))
        if cvs:
            return cvs
    if sl and not names and bpy.context.mode == 'EDIT_MESH':
        comps = selected_components()
        out = []
        for ob, kind, ids in comps:
            if objects_only:
                sh = _shim.shape_of(ob) or ob.name
                if sh not in out:
                    out.append(sh)
            else:
                out += names_of(ob.name, kind, ids, flat)
        from .cmds_nodes import extra_selection        # nodes selected beside the components (polySmartExtrude1)
        return out + [n for n in extra_selection() if n not in out]
    out = _ORIG["ls"](*args, **kw) or []
    typ = kw.get("type", kw.get("typ"))
    types = list(typ) if isinstance(typ, (list, tuple)) else [typ] if typ else []
    if not names and not sl and ("transform" in types or "dagNode" in types or kw.get("tr") or
                                 kw.get("transforms")):
        out = _joints_for_skeletons(out)
    if sl and not names and _state_valid():
        out = _with_shapes_and_front(out, kw)
    if geometry:
        out = sorted(out)
    if flat or objects_only:
        out = _expand(out, flat, objects_only)
    return out


def _joints_for_skeletons(out):
    """Maya's joints are transforms: a kit skeleton object (an armature) lists as its joints (bones)."""
    res, changed = [], False
    for n in out:
        ob = bpy.data.objects.get(n.rsplit("|", 1)[-1])
        if ob is not None and ob.type == 'ARMATURE':
            res += [b.name for b in ob.data.bones if b.name not in res]
            changed = True
        else:
            res.append(n)
    return sorted(res) if changed and out == sorted(out) else res


def _with_shapes_and_front(out, kw):
    """select -hi's shapes after their transforms, a shape picked alone instead of its transform; select -all's
    creation nodes first."""
    long = kw.get("long", kw.get("l", False))
    typed = any(k in kw for k in ("type", "typ", "transforms", "tr", "shapes", "s"))
    if typed:
        return out
    shapes = _STATE["shapes"]
    res = []
    for n in out:
        ob = bpy.data.objects.get(n.rsplit("|", 1)[-1])
        if ob is not None and ob.session_uid in _STATE["shape_only"] and _shim.shape_of(ob):
            res.append(f"{n}|{_shim.shape_of(ob)}" if long else _shim.shape_of(ob))    # picked as its shape
            continue
        res.append(n)
        if ob is not None and ob.session_uid in shapes and _shim.shape_of(ob):
            res.append(f"{n}|{_shim.shape_of(ob)}" if long else _shim.shape_of(ob))
    front = [n for n in _STATE["front"] if n not in res]
    return front + res


# --- polySelect -----------------------------------------------------------------------------------------------------

def _quad_next(e, v):
    """The edge continuing ``e`` through vertex ``v`` along its loop (Maya: a vertex with four edges, not on an open
    border), or None."""
    if len(v.link_edges) != 4 or v.is_boundary or len(e.link_faces) != 2:
        return None
    faces = set(e.link_faces)
    for o in v.link_edges:
        if o is e:
            continue
        if not (set(o.link_faces) & faces):
            return o
    return None


def _walk(start, v, step):
    """Edges after ``start`` going through ``v`` (``step(e, v)`` -> next edge or None); stops at the start (closed)."""
    out, e = [], start
    while True:
        nxt = step(e, v)
        if nxt is None:
            return out, False
        if nxt is start:
            return out, True
        out.append(nxt)
        v = nxt.other_vert(v)
        e = nxt


def _border_next(e, v):
    nxt = [o for o in v.link_edges if o is not e and o.is_boundary]
    return nxt[0] if len(nxt) == 1 else None


def _line(start, step):
    """Maya's order of a loop / border walk: the walk from the start's second vertex reversed, the start, the walk
    from its first vertex; a closed one starts and ends at the start."""
    a, closed = _walk(start, start.verts[0], step)
    if closed:
        return [start] + a + [start]
    b, _c = _walk(start, start.verts[1], step)
    return list(reversed(b)) + [start] + a


def _ring_next(e, f):
    """The edge across quad ``f`` from ``e``."""
    if len(f.verts) != 4:
        return None
    for lp in f.loops:
        if lp.edge is e:
            return lp.link_loop_next.link_loop_next.edge
    return None


def _ring(start):
    def walk(face):
        out, e, f = [], start, face
        while f is not None:
            nxt = _ring_next(e, f)
            if nxt is None:
                return out, False
            if nxt is start:
                return out, True
            out.append(nxt)
            others = [x for x in nxt.link_faces if x is not f]
            e, f = nxt, (others[0] if len(others) == 1 else None)
        return out, False
    faces = list(start.link_faces)
    if not faces:
        return [start]
    a, closed = walk(faces[0])
    if closed:
        return [start] + a + [start]
    b, _c = walk(faces[1]) if len(faces) > 1 else ([], False)
    return list(reversed(a)) + [start] + b


def _shortest_path(bm, v0, v1):
    """Edges of the shortest path (edge lengths) between vertices ``v0`` and ``v1``."""
    import heapq
    dist, prev = {v0: 0.0}, {}
    heap = [(0.0, v0.index, v0)]
    while heap:
        d, _i, v = heapq.heappop(heap)
        if v is v1:
            break
        if d > dist.get(v, float("inf")):
            continue
        for e in v.link_edges:
            w = e.other_vert(v)
            nd = d + e.calc_length()
            if nd < dist.get(w, float("inf")) - 1e-12:
                dist[w], prev[w] = nd, e
                heapq.heappush(heap, (nd, w.index, w))
    if v1 not in prev and v1 is not v0:
        return []
    out, v = [], v1
    while v is not v0:
        e = prev[v]
        out.append(e)
        v = e.other_vert(v)
    return list(reversed(out))


def _edges_between(bm, a, b, ring):
    """polySelect -edgeLoopPath / -edgeRingPath: the part of a / b's loop (ring) from a to b."""
    line = _ring(a) if ring else _line(a, _quad_next)
    if b not in line:
        return []
    i, j = line.index(a), line.index(b)
    return line[i:j + 1] if i <= j else list(reversed(line[j:i + 1]))


def polySelect(*args, **kwargs):
    """Maya ``polySelect <mesh> -edgeLoop <id>`` etc.: the edge ids in Maya's walk order (a closed loop repeats the
    first); selects them unless ``-ns``."""
    f = _Flags("polySelect", kwargs)
    loop = f.get("edgeLoop", "el")
    ring = f.get("edgeRing", "er")
    border = f.get("edgeBorder", "eb")
    loop_or_border = f.get("edgeLoopOrBorder", "elb")
    loop_path = f.get("edgeLoopPath", "elp")
    ring_path = f.get("edgeRingPath", "erp")
    shortest = f.get("shortestEdgePath", "sep")
    no_sel = f.get("noSelection", "ns", False)
    add = f.get("add", None, False)
    deselect = f.get("deselect", "d", False)
    toggle = f.get("toggle", "tgl", False)
    f.get("replace", "r", False)
    as_string = f.get("asSelectString", "ass", False)
    f.done()
    names = list(_flatten(args))
    obs = [_shim._object(n) for n in names] if names else [o for o in _ORIG["_selection"]() if o.type == 'MESH']
    if not obs:
        raise RuntimeError("polySelect: no mesh given or selected")
    ob = obs[0]
    with _Bm(ob) as bm:
        edges = bm.edges

        def edge(i):
            if not 0 <= int(i) < len(edges):
                raise RuntimeError(f"polySelect: {ob.name}.e[{i}] does not exist")
            return edges[int(i)]
        if loop is not None:
            line = _line(edge(loop), _quad_next)
        elif loop_or_border is not None:
            e = edge(loop_or_border)
            line = _line(e, _border_next) if e.is_boundary else _line(e, _quad_next)
        elif border is not None:
            e = edge(border)
            line = _line(e, _border_next) if e.is_boundary else []
        elif ring is not None:
            line = _ring(edge(ring))
        elif loop_path is not None or ring_path is not None:
            a, b = (loop_path if loop_path is not None else ring_path)
            line = _edges_between(bm, edge(a), edge(b), ring_path is not None)
        elif shortest is not None:
            a, b = shortest
            line = _shortest_path(bm, bm.verts[int(a)], bm.verts[int(b)])
        else:
            raise RuntimeError("polySelect: give one of -edgeLoop, -edgeRing, -edgeBorder, -shortestEdgePath")
        ids = [e.index for e in line]
    if not ids:
        return None
    if as_string:
        return names_of(ob.name, "e", ids, False)
    if not no_sel:
        how = "deselect" if deselect else "toggle" if toggle else "add" if add else "replace"
        select_components([(ob, "e", sorted(set(ids)))], how)
    return ids


# --- polyListComponentConversion ------------------------------------------------------------------------------------

_FROM = {"fromVertex": "vtx", "fv": "vtx", "fromEdge": "e", "fe": "e", "fromFace": "f", "ff": "f",
         "fromUV": "map", "fuv": "map", "fromVertexFace": "vtxFace", "fvf": "vtxFace"}
_TO = {"toVertex": "vtx", "tv": "vtx", "toEdge": "e", "te": "e", "toFace": "f", "tf": "f", "toUV": "map",
       "tuv": "map", "toVertexFace": "vtxFace", "tvf": "vtxFace"}


def _uv_tables(bm):
    from ..operators import uv_modify
    uv = bm.loops.layers.uv.active
    if uv is None:
        return None, [], {}
    pts, where = uv_modify.all_points(bm, uv)
    return uv, pts, where


def _convert(ob, kind, ids, to, border, internal):
    """Ids of type ``to`` for components ``kind`` ``ids`` of ``ob`` (Maya's rules: touching; -internal: contained;
    -border: on the region's perimeter)."""
    with _Bm(ob) as bm:
        uv, pts, where = _uv_tables(bm) if "map" in (kind, to) else (None, [], {})
        if kind == "map":
            loops = [lp for i in ids if 0 <= i < len(pts) for lp in pts[i]]
            src_v = {lp.vert for lp in loops}
            kind, elems = "vtx", src_v
        else:
            seq = _seq(bm, kind)
            elems = {seq[i] for i in _ids_or_all(bm, kind, ids, ob)}
            loops = None
        if kind == "vtx":
            verts = set(elems)
            faces_touch = {f for v in verts for f in v.link_faces}
            region = {f for f in faces_touch if all(v in verts for v in f.verts)}
        elif kind == "e":
            verts = {v for e in elems for v in e.verts}
            faces_touch = {f for e in elems for f in e.link_faces}
            region = {f for f in faces_touch if all(e in elems for e in f.edges)}
        else:
            verts = {v for f in elems for v in f.verts}
            faces_touch = set(elems)
            region = set(elems)

        def perimeter_edges(faces):
            return {e for f in faces for e in f.edges if sum(1 for x in e.link_faces if x in faces) == 1}

        if to == "vtx":
            if kind == "f" and (border or internal):
                per = {v for e in perimeter_edges(region) for v in e.verts}
                out = per if border else {v for v in verts if v not in per}
            else:
                out = verts
            return sorted(v.index for v in out)
        if to == "e":
            if kind == "vtx":
                touching = {e for v in verts for e in v.link_edges}
                out = {e for e in touching if all(v in verts for v in e.verts)} if internal else touching
            elif kind == "e":
                out = set(elems)
            else:
                faces = set(elems)
                all_e = {e for fc in faces for e in fc.edges}
                per = perimeter_edges(faces)
                out = per if border else (all_e - per) if internal else all_e
            if border and kind != "f":
                out = out & perimeter_edges(region) if region else set()
            return sorted(e.index for e in out)
        if to == "f":
            out = region if internal else faces_touch
            if kind == "f":
                out = set(elems)
            return sorted(fc.index for fc in out)
        if to == "map":
            if uv is None:
                return []
            if loops is not None:
                chosen = loops
            elif kind == "f":
                chosen = [lp for fc in elems for lp in fc.loops]
            elif kind == "e":
                chosen = [lp for e in elems for fc in e.link_faces for lp in fc.loops if lp.vert in e.verts]
            else:
                chosen = [lp for v in elems for lp in v.link_loops]
            return sorted({where[lp] for lp in chosen if lp in where})
    raise RuntimeError(f"polyListComponentConversion: to {to} is not supported")


def polyListComponentConversion(*args, **kwargs):
    """Maya ``polyListComponentConversion``: the components of another type touching (``-internal``: contained by,
    ``-border``: on the perimeter of) the given ones, in Maya's compact form."""
    kw = dict(kwargs)
    froms = [v for k, v in _FROM.items() if kw.pop(k, False)]
    tos = [v for k, v in _TO.items() if kw.pop(k, False)]
    f = _Flags("polyListComponentConversion", kw)
    border = f.get("border", "bo", False)
    internal = f.get("internal", "in", False)
    f.get("uvShell", "uvs", False)
    f.get("vertexFaceAllEdges", "vfa", False)
    f.done()
    if "vtxFace" in tos:
        raise RuntimeError("polyListComponentConversion: -toVertexFace is not supported")
    names = list(_flatten(args)) or [n for n in (ls(sl=True) or [])]
    out = []
    items = []
    parts = [n for n in names if is_component(str(n))]
    if parts:
        items += parse(parts)
    for n in names:
        if is_component(str(n)):
            continue
        else:
            ob = _shim._object(n)
            if ob.type == 'MESH':
                items.append((ob, froms[0] if froms else "f", None))
    for ob, kind, ids in items:
        if froms and kind not in froms and not (kind == "map" and "map" in froms):
            continue
        if ids is None:
            ids = list(range(_count(ob, kind)))
        for to in (tos or [kind]):
            res = _convert(ob, kind, ids, to, border, internal)
            for name in names_of(ob.name, to, res, False):
                if name not in out:
                    out.append(name)
    return out


# --- registration ---------------------------------------------------------------------------------------------------

_ORIG = {}


def _extend_shim():
    """Wrap the shim's (and cmds_misc's) select / ls; the selection list follows the pick order."""
    _ORIG["select"], _ORIG["ls"], _ORIG["_selection"] = _shim.select, _shim.ls, _shim._selection
    base = _ORIG["_selection"]

    def _selection():
        sel = selection_in_order(base)
        kept = [o for o in kept_hidden() if o not in sel]
        if not kept:
            return sel
        pos = {uid: i for i, uid in enumerate(_STATE["order"])}
        both = sel + kept
        return sorted(both, key=lambda o: (pos.get(o.session_uid, len(pos) + both.index(o))))

    for fn, old in ((select, _ORIG["select"]), (ls, _ORIG["ls"])):
        fn.__wrapped__ = old
        setattr(_shim, old.__name__, fn)
    _shim._selection = _selection


_extend_shim()

__all__ = ["polySelect", "polyListComponentConversion"]
