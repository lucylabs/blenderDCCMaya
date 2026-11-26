# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya option windows of the uirest lane b (parity/ui, GUI Maya 2027.3 recordings); same spec as
operators/option_windows_spec.py. Titles, labels, order, defaults and choices follow the GUI Maya recordings.

Two kinds of windows:

- items the kit already maps (``Window(..., kit action, fields, run)``): the window's command is the kit's
  operator, with the window's fields applied around it; the plain click runs the kit's action until values are saved
  in the window, then the window's command with them (Maya's option variables);
- items mapped here (ui/menu_map_uirest_b.py) to ``allset.uirest_b_run`` (operators/uirest_b_ops.py), which runs
  the window's command with the saved values over Maya's defaults.

Every field shown drives the command; the Maya fields the kit can't honour are the greyed "Not in Blender" lines
(``missing``).
"""

import bpy
from mathutils import Vector

from . import scene_axes
from .option_windows import F
from .option_windows import Window as _Window
from .option_windows_modify import FString

ACTION = "allset.uirest_b_run"


def _cmds():
    from ..command_line import cmds_shim
    return cmds_shim


def Window(key, title, button, path, *spec, missing=(), **kw):
    """A window of the menu item ``path``; key, title and command button first like ``option_windows.Window``
    (tools/i18n_strings.py reads them). ``spec`` = (fields, run) for an item mapped here (``allset.uirest_b_run``), or
    (kit action, fields, run) for an item the kit already maps: the window belongs to that action."""
    match, (fields, run) = ((spec[0], spec[1:]) if isinstance(spec[0], tuple) else
                            ((ACTION, {"item": path}), spec))

    def done(context, v):
        res = run(context, v)
        return res if isinstance(res, set) else {'FINISHED'}
    return _Window("rb_" + key, title, button, match, fields, done, paths=(path,), missing=missing, **kw)


def _need(obs, text):
    if not obs:
        raise RuntimeError(text)
    return obs


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _ordered(context):
    from . import pick_order
    return list(pick_order.ordered(context))


def _select(context, obs, active=None):
    vl = context.view_layer
    for o in vl.objects:
        if o is not None and o.select_get():
            o.select_set(False)
    for o in obs:
        o.select_set(True)
    if obs:
        vl.objects.active = active if active is not None else obs[-1]


def _kit_op(op_id, **kw):
    """Run a kit / Blender operator; a cancel or poll failure is an error (its report is in the Info log)."""
    mod, name = op_id.split(".")
    try:
        res = getattr(getattr(bpy.ops, mod), name)('EXEC_DEFAULT', **kw)
    except RuntimeError as ex:
        raise RuntimeError(str(ex).strip().splitlines()[-1]) from None
    if 'FINISHED' not in res:
        raise RuntimeError(f"{op_id}: nothing to do (see the Info log)")
    return res


def _new_objects(context, before):
    return [o for o in context.view_layer.objects if o.name not in before]


def _parent_keep(child, parent):
    mw = child.matrix_world.copy()
    child.parent = parent
    child.matrix_world = mw


def _to_polygons(context, obs):
    """Output geometry: Polygons: the new surfaces / filled curves become meshes (Blender's Convert to Mesh)."""
    obs = [o for o in obs if o.type in ('SURFACE', 'CURVE')]
    if not obs:
        return
    _select(context, obs)
    bpy.ops.object.convert(target='MESH')


# --- Edit > Transfer Attribute Values -----------------------------------------------------------------------------

_IN_CONN = ("Share with source", "Transfer from source")


def _run_transfer_values(context, v):
    from . import attr_clipboard
    _object_mode()
    sel = list(context.selected_objects)
    if len(sel) != 2:
        raise RuntimeError("Select only two objects: the source, then the target." if len(sel) > 2
                           else "Select two objects: the source, then the target.")
    src = attr_clipboard._first_selected(sel, context.view_layer.objects.active)
    dst = sel[1] if sel[0] is src else sel[0]
    if v["copy_values"]:
        if v["from_channel_box"]:
            from ..ui.cb_keys import CUSTOM_PREFIX
            from ..ui.cb_selection import selected_channels
            c = _cmds()
            for key in selected_channels(context):
                attr = key[len(CUSTOM_PREFIX):] if key.startswith(CUSTOM_PREFIX) else key
                if ":" in attr:
                    continue        # history / shape rows: not object attributes
                try:
                    c.setAttr(f"{dst.name}.{attr}", c.getAttr(f"{src.name}.{attr}"))
                except (RuntimeError, TypeError, ValueError):
                    continue        # the target doesn't have it (Maya skips it too)
        else:
            attr_clipboard.transfer_values(src, dst)
    if v["in_connections"]:
        ad = src.animation_data
        if ad is not None and ad.action is not None:
            dad = dst.animation_data_create()
            dad.action = ad.action
            if hasattr(ad, "action_slot") and ad.action_slot is not None:
                dad.action_slot = ad.action_slot
            if v["in_mode"] == "Transfer from source":
                ad.action = None
    return {'FINISHED'}


# --- Select > Surface Border --------------------------------------------------------------------------------------

def _run_surface_border(context, v):
    from . import nurbs_select as ns
    targets = ns._targets(context)
    _need(targets, "Select NURBS surfaces.")
    keep_u = (v["first_u"], v["last_u"])
    keep_v = (v["first_v"], v["last_v"])

    def pick(sp):
        nu, nv, cu, cv = ns._grid(sp)
        out = set()
        for j in range(nv):
            for i in range(nu):
                if (not cu and ((i == 0 and keep_u[0]) or (i == nu - 1 and keep_u[1]))) or \
                        (not cv and ((j == 0 and keep_v[0]) or (j == nv - 1 and keep_v[1]))):
                    out.add(j * nu + i)
        return out
    ns._object_mode(context)
    surfaces = [o for o in targets if o.type == 'SURFACE']
    for ob in targets:
        ns._set_selection(ob, pick if ob.type == 'SURFACE' else (lambda sp: set()))
    ns._edit(context, surfaces)
    return {'FINISHED'}


# --- Modify > Bake Pivot ------------------------------------------------------------------------------------------

def _run_bake_pivot(context, v):
    if v["bake"] == "Position":
        # the kit's pivot position is the object's origin: it is always baked into the transform already
        return {'FINISHED'}
    return _kit_op("allset.bake_pivot")


# --- Modify > Replace Objects -------------------------------------------------------------------------------------

def _run_replace_objects(context, v):
    _object_mode()
    obs = _ordered(context)
    if len(obs) < 2:
        raise RuntimeError("Select the objects to replace, then the replacement object last")
    active = context.view_layer.objects.active
    source = active if active in obs else obs[-1]
    targets = [o for o in obs if o is not source]
    c = _cmds()
    if v["copy"] == "Reference":
        raise RuntimeError("Replace Objects: Type of Copy Reference: the kit has no file references to place")
    made = []
    for target in targets:
        name = (c.instance(source.name) if v["copy"] == "Instance" else c.duplicate(source.name))[0]
        ob = bpy.data.objects[str(name).rsplit("|", 1)[-1]]
        if ob.parent is not target.parent:
            ob.parent = target.parent
        ob.matrix_parent_inverse = target.matrix_parent_inverse.copy()
        ob.location = target.location
        if v["rotate"]:
            ob.rotation_mode = target.rotation_mode
            ob.rotation_euler = target.rotation_euler
            ob.rotation_quaternion = target.rotation_quaternion
        if v["scale"]:
            ob.scale = target.scale
        made.append(ob)
        bpy.data.objects.remove(target)
    if not v["keep_last"]:
        bpy.data.objects.remove(source)
    _select(context, [])
    context.view_layer.objects.active = None
    return {'FINISHED'}


# --- Mesh > Smooth Proxy ------------------------------------------------------------------------------------------

def _run_subdiv_proxy(context, v):
    from . import smooth_proxy as sp
    _object_mode()
    obs = [o for o in _ordered(context) if o.type == 'MESH']
    _need(obs, "Select a polygon mesh.")
    cage = obs[0]
    had = list(cage.data.materials)
    sp.create(context, cage)
    if v["shader"] != "Transparent":
        mats = cage.data.materials
        mats.clear()
        if v["shader"] == "Keep":
            for m in had:
                mats.append(m)
        else:
            from . import material
            material.give_default(cage)
    else:
        mat = cage.data.materials[0] if cage.data.materials else None
        bsdf = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) \
            if mat is not None and mat.node_tree else None
        if mat is not None:
            store = dict(mat.get("allset_maya_attrs") or {})
            store["transparency"] = [v["transparency"]] * 3
            mat["allset_maya_attrs"] = store
        if bsdf is not None and "Alpha" in bsdf.inputs:
            bsdf.inputs["Alpha"].default_value = 1.0 - v["transparency"]
    cage.hide_render = not v["renderable"]
    return {'FINISHED'}


_DIRS = ("+X", "+Y", "+Z", "-X", "-Y", "-Z")


def unmirror_along(context, ob, direction):
    """Remove Subdiv Proxy Mirror with Maya's Mirror direction (``+X`` ... ``-Z``, scene axes): the cage gets its
    mirrored copy across its bounding box's side on that axis (operators/smooth_proxy.unmirror for +X)."""
    import bmesh
    from . import history
    from . import smooth_proxy as sp
    p = sp.pair(ob)
    if p is None:
        return None
    cage, smooth = p
    axis = "XYZ".index(direction[1])
    me = cage.data
    bm = bmesh.new()
    bm.from_mesh(me)
    vals = [v.co[axis] for v in bm.verts]
    side = (max(vals, default=0.0) if direction[0] == "+" else min(vals, default=0.0))
    old = list(bm.verts)
    new = []
    for v in old:
        co = v.co.copy()
        co[axis] = 2.0 * side - co[axis]
        new.append(bm.verts.new(co))
    bm.verts.index_update()
    made = []
    for f in list(bm.faces):
        ring = [new[v.index] for v in f.verts]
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
    if sp.CAGE in cage:
        del cage[sp.CAGE]
    sp.set_shape_visible(cage, True)
    history.delete_history(context, [cage])
    _select(context, [cage])
    sp._SIGS.pop(cage.as_pointer(), None)
    return cage


def _run_unmirror(context, v):
    _object_mode()
    d = v["direction"]
    if scene_axes.yup():
        axis, sign = scene_axes.signed_from_yup(d[1], d[0])
        d = sign + axis
    cages = [c for c in (unmirror_along(context, o, d) for o in list(context.selected_objects) if o.type == 'MESH')
             if c is not None]
    _need(cages, "Select a Subdiv Proxy.")
    _select(context, cages)
    return {'FINISHED'}


# --- Edit Mesh > Poke ---------------------------------------------------------------------------------------------

def _run_poke(context, v):
    import bmesh
    k = _cmds().linear_factor()
    off = Vector(v["offset"]) * k
    if scene_axes.yup():
        off = Vector(scene_axes.from_yup(off))
    was_edit = context.mode == 'EDIT_MESH'
    if not was_edit:
        meshes = [o for o in context.selected_objects if o.type == 'MESH']
        _need(meshes, "Select faces to poke.")
        if context.view_layer.objects.active not in meshes:
            context.view_layer.objects.active = meshes[0]
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_mode(type='FACE')
        bpy.ops.mesh.select_all(action='SELECT')
    try:
        obs = list(context.objects_in_mode_unique_data)
        before = {o.name: len(o.data.vertices) for o in obs}
        for o in obs:
            o.update_from_editmode()
            before[o.name] = len(o.data.vertices)
        _kit_op("mesh.poke")
        if off.length > 0.0:
            for o in obs:
                bm = bmesh.from_edit_mesh(o.data)
                bm.verts.ensure_lookup_table()
                if v["space"] == "Local":
                    d = off
                else:       # world: the offset in world units, whatever the object's scale
                    d = o.matrix_world.inverted_safe().to_3x3() @ off
                for vert in bm.verts[before[o.name]:]:
                    vert.co += d
                bmesh.update_edit_mesh(o.data)
    finally:
        if not was_edit:
            bpy.ops.object.mode_set(mode='OBJECT')
    return {'FINISHED'}


# --- Curves -------------------------------------------------------------------------------------------------------

def _run_dup_surface_curves(context, v):
    from . import curves_207 as c207
    from . import surfaces_maya, surfaces_math as sm
    from .curves_maya import MCurve, _new_curve_object
    from . import naming
    jobs = []
    if context.mode == 'EDIT_SURFACE':
        got = surfaces_maya._picked_lines(context)
        if got is not None:
            ob, s, direction, ts = got[:4]
            jobs.append((ob, s, [(direction, t) for t in ts]))
    else:
        want = {"U": ("U",), "V": ("V",), "Both": ("U", "V")}[v["isoparms"]]
        for ob in [o for o in c207.selection_order(context) if o.type == 'SURFACE' and o.data.splines]:
            s = surfaces_maya.read_surface(ob)
            jobs.append((ob, s, [(d, t) for d, t in sm.visible_isoparms(s) if d in want]))
    _object_mode()
    made = []
    for ob, s, lines in jobs:
        for direction, t in lines:
            cr = sm.isoparm(s, direction, t)
            new = _new_curve_object(context, "duplicatedCurve",
                                    [MCurve(cr.cvs, cr.knots, cr.degree, periodic=cr.periodic)], select=False)
            naming.apply_maya_name(new, "duplicatedCurve")
            if v["group"]:
                _parent_keep(new, ob)
            made.append(new)
    _need(made, "Select a surface (or CVs of one of its rows / columns)")
    _select(context, made)
    return {'FINISHED'}


def _run_dup_patch(context, v):
    if context.mode != 'EDIT_SURFACE':
        raise RuntimeError("Select surface CVs of the patches to duplicate.")
    src = context.edit_object
    before = {o.name for o in context.view_layer.objects}
    _kit_op("allset.duplicate_nurbs_patch")
    made = _new_objects(context, before)
    if v["group"] and src is not None:
        for o in made:
            _parent_keep(o, src)
    return {'FINISHED'}


_CONT = ("Position", "Tangent", "Curvature")


def align_curves(a, b, continuity="Tangent", position="First", tangent="First", scale_first=1.0,
                 scale_second=1.0):
    """Maya Align Curves on two open curves' CV lists (world): the closest pair of ends meets (``position`` First: a
    moves onto b, Second: b onto a, Both: halfway); with Tangent continuity the ``tangent`` curve's end leg turns to
    continue the other's, its length times that curve's tangent scale. Returns (a CVs, b CVs)."""
    a = [Vector(p) for p in a]
    b = [Vector(p) for p in b]
    ends = [(i, j) for i in (0, -1) for j in (0, -1)]
    ia, ib = min(ends, key=lambda e: ((a[e[0]] - b[e[1]]).length, ends.index(e)))
    t = b[ib] - a[ia]
    wa = {"First": 1.0, "Second": 0.0, "Both": 0.5}[position]
    a = [p + t * wa for p in a]
    b = [p - t * (1.0 - wa) for p in b]
    if continuity != "Position":
        na, nb = (1 if ia == 0 else -2), (1 if ib == 0 else -2)
        if tangent == "First":
            inward = (b[nb] - b[ib]).normalized()
            leg = (a[na] - a[ia]).length * scale_first
            a[na] = a[ia] - inward * leg
        else:
            inward = (a[na] - a[ia]).normalized()
            leg = (b[nb] - b[ib]).length * scale_second
            b[nb] = b[ib] - inward * leg
    return [tuple(p) for p in a], [tuple(p) for p in b]


def _run_align_curves(context, v):
    from . import curves_maya
    from .curves_207 import selection_order
    if v["continuity"] == "Curvature":
        raise RuntimeError("Align Curves: Curvature continuity is not in the kit (Position or Tangent)")
    _object_mode()
    obs = [o for o in selection_order(context) if o.type == 'CURVE' and o.data.splines]
    if len(obs) < 2:
        raise RuntimeError("Select two curves")
    a, b = obs[0], obs[1]
    if v["keep_originals"]:
        c = _cmds()
        a = bpy.data.objects[c.duplicate(a.name)[0]]
        b = bpy.data.objects[c.duplicate(b.name)[0]]
    ca = curves_maya.maya_curve(a, world=True)
    cb = curves_maya.maya_curve(b, world=True)
    if ca.periodic or cb.periodic or len(ca.cvs) < 2 or len(cb.cvs) < 2:
        raise RuntimeError("Align works on open curves")
    na, nb = align_curves(ca.cvs, cb.cvs, v["continuity"], v["position"], v["tangent"], v["scale_first"],
                          v["scale_second"])
    curves_maya.set_maya_curve(a, curves_maya.MCurve(na, ca.knots, ca.degree, ca.weights), world=True)
    curves_maya.set_maya_curve(b, curves_maya.MCurve(nb, cb.knots, cb.degree, cb.weights), world=True)
    context.view_layer.update()
    if v["attach"]:
        _cmds().attachCurve(a.name, b.name, replaceOriginal=True)
        _select(context, [a])
    else:
        _select(context, [b])
    return {'FINISHED'}


_FIND = ("In 2D and 3D", "In 3D only", "Use direction")
_DIRECTION = ("X", "Y", "Z", "Active view", "Free")


def _view_dir(context):
    from .option_windows_uifix_c import view_direction
    return Vector(_cmds().from_maya(view_direction(context)))


def _intersect_direction(context, v):
    """The projection direction (Blender axes) of Find intersections, or None for 3D only."""
    if v["find"] == "In 3D only":
        return None
    if v["find"] == "In 2D and 3D" or v["direction"] == "Active view":
        return _view_dir(context)
    if v["direction"] == "Free":
        d = Vector(v["vector"])
        if scene_axes.yup():
            d = Vector(scene_axes.from_yup(d))
    else:
        d = Vector(_cmds().from_maya([1.0 if a == v["direction"] else 0.0 for a in "XYZ"]))
    if d.length < 1e-12:
        raise RuntimeError("Intersect Curves: the direction is zero")
    return d.normalized()


def _flatten_curve(c, d):
    """Curve (cvs, knots, degree, weights) projected along ``d`` onto the plane through the origin."""
    cvs, knots, degree, weights = c
    return [tuple(Vector(p) - d * Vector(p).dot(d)) for p in cvs], knots, degree, weights


def _run_intersect_curves(context, v):
    from . import curves_math as cm, units
    from .curves_207 import _locator, selection_order, _select as sel
    from .curves_maya import read_spline
    _object_mode()
    obs = [o for o in selection_order(context) if o.type == 'CURVE' and o.data.splines]
    if len(obs) < 2:
        raise RuntimeError("Select two or more curves")
    d = _intersect_direction(context, v)
    tol = (v["tolerance"] if v["use_tolerance"] == "Local" else 0.01) * units.maya_unit()
    cur = {o: read_spline(o.data.splines[0], o.matrix_world) for o in obs}
    hits = {o: [] for o in obs}
    pairs = [(a, obs[-1]) for a in obs[:-1]] if v["intersect"] == "With last curve only" else \
        [(a, b) for i, a in enumerate(obs) for b in obs[i + 1:]]
    for a, b in pairs:
        ma, mb = cur[a].math(), cur[b].math()
        if d is not None:
            ma, mb = _flatten_curve(ma, d), _flatten_curve(mb, d)
        for ua, ub in cm.intersections(ma, mb, tol=tol):
            hits[a].append(ua)
            hits[b].append(ub)
    made = []
    size = 0.2 * units.maya_unit()
    for o in obs:
        for u in sorted(hits[o]):
            made.append(_locator(context, o, Vector(cm.evaluate(*cur[o].math()[:3], u, cur[o].weights)), size))
    _need(made, "The selected curves don't intersect")
    sel(context, made)
    return {'FINISHED'}


def _run_cv_hardness(context, v):
    from .curves_207 import _selected_range
    if context.mode != 'EDIT_CURVE':
        raise RuntimeError("Select a CV away from the curve ends")
    picks = []
    for ob in context.objects_in_mode_unique_data:
        if ob.type != 'CURVE':
            continue
        for sp in ob.data.splines:
            rng = _selected_range(sp)
            if rng is not None and sp.type != 'BEZIER':
                picks.append((ob, rng[1]))
                break
    _object_mode()
    _need(picks, "Select a CV away from the curve ends")
    c = _cmds()
    made = []
    for ob, cv in picks:
        out = c.hardenPointCurve(f"{ob.name}.cv[{cv}]", multiplicity=-1, replaceOriginal=not v["keep_original"])
        made.append(bpy.data.objects.get(out[0]) or ob)
    if v["keep_original"]:
        _select(context, made)
    else:
        _select(context, [ob for ob, _cv in picks])
        bpy.ops.object.mode_set(mode='EDIT')
    return {'FINISHED'}


# --- Surfaces -----------------------------------------------------------------------------------------------------

def _run_planar(context, v):
    before = {o.name for o in context.view_layer.objects}
    _kit_op("allset.surface_planar")
    made = _new_objects(context, before)
    if v["output"] == "Polygons":
        _to_polygons(context, made)
    return {'FINISHED'}


# Maya's bevel profile measured at width 0.1 / depth 0.1 (command_line/cmds_curve_ops2._BEVEL_PROFILE): the bevel
# steps out to the full width over the depth
_BEVEL_STEPS = ((0.0, 0.0), (0.231255, 0.23125), (0.462497, 0.4625), (0.731251, 0.73125), (1.0, 1.0))


def bevel_profile(width, depth, extrude, at_start=True, at_end=True):
    """(outward offset, height) rows of a Bevel Plus solid, front to back: the start bevel (stepping out to
    ``width`` over ``depth``), the extrusion, the end bevel back in; a side without a bevel starts / ends at the full
    width."""
    rows = []
    if at_start:
        rows += [(w * width, h * depth) for w, h in _BEVEL_STEPS]
    else:
        rows.append((width, 0.0))
    z = rows[-1][1] + extrude
    rows.append((width, z))
    if at_end:
        rows += [(w * width, z + (1.0 - h) * depth) for w, h in reversed(_BEVEL_STEPS[:-1])]
    return rows


def bevel_solid(c, k, rows, cap_start=True, cap_end=True):
    """(verts, faces) of a Bevel Plus solid of closed MCurve ``c`` along ``rows`` (``bevel_profile``)."""
    from ..command_line import cmds_curve_ops2 as co2
    from ..command_line import cmds_curve_ops as _co
    cm = co2._ops()[2]
    lo, hi = _co._domain(c)
    brk = sorted({x for x in c.knots if lo - 1e-12 <= x <= hi + 1e-12})
    us = [a + (b - a) * i / co2._BEVEL_SAMPLES for a, b in zip(brk, brk[1:]) for i in range(co2._BEVEL_SAMPLES)]
    pts = [Vector(cm.evaluate(c.cvs, c.knots, c.degree, u, c.weights)) for u in us]
    n = len(pts)
    normal = Vector()
    for p, q in zip(pts, pts[1:] + pts[:1]):
        normal += p.cross(q)
    normal = normal.normalized() if normal.length > 1e-12 else Vector((0.0, 0.0, 1.0))
    centre = sum(pts, Vector()) / n
    outs = []
    for i, p in enumerate(pts):
        t = (pts[(i + 1) % n] - pts[i - 1]).normalized()
        o = t.cross(normal).normalized()
        if o.dot(p - centre) < 0:
            o = -o
        outs.append(o)
    verts = [tuple(p + o * (w * k) + normal * (h * k)) for w, h in rows for p, o in zip(pts, outs)]
    faces = [list(reversed(range(n)))] if cap_start else []
    for r in range(len(rows) - 1):
        a, b = r * n, (r + 1) * n
        faces += [[a + i, a + (i + 1) % n, b + (i + 1) % n, b + i] for i in range(n)]
    last = (len(rows) - 1) * n
    if cap_end:
        faces.append(list(range(last, last + n)))
    return verts, faces


def _run_bevel_plus(context, v):
    from ..command_line import cmds_curve_ops as _co
    from . import naming, scene_axes as sa
    _object_mode()
    obs = [o for o in _cmds()._selection() if o.type == 'CURVE']
    _need(obs, "Select closed curves.")
    rows = bevel_profile(v["width"], v["depth"], v["extrude"], v["bevel_start"], v["bevel_end"])
    made = []
    for ob in obs:
        c = _co._curve(ob)
        if not c.periodic and (Vector(c.cvs[0]) - Vector(c.cvs[-1])).length > 1e-6:
            continue
        verts, faces = bevel_solid(c, _co._k(), rows, v["cap_start"], v["cap_end"])
        me = bpy.data.meshes.new("bevelPolygonShape")
        me.from_pydata(verts, [], faces)
        me.update()
        new = bpy.data.objects.new("bevelPolygon", me)
        sa.new_object(new)
        (context.collection or context.scene.collection).objects.link(new)
        naming.apply_maya_name(new, "bevelPolygon")
        made.append(new)
    _need(made, "Select closed curves.")
    _select(context, made)
    return {'FINISHED'}


def _boundaries(s):
    """[(direction, t)] of a surface's open boundary isoparms."""
    out = []
    for direction, (a, b), periodic in (("U", s.domain_u(), s.periodic_u), ("V", s.domain_v(), s.periodic_v)):
        if not periodic:
            out += [(direction, a), (direction, b)]
    return out


def closest_boundaries(sa, sb):
    """The pair of boundary isoparms (one per surface) closest together: ((dir, t), (dir, t))."""
    from . import surfaces_math_tools as t

    def mid(s, d, tt):
        e = t.edge_line(s, d, tt)
        pts = [Vector(p) for p in e[0]]
        return sum(pts, Vector()) / len(pts), pts
    best = None
    for da, ta in _boundaries(sa):
        ma, pa = mid(sa, da, ta)
        for db, tb in _boundaries(sb):
            mb, pb = mid(sb, db, tb)
            ends = min((pa[0] - pb[0]).length + (pa[-1] - pb[-1]).length,
                       (pa[0] - pb[-1]).length + (pa[-1] - pb[0]).length)
            key = (ma - mb).length + ends
            if best is None or key < best[0]:
                best = (key, (da, ta), (db, tb))
    if best is None:
        raise RuntimeError("Select two open NURBS surfaces")
    return best[1], best[2]


def _two_surfaces(context, cmd):
    _object_mode()
    obs = [o for o in _ordered(context) if o.type == 'SURFACE' and o.data.splines]
    if len(obs) != 2:
        raise RuntimeError(f"{cmd}: select two NURBS surfaces")
    return obs


def _iso(ob, d, t):
    return f"{ob.name}.{d.lower()}[{t:.10g}]"


def _run_align_surfaces(context, v):
    from ..command_line import cmds_srf_ops as so
    a, b = _two_surfaces(context, "alignSurface")
    c = _cmds()
    if v["keep_originals"]:
        a = bpy.data.objects[c.duplicate(a.name)[0]]
        b = bpy.data.objects[c.duplicate(b.name)[0]]
    (da, ta), (db, tb) = closest_boundaries(so._surf(a), so._surf(b))
    pct = {"First": 1, "Second": 2, "Both": 3}[v["position"]]
    c.alignSurface(_iso(a, da, ta), _iso(b, db, tb), positionalContinuityType=pct)
    if v["attach"]:
        c.attachSurface(a.name, b.name, replaceOriginal=True)
    return {'FINISHED'}


def _selected_surface_cvs(context):
    """Maya names (srf.cv[u][v]) of the CVs selected on the surfaces in edit mode."""
    out = []
    obs = list(getattr(context, "objects_in_mode_unique_data", None) or ()) if context.mode == 'EDIT_SURFACE' else []
    _object_mode()
    for ob in obs:
        if ob.type != 'SURFACE' or not ob.data.splines:
            continue
        sp = ob.data.splines[0]
        nu = sp.point_count_u
        for k, p in enumerate(sp.points):
            if p.select:
                out.append(f"{ob.name}.cv[{k % nu}][{k // nu}]")
    return out


def _run_stitch_points(context, v):
    cvs = _selected_surface_cvs(context)
    if len(cvs) < 2:
        raise RuntimeError("stitchSurfacePoints: select two or more surface CVs")
    _cmds().stitchSurfacePoints(*cvs, equalWeight=v["equal_weights"], constructionHistory=True)
    return {'FINISHED'}


def _run_freeform_fillet(context, v):
    from ..command_line import cmds_srf_ops as so
    if v["output"] == "Bezier":
        raise RuntimeError("Freeform Fillet: Output geometry Bezier is not in the kit (NURBS or Polygons)")
    a, b = _two_surfaces(context, "freeFormFillet")
    (da, ta), (db, tb) = closest_boundaries(so._surf(a), so._surf(b))
    out = _cmds().freeFormFillet(_iso(a, da, ta), _iso(b, db, tb), depth=v["depth"], bias=v["bias"],
                                 constructionHistory=True)
    if v["output"] == "Polygons":
        _to_polygons(context, [bpy.data.objects[out[0]]])
    return {'FINISHED'}


# --- UV > Auto Seams ------------------------------------------------------------------------------------------------

def _run_auto_seams(context, v):
    return _kit_op("allset.uv_auto_seams", seams='SELECT' if v["seams"] == "Select" else 'CUT',
                   method='HARD_EDGES' if v["method"] == "Cut along hard edges" else 'AUTOMATIC')


# --- Modify > Convert: subdivision surfaces ----------------------------------------------------------------------
# The kit's subdivision surface is a mesh with a Subdivision Surface modifier (``SUBDIV``) marked as Maya's subdiv
# shape; Subdiv to Polygons applies it.

SUBDIV = "subdiv"
SUBDIV_PROP = "allset_subdiv_surface"


def _edges_per_vertex(me):
    count = [0] * len(me.vertices)
    for e in me.edges:
        for i in e.vertices:
            count[i] += 1
    return max(count, default=0)


def to_subdiv(context, ob, v):
    """A mesh (or a NURBS surface, made a mesh first) as the kit's subdivision surface; returns the object."""
    if v["keep_original"]:
        new = ob.copy()
        new.data = ob.data.copy()
        for coll in ob.users_collection:
            coll.objects.link(new)
        ob = new
    if ob.type == 'SURFACE':
        _select(context, [ob])
        bpy.ops.object.convert(target='MESH')
    me = ob.data
    if len(me.polygons) > v["max_faces"]:
        raise RuntimeError(f"{ob.name} has {len(me.polygons)} faces: more than the Maximum base mesh faces "
                           f"({v['max_faces']})")
    if _edges_per_vertex(me) > v["max_edges"]:
        raise RuntimeError(f"{ob.name} has a vertex with more than {v['max_edges']} edges (Maximum edges per vertex)")
    md = ob.modifiers.get(SUBDIV) or ob.modifiers.new(SUBDIV, 'SUBSURF')
    md.levels = md.render_levels = 1
    ob[SUBDIV_PROP] = True
    return ob


def _run_to_subdiv(kind):
    def run(context, v):
        _object_mode()
        obs = [o for o in _ordered(context) if o.type == kind]
        _need(obs, "Select polygon meshes." if kind == 'MESH' else "Select NURBS surfaces.")
        made = [to_subdiv(context, o, v) for o in obs]
        _select(context, made)
        return {'FINISHED'}
    return run


def _subdiv_mod(ob):
    return next((m for m in reversed(ob.modifiers) if m.type == 'SUBSURF'), None) if ob.type == 'MESH' else None


def _run_subdiv_to_polygons(context, v):
    _object_mode()
    obs = [o for o in _ordered(context) if _subdiv_mod(o) is not None]
    _need(obs, "Select subdivision surfaces (meshes with a Subdivision Surface modifier).")
    if v["method"] in ("Polygon count", "Vertices"):
        raise RuntimeError(f"Subdiv to Polygons: Tessellation method {v['method']} is not in the kit "
                           "(Uniform or Adaptive)")
    level = v["level"] if v["method"] == "Uniform" else v["divisions"]
    made = []
    for ob in obs:
        if v["original"] != "Replace":
            new = ob.copy()
            new.data = ob.data.copy()
            for coll in ob.users_collection:
                coll.objects.link(new)
            if v["original"] == "Hide":
                ob.hide_set(True)
            target = new
        else:
            target = ob
        md = _subdiv_mod(target)
        md.levels = md.render_levels = level
        _select(context, [target])
        bpy.ops.object.modifier_apply(modifier=md.name)
        if SUBDIV_PROP in target:
            del target[SUBDIV_PROP]
        made.append(target)
    _select(context, made)
    return {'FINISHED'}


# --- Deform > Blend Shape > Swap ----------------------------------------------------------------------------------

def _run_swap_blend_shape(context, v):
    _object_mode()
    targets = [o for o in _ordered(context) if o.type == 'MESH']
    if len(targets) != 2:
        raise RuntimeError("Select the two target objects to swap.")
    names = [o.name for o in targets]
    keys = [k for k in bpy.data.shape_keys if all(n in k.key_blocks for n in names)]
    if v["specify"]:
        keys = [k for k in keys if k.name == v["node"]]
    if not keys:
        raise RuntimeError("No blend shape node has both selected targets.")
    for key in keys:
        base = key.user
        obs = [o for o in bpy.data.objects if o.data is base]
        if not obs:
            continue
        ob = obs[0]
        blocks = key.key_blocks
        ia, ib = sorted(blocks.find(n) for n in names)
        with context.temp_override(object=ob, active_object=ob):
            ob.active_shape_key_index = ib
            for _ in range(ib - ia):
                bpy.ops.object.shape_key_move(type='UP')
            ob.active_shape_key_index = ia + 1
            for _ in range(ib - ia - 1):
                bpy.ops.object.shape_key_move(type='DOWN')
    return {'FINISHED'}


# --- Modify > Asset > Publish Attributes --------------------------------------------------------------------------

_PUBLISH = ("Selected channel box attributes", "All keyable", "Incoming connections", "Selected Attributes")
_PUB_NAME = ("Add a number to make unique", "Prefix with node name", "Prefix with custom string", "Custom name")
_LONG = {"tx": "translateX", "ty": "translateY", "tz": "translateZ", "rx": "rotateX", "ry": "rotateY",
         "rz": "rotateZ", "sx": "scaleX", "sy": "scaleY", "sz": "scaleZ", "v": "visibility"}


def _publish_attrs(context, c, node, how):
    if how == "Selected channel box attributes":
        from ..ui.cb_keys import CUSTOM_PREFIX
        from ..ui.cb_selection import selected_channels
        out = []
        for key in selected_channels(context):
            if key in _LONG:
                out.append(_LONG[key])
            elif key.startswith(CUSTOM_PREFIX):
                out.append(key[len(CUSTOM_PREFIX):])
        return out
    if how == "All keyable":
        return list(c.listAttr(node, keyable=True) or [])
    if how == "Incoming connections":
        return [a for a in (c.listAttr(node, keyable=True) or [])
                if c.listConnections(f"{node}.{a}", source=True, destination=False)]
    raise RuntimeError("Publish Attributes: Selected Attributes reads the Attribute Editor's selection, which the kit "
                       "doesn't have: use Selected channel box attributes")


def _run_publish_attributes(context, v):
    from ..command_line import cmds_cov15_ops as pub
    c = _cmds()
    done = 0
    for asset, node in pub._selected_members("PublishAttributes"):
        taken = set(c.container(asset, query=True, publishName=True) or [])
        for attr in _publish_attrs(context, c, node, v["publish"]):
            name = {"Prefix with node name": f"{node}_{attr}",
                    "Prefix with custom string": f"{v['custom']}_{attr}",
                    "Custom name": v["custom"] or attr}.get(v["name"], attr)
            base, n = name, 1
            while name in taken:            # a published name is unique on its asset: a number added
                name = f"{base}{n}"
                n += 1
            c.container(asset, edit=True, publishAndBind=[f"{node}.{attr}", name])
            taken.add(name)
            done += 1
    if not done:
        raise RuntimeError("Publish Attributes: no attributes to publish")
    return {'FINISHED'}


# --- nConstraint ------------------------------------------------------------------------------------------------

def _runtime(name):
    def run(context, v):
        return getattr(_cmds(), name)()       # works on the selected nCloth vertices / objects
    return run


_SETS = "Use Sets (members kept as vertex groups)"


# --- the windows ----------------------------------------------------------------------------------------------------

_TOL = "Use tolerance: Global / Local, Tolerance (the kit's result is exact)"
_TOLS = "Use tolerance, Positional tolerance, Tangent tolerance (the kit's result is exact)"
_CB = "Close"

WINDOWS = [
    # File / Edit
    Window("archive", "Archive Scene Options", "Archive and Close", "File/Archive Scene", ("file.pack_all", {}), [],
           lambda context, v: _kit_op("file.pack_all"), apply_text="Archive",
           missing=("Include external files of unloaded references (Blender packs the files into the scene)",)),
    Window("transfer_values", "Transfer Attributes Values Options", "Apply and Close",
           "Edit/Transfer Attribute Values", ("allset.transfer_values", {}), [
               F("from_channel_box", "", "bool", False, text="From channel box", heading="Attributes:"),
               F("copy_values", "Values:", "bool", True),
               F("in_connections", "In connections:", "bool", False),
               F("in_mode", "", "enum", "Share with source", items=_IN_CONN),
           ], _run_transfer_values,
           enabled=lambda vals, name: name != "in_mode" or vals["in_connections"],
           missing=("Out connections", "Transfer parent/child relationships (assets)",
                       "Rename target asset")),
    # Create
    Window("sweep_mesh", "Sweep Mesh Options", "Apply and Close", "Create/Sweep Mesh", ("allset.sweep_mesh", {}),
           [], lambda context, v: _kit_op("allset.sweep_mesh"),
           missing=("Sweep Mesh Creator node: One node for multiple curves (the kit makes one sweep per curve)",)),
    # Select
    Window("surface_border", "Select Surface Border Options", "Select", "Select/Surface Border",
           ("allset.select_surface_border", {}), [
               F("first_u", "", "bool", True, text="Select first U"),
               F("last_u", "", "bool", True, text="Select last U"),
               F("first_v", "", "bool", True, text="Select first V"),
               F("last_v", "", "bool", True, text="Select last V"),
           ], _run_surface_border),
    # Modify
    Window("bake_pivot", "Bake Pivot Options", "Bake Pivot", "Modify/Bake Pivot", ("allset.bake_pivot", {}), [
        F("bake", "Bake Pivot:", "enum", "Position and Orientation",
          items=("Position", "Orientation", "Position and Orientation")),
    ], _run_bake_pivot),
    Window("replace_objects", "Replace Objects Options", "Replace Objects", "Modify/Replace Objects",
           ("allset.replace_objects", {}), [
               F("rotate", "", "bool", True, text="Rotate", heading="Attributes to Copy:"),
               F("scale", "", "bool", True, text="Scale"),
               F("copy", "Type of Copy:", "enum", "Copy", items=("Copy", "Instance", "Reference")),
               F("keep_last", "", "bool", True, text="Keep last selected object"),
           ], _run_replace_objects),
    Window("polygons_to_subdiv", "Convert NURBS/Polygons to Subdiv Options", "Create",
           "Modify/Convert/Polygons to Subdiv", [
               F("max_faces", "Maximum base mesh faces:", "int", 1000, lo=1, hi=100000),
               F("max_edges", "Maximum edges per vertex:", "int", 32, lo=3, hi=256),
               F("keep_original", "", "bool", False, text="Keep original"),
           ], _run_to_subdiv('MESH'),
           missing=("Subdivision surface mode: Standard / Proxy object (a Subdivision Surface modifier)",)),
    Window("nurbs_to_subdiv", "Convert NURBS/Polygons to Subdiv Options", "Create",
           "Modify/Convert/NURBS to Subdiv", [
               F("max_faces", "Maximum base mesh faces:", "int", 1000, lo=1, hi=100000),
               F("max_edges", "Maximum edges per vertex:", "int", 32, lo=3, hi=256),
               F("keep_original", "", "bool", False, text="Keep original"),
           ], _run_to_subdiv('SURFACE'),
           missing=("Subdivision surface mode: Standard / Proxy object (a Subdivision Surface modifier)",)),
    Window("subdiv_to_polygons", "Convert Subdiv to Polygons Options", "Convert",
           "Modify/Convert/Subdiv to Polygons", [
               F("method", "Tessellation method:", "enum", "Adaptive",
                 items=("Uniform", "Adaptive", "Polygon count", "Vertices")),
               F("level", "Level:", "int", 0, lo=0, hi=6),
               F("divisions", "Divisions per face:", "int", 1, lo=0, hi=6),
               F("original", "Original object:", "enum", "Replace", items=("Replace", "Hide", "Show")),
           ], _run_subdiv_to_polygons,
           enabled=lambda vals, name: (name != "level" or vals["method"] == "Uniform")
           and (name != "divisions" or vals["method"] == "Adaptive"),
           missing=("Maximum number polygons (Polygon count / Vertices methods)",
                    "Share UVs: on (Blender keeps the UVs)")),
    # Windows
    Window("hypergraph", "Hyper Graph Options (DAG)", "Apply and Close",
           "Windows/General Editors/Hypergraph: Hierarchy", ("allset.hypergraph", {}), [],
           lambda context, v: _kit_op("allset.hypergraph"),
           missing=("Open Hypergraph: Create new Hypergraph panel / Use the first one (one Hypergraph window)",)),
    # Mesh
    Window("subdiv_proxy", "Subdiv Proxy Options", "Smooth", "Mesh/Smooth Proxy/Subdiv Proxy",
           ("allset.smooth_proxy", {"action": 'CREATE'}), [
               F("shader", "Subdiv Proxy Shader", "enum", "Transparent", items=("Remove", "Keep", "Transparent")),
               F("transparency", "Subdiv Proxy Transparency", "float", 0.75, lo=0.0, hi=1.0),
               F("renderable", "", "bool", True, text="Subdiv Proxy Renderable"),
           ], _run_subdiv_proxy,
           enabled=lambda vals, name: name != "transparency" or vals["shader"] == "Transparent",
           missing=("Inherit Smooth Mesh Preview", "Subdivision Method: Exponential, Division Levels 1 (one "
                       "Catmull-Clark level)", "Subdivision type / Vertex Boundary / UV Boundary Smoothing / "
                       "Propagate UV Corners / Smooth Triangles / Crease Method (Maya Catmull-Clark rules)",
                       "Mirror Behavior / Mirror Direction / Merge Vertex Tolerance: None",
                       "Share Transform Node", "Toggle Subdiv Proxy", "Subdiv Proxy In Layer / Smooth Mesh In Layer / Smooth Layer Display")),
    Window("unmirror_proxy", "Remove Subdiv Proxy Mirror Options", "Remove Mirror",
           "Mesh/Smooth Proxy/Remove Subdiv Proxy Mirror", ("allset.smooth_proxy", {"action": 'UNMIRROR'}), [
               F("direction", "Mirror direction:", "enum", "+X", items=_DIRS),
           ], _run_unmirror),
    # Edit Mesh
    Window("poke", "Poke Face Options", "Poke Face", "Edit Mesh/Poke",
           ("allset.noted", {"op": "mesh.poke"}), [
               F("offset", "Vertex offset:", "vec3", (0.0, 0.0, 0.0)),
               F("space", "Offset space:", "enum", "World (ignore scaling on objects)",
                    items=("World (ignore scaling on objects)", "Local")),
           ], _run_poke),
    # Curves
    Window("dup_surface_curves", "Duplicate Surface Curves Options", "Duplicate", "Curves/Duplicate Surface Curves",
           ("allset.duplicate_surface_curves", {}), [
               F("group", "", "bool", False, text="Group with original"),
               F("isoparms", "Visible surface isoparms:", "enum", "Both", items=("U", "V", "Both")),
           ], _run_dup_surface_curves),
    Window("align_curves", "Align Curves Options", "Align", "Curves/Align", ("allset.curve_align", {}), [
        F("attach", "", "bool", False, text="Attach"),
        F("continuity", "Continuity:", "enum", "Tangent", items=_CONT),
        F("position", "Modify position:", "enum", "First", items=("First", "Second", "Both")),
        F("tangent", "Modify tangent:", "enum", "First", items=("First", "Second")),
        F("scale_first", "Tangent scale first:", "float", 1.0, lo=0.0, hi=10.0),
        F("scale_second", "Tangent scale second:", "float", 1.0, lo=0.0, hi=10.0),
        F("keep_originals", "", "bool", False, text="Keep originals"),
    ], _run_align_curves,
        enabled=lambda vals, name: name not in ("tangent", "scale_first", "scale_second")
        or vals["continuity"] != "Position",
        missing=("Multiple knots: Keep (the attached curve keeps the joint knot)", "Modify boundary (Curvature continuity)", "Curvature scale first / Curvature scale second "
                 "(Curvature continuity is not in the kit)")),
    Window("intersect_curves", "Intersect Curves Options", "Intersect", "Curves/Intersect",
           ("allset.curve_intersect", {}), [
               F("find", "Find intersections:", "enum", "Use direction", items=_FIND),
               F("direction", "Direction:", "enum", "Active view", items=_DIRECTION),
               F("vector", "Direction:", "vec3", (0.6247, 0.4685, 0.6247)),
               F("intersect", "Intersect:", "enum", "All curves", items=("All curves", "With last curve only")),
               F("use_tolerance", "Use tolerance:", "enum", "Local", items=("Global", "Local")),
               F("tolerance", "Tolerance:", "float", 0.01, lo=0.0, hi=1.0),
           ], _run_intersect_curves,
           enabled=lambda vals, name: (name != "direction" or vals["find"] == "Use direction")
           and (name != "vector" or (vals["find"] == "Use direction" and vals["direction"] == "Free"))
           and (name != "tolerance" or vals["use_tolerance"] == "Local")),
    Window("cv_hardness", "CV Hardness Options", "Harden", "Curves/CV Hardness", ("allset.curve_cv_hardness", {}), [
        F("keep_original", "", "bool", False, text="Keep original"),
    ], _run_cv_hardness, missing=("Multiplicity: Off (Full only: the kit can't smooth a hardened CV back)",)),
    Window("fit_bspline", "Fit B-Spline Options", "Fit B-Spline", "Curves/Fit B-spline",
           ("allset.curve_fit_bspline", {}), [], lambda context, v: _kit_op("allset.curve_fit_bspline"),
           missing=("Use tolerance: Global / Local (the kit's curve passes through the CVs exactly)",)),
    # Surfaces
    Window("planar", "Planar Trim Surface Options", "Planar Trim", "Surfaces/Planar", ("allset.surface_planar", {}),
           [F("output", "Output geometry:", "enum", "NURBS", items=("NURBS", "Polygons"))], _run_planar,
           missing=("Degree: Linear / Cubic (the kit's planar surface is a filled curve, flat either way)",
                       "Curve range: Partial (the whole curve is used)")),
    Window("bevel_plus", "Bevel Plus Options", "Bevel", "Surfaces/Bevel Plus", ("allset.bevel_plus", {}), [
        F("bevel_start", "", "bool", True, text="At start", heading="Create bevel:"),
        F("bevel_end", "", "bool", True, text="At end"),
        F("width", "Bevel width:", "float", 0.1, lo=0.0, hi=10.0),
        F("depth", "Bevel depth:", "float", 0.1, lo=0.0, hi=10.0),
        F("extrude", "Extrude distance:", "float", 0.25, lo=0.0, hi=10.0),
        F("cap_start", "", "bool", True, text="At start", heading="Create cap:"),
        F("cap_end", "", "bool", True, text="At end"),
    ], _run_bevel_plus,
        missing=("Attach surfaces (one polygon solid)", "Bevel inside curves / Inner bevel style: Same as outer style "
                 "(outer curves only)",
                 _TOL)),
    Window("dup_patch", "Duplicate NURBS Patches Options", "Duplicate", "Surfaces/Duplicate NURBS Patch",
           ("allset.duplicate_nurbs_patch", {}), [
               F("group", "", "bool", False, text="Group with original"),
           ], _run_dup_patch),
    Window("align_surfaces", "Align Surfaces Options", "Align", "Surfaces/Align", [
        F("attach", "", "bool", False, text="Attach"),
        F("position", "Modify position:", "enum", "First", items=("First", "Second", "Both")),
        F("keep_originals", "", "bool", False, text="Keep originals"),
    ], _run_align_surfaces,
        missing=("Multiple knots: Keep (the attached surface keeps the joint knot)", "Continuity: Tangent / Curvature (positional only: the boundaries meet)",
                 "Modify boundary / Modify tangent / Tangent scale first / Tangent scale second / Curvature scale "
                 "first / Curvature scale second", "Isoparms: the closest boundaries of the two selected surfaces")),
    Window("stitch_points", "Stitch Surface Points Options", "Stitch", "Surfaces/Stitch/Stitch Surface Points", [
        F("equal_weights", "", "bool", True, text="Assign equal weights"),
    ], _run_stitch_points, missing=("Keep original", "Cascade stitch node")),
    Window("freeform_fillet", "Freeform Fillet Options", "Fillet", "Surfaces/Surface Fillet/Freeform Fillet", [
        F("bias", "Bias:", "float", 0.0, lo=-1.0, hi=1.0),
        F("depth", "Depth:", "float", 0.5, lo=0.0, hi=1.0),
        F("output", "Output geometry:", "enum", "NURBS", items=("NURBS", "Polygons", "Bezier")),
    ], _run_freeform_fillet,
        missing=(_TOLS, "Isoparms: the closest boundaries of the two selected surfaces")),
    Window("publish_attributes", "Publish Attribute Options", "Apply and Close", "Modify/Asset/Publish Attributes", [
        F("publish", "Publish:", "enum", "Selected channel box attributes", items=_PUBLISH),
        F("name", "Attribute name:", "enum", "Add a number to make unique", items=_PUB_NAME),
        FString("custom", "Custom string:", ""),
    ], _run_publish_attributes,
        enabled=lambda vals, name: name != "custom" or vals["name"] in ("Prefix with custom string", "Custom name")),
    # Deform
    Window("swap_blend_shape", "Swap Blend Shape Target Options", "Apply and Close", "Deform/Blend Shape#2/Swap", [
        F("specify", "Specify node:", "bool", False),
        FString("node", "BlendShape node:", ""),
    ], _run_swap_blend_shape, enabled=lambda vals, name: name != "node" or vals["specify"],
        missing=("Existing nodes (type the blend shape node's name)",)),
    # UV
    Window("auto_seams", "Auto Seams Options", "Auto Seams", "UV/Auto Seams", ("allset.uv_auto_seams", {}), [
        F("seams", "Seams:", "enum", "Cut", items=("Cut", "Select")),
        F("method", "Method:", "enum", "Automatic", items=("Automatic", "Cut along hard edges")),
    ], _run_auto_seams, missing=("Fix non-manifold geometry", "Shell Splitting Tolerance", "Connect Holes")),
    # nParticles / Fluids / nHair / nCache / Effects: the kit's own commands with Maya's default results
    Window("instancer", "Particle Instancer Options", "Create", "nParticles/Instancer", ("allset.fx_instancer", {}),
           [], lambda context, v: _kit_op("allset.fx_instancer"),
           missing=("Particle instancer name / Rotation units / Rotation order / Level of detail / Cycle / "
                       "Cycle step units / Cycle step size / Allow all data types / Particle object to instance "
                       "(Blender's Instance on Points on the particles)",)),
    Window("fluid_emitter", "Emitter Options", "Apply and Close", "Fluids/Add/Edit Contents/Emitter",
           ("allset.fluid_add_emitter", {}), [], lambda context, v: _kit_op("allset.fluid_add_emitter"),
           missing=("Emitter name / Parent to container / Emitter type / Density rate / Heat rate / Fuel rate / "
                       "Fluid dropoff / Cycle emission / Cycle interval / Volume shape / Volume offset X / Volume offset Y / "
                       "Volume offset Z / Volume sweep /"
                       " Section radius (a Mantaflow flow object: set them in its Physics tab)",)),
    Window("paint_follicles", "Paint Hair Follicles Settings", "Paint Hair Follicles", "nHair/Paint Hair Follicles",
           ("allset.paint_hair_follicles", {}), [], lambda context, v: _kit_op("allset.paint_hair_follicles"),
           missing=("Paint mode / Follicle attribute / Hair system / Output / Follicle density U / Follicle density V / "
                       "Points per "
                       "hair / Hair length (Blender's hair curves: Sculpt mode brushes)",)),
    Window("n_transform", "Create Transform Constraint Option Box", "Create Constraint",
           "nConstraint/Transform Constraint", ("object.hook_add_newob", {}), [],
           lambda context, v: _kit_op("object.hook_add_newob"), missing=(_SETS,)),
    Window("particle_disk_cache", "Create Particle Disk Cache Options", "Create", "nCache/Create Particle Disk Cache",
           ("allset.particle_disk_cache", {}), [], lambda context, v: _kit_op("allset.particle_disk_cache"),
           missing=("Cache directory / Use render settings range / Only Update particles / Cache: Selected / All "
                       "(Blender bakes the particle systems' point caches)",)),
    Window("curve_flow", "Create Flow Effect Options", "Create", "Effects/Flow/Create Curve Flow",
           ("allset.fx_curve_field", {}), [], lambda context, v: _kit_op("allset.fx_curve_field"),
           missing=("Flow group name / Attach emitter to curve / Num control segments / Num control subsegments / "
                       "Emission rate / Random motion speed / Particle lifespan / Goal weight (a Curve Guide field)",)),
]

# nConstraint items: the look-alike's runtime commands (command_line/cmds_r14a_ops: dynamicConstraintN on the selected
# nCloth vertices / objects)
WINDOWS += [Window("n_" + key, title, "Create Component nConstraint" if key == "component" else "Create Constraint",
                   path, [], _runtime(cmd), missing=lines)
            for key, path, title, cmd, lines in (
    ("component", "nConstraint/Component", "Create Component nConstraint Options", "nConstraintComponent",
     ("Constraint type: Stretch / Bend, Component: Edges / Crosslinks, Single Edge (an edge constraint on the "
      "selected vertices)",)),
    ("comp_to_comp", "nConstraint/Component to Component",
     "Create Component to Component Constraint Option Box", "nConstraintComponentToComponent", (_SETS,)),
    ("force_field", "nConstraint/Force Field", "Create Force Field Constraint Option Box", "nConstraintForceField",
     (_SETS,)),
    ("point_to_surface", "nConstraint/Point to Surface", "Create Point to Surface Constraint Option Box",
     "nConstraintPointToSurface", (_SETS,)),
    ("slide_on_surface", "nConstraint/Slide on Surface", "Create Slide on Surface Constraint Option Box",
     "nConstraintSlideOnSurface", (_SETS,)),
    ("attract_to_match", "nConstraint/Attract to Matching Mesh",
     "Create Attract to Matching Mesh Constraint Option Box", "nConstraintAttractToMatch", (_SETS,)),
    ("disable_collision", "nConstraint/Disable Collision", "Create Disable Collision Constraint Option Box",
     "nConstraintDisableCollision", (_SETS,)),
    ("exclude_pairs", "nConstraint/Exclude Collide Pairs", "Create Exclude Collision Pair Constraint Option Box",
     "nConstraintCollisionExclusion", (_SETS,)),
    ("weld_borders", "nConstraint/Weld Adjacent Borders", "Create Weld Adjacent Borders Constraint Option Box",
     "nConstraintWeldBorders", (_SETS,)),
)]


# texts the windows above build from tables / loops (tools/i18n_strings.py reads I18N_TEXTS)
I18N_TEXTS = (
    'Create Attract to Matching Mesh Constraint Option Box',
    'Create Component nConstraint Options',
    'Create Component to Component Constraint Option Box',
    'Create Disable Collision Constraint Option Box',
    'Create Exclude Collision Pair Constraint Option Box',
    'Create Force Field Constraint Option Box',
    'Create Point to Surface Constraint Option Box',
    'Create Slide on Surface Constraint Option Box',
    'Create Weld Adjacent Borders Constraint Option Box',
)
