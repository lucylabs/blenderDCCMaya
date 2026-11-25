# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 15c (nHair, parity scenarios 2624-2698; values from Maya 2027.3). Builds on
the hair nodes of cmds_r14b_ops.py (Empties named and typed like Maya's; nothing is simulated):

- Display > Hide / Show > Hair Systems (HideHairSystems / ShowHairSystems): every hair system's visibility; the hidden
  ones leave the selection (Maya's hide).
- nHair > Display > All Curves / Current Position / Start Position / Rest Position / Current and Start / Current and
  Rest (DisplayHairCurves, DisplayCurrentHairCurves, DisplayHairCurvesStart, DisplayHairCurvesRestPosition,
  DisplayHairCurvesCurrentAndStart, DisplayHairCurvesCurrentAndRest) of the selected hair systems: the start / rest
  curves are shown as plain curves or kept as intermediate curve shapes, the Paint Effects hair (the current
  position) shown or hidden.
- nHair > Convert Selection > To Current Positions (the output curves, else the Paint Effects hair), To Hair
  Constraints (none in the kit: nothing selected), To Start / Rest / Start and Rest Curve End CVs (the selected
  follicles' curves shown and their last CV selected).
- nHair > Make Selected Curves Dynamic (MakeCurvesDynamic, default options: NURBS curve output): a hair system, the
  nucleus, ``follicleN`` holding each selected curve (its start curve) and an output curve ``curveN`` in
  ``<hairSystem>OutputCurves``; the hair system shape is selected.
- nHair > Add Output Curves to Hair (AddCurvesToHairSystem): one output curve per follicle (its start curve in world
  space) in ``<hairSystem>OutputCurves``; the last one is selected.
- nHair > Assign Hair System > New Hair System (``assignHairSystem ""``): the selected follicles move to a copy of
  their hair system named like Maya's (``<hairSystemShape>copy`` / ``...copyShape``, its Follicles / OutputCurves
  groups and a new ``pfxHairN``); ``assignHairSystem <hairSystem>`` moves them to that one.
- nHair > Transplant Hair (TransplantHair, default options: closest point): the hair system's follicles move to the
  closest point of the selected mesh, renamed ``<mesh>Follicle<U*100+V>`` (U / V as round(param * 99); a taken name:
  one past the highest number, Maya's renaming); their curves go along.
- nConstraint > Replace Members (nConstraintReplaceMembers): the selected vertices become the selected
  dynamicConstraint's only members.
- ``getAttr <hair curve shape>.visibility`` of an intermediate start / rest curve shape (True: Maya hides it as an
  intermediate object, not by its visibility).
- ``listConnections <follicle> -type hairSystem`` (its hair system), ``listConnections <follicle>.inputMesh
  -shapes`` (the mesh's shape).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import re

import bpy
from mathutils import Vector
from mathutils.geometry import barycentric_transform

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["listConnections", "getAttr"]
_DISPLAY = {  # runtime command -> (start curves shown, rest curves shown, current position (Paint Effects) shown)
    "DisplayHairCurves": (True, True, True),
    "DisplayCurrentHairCurves": (False, False, True),
    "DisplayHairCurvesStart": (True, False, False),
    "DisplayHairCurvesRestPosition": (False, True, False),
    "DisplayHairCurvesCurrentAndStart": (True, False, True),
    "DisplayHairCurvesCurrentAndRest": (False, True, True),
}
_END_CVS = {  # runtime command -> the curves whose end CVs are selected
    "ConvertHairSelectionToStartCurveEndCVs": ("start",),
    "ConvertHairSelectionToRestCurveEndCVs": ("rest",),
    "ConvertHairSelectionToStartAndRestCurveEndCVs": ("start", "rest"),
}
_RUNTIME = (["HideHairSystems", "ShowHairSystems", "ConvertHairSelectionToCurrentPositions",
             "ConvertHairSelectionToConstraints", "MakeCurvesDynamic", "AddCurvesToHairSystem", "TransplantHair"]
            + list(_DISPLAY) + list(_END_CVS))
_PROCS = ["assignHairSystem", "nConstraintReplaceMembers"]
__all__ = _WRAPPED + _RUNTIME + _PROCS
MEL_PROCS = tuple(_PROCS)

_BASE = {}
OUTPUT = "allset_hair_output"        # follicle: its output curve object


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _hair():
    from . import cmds_r14b_ops
    return cmds_r14b_ops


def _next(base, taken):
    from ..operators import naming
    return naming.next_number(base, taken, (), base)


def _transform_names():
    return {o.name for o in bpy.data.objects}


# --- curves: shown / intermediate ------------------------------------------------------------------------------------

def _show_curve(f, key):
    """A follicle's start / rest curve as a plain curve (Maya displays it); returns it or None."""
    h = _hair()
    c = h._ref(f, key)
    if c is not None and c.data is None:
        c = h._make_curve_object(c)
        f[key] = c
    return c


def _hide_curve(f, key):
    """A follicle's shown start / rest curve back to an intermediate curve shape (an Empty keeping its CVs)."""
    h = _hair()
    c = h._ref(f, key)
    if c is None or c.data is None:
        return
    pts, degree = h._curve_points(c)
    name, shape = c.name, c.data.name
    parent, basis = c.parent, c.matrix_basis.copy()
    bpy.data.objects.remove(c)
    ob = h._empty(name, parent=parent, size=0.01)
    ob.matrix_basis = basis
    ob[h.KIND] = "curve"
    ob[h.CURVE_SHAPE] = shape
    ob[h.CURVE_POINTS] = [float(x) for x in pts]
    ob[h.CURVE_DEGREE] = int(degree)
    f[key] = ob


def _show_pfx(system, show):
    h = _hair()
    if not show:
        h._hide_pfx(system)
        return
    for pfx in [o for o in bpy.data.objects if h._kind(o) == "pfxHair" and h._ref(o, h.SYSTEM) is system]:
        name = pfx.get(h.PFX_HIDDEN)
        if isinstance(name, str):
            pfx["allset_shape_name"] = name
            pfx["allset_shape_type"] = "pfxHair"
            del pfx[h.PFX_HIDDEN]


def _display(cmd):
    start, rest, current = _DISPLAY[cmd]

    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        h = _hair()
        sel = [str(n) for n in (_shim.ls(sl=True) or [])]
        for system in h._systems_of(_shim._selection()):
            for f in h._follicles(system):
                for key, on in ((h.START, start), (h.REST, rest)):
                    if on:
                        _show_curve(f, key)
                    else:
                        _hide_curve(f, key)
            _show_pfx(system, current)
        _shim._view_layer()
        h._select([n for n in sel if _shim.objExists(n)])
        return None
    fn.__name__ = cmd
    fn.__doc__ = f"nHair > Display ({cmd}) of the selected hair systems."
    return fn


(DisplayHairCurves, DisplayCurrentHairCurves, DisplayHairCurvesStart, DisplayHairCurvesRestPosition,
 DisplayHairCurvesCurrentAndStart, DisplayHairCurvesCurrentAndRest) = (_display(c) for c in _DISPLAY)


# --- Hide / Show Hair Systems ----------------------------------------------------------------------------------------

def _systems():
    h = _hair()
    return [o for o in bpy.context.scene.objects if h._kind(o) == "hairSystem"]


def HideHairSystems(*args, **kwargs):
    """Display > Hide > Hair Systems: every hair system is hidden (and leaves the selection)."""
    _runtime("HideHairSystems", args, kwargs)
    systems = _systems()
    for s in systems:
        _shim.setAttr(f"{s.name}.visibility", False)
    for s in systems:
        s.select_set(False)
    return None


def ShowHairSystems(*args, **kwargs):
    """Display > Show > Hair Systems: every hair system is shown."""
    _runtime("ShowHairSystems", args, kwargs)
    for s in _systems():
        _shim.setAttr(f"{s.name}.visibility", True)
    return None


# --- Convert Selection -----------------------------------------------------------------------------------------------

def ConvertHairSelectionToCurrentPositions(*args, **kwargs):
    """nHair > Convert Selection > To Current Positions: the selected follicles' output curves, else their hair
    systems' Paint Effects hair."""
    _runtime("ConvertHairSelectionToCurrentPositions", args, kwargs)
    h = _hair()
    fols = h._maya_selection_order(h._selected_follicles())
    names = []
    for f in fols:
        out = h._ref(f, OUTPUT)
        if out is not None:
            names.append(out.name)
    if not names:
        systems = h._systems_of(fols)
        names = [o.name for o in bpy.data.objects
                 if h._kind(o) == "pfxHair" and h._ref(o, h.SYSTEM) in systems]
    h._select(names)
    return None


def ConvertHairSelectionToConstraints(*args, **kwargs):
    """nHair > Convert Selection > To Hair Constraints (the kit makes no hair constraints: nothing is selected)."""
    _runtime("ConvertHairSelectionToConstraints", args, kwargs)
    _shim.select(clear=True)
    return None


def _end_cvs(cmd):
    which = _END_CVS[cmd]

    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        h = _hair()
        fols = h._maya_selection_order(h._selected_follicles())
        picks = []
        for key in which:
            for f in fols:
                c = _show_curve(f, h.START if key == "start" else h.REST)
                if c is None or c.data is None or not c.data.splines:
                    continue
                picks.append(f"{c.name}.cv[{len(c.data.splines[0].points) - 1}]")
        _shim._view_layer()
        h._select(picks)
        return None
    fn.__name__ = cmd
    fn.__doc__ = f"nHair > Convert Selection ({cmd}): the end CVs of the selected follicles' curves."
    return fn


(ConvertHairSelectionToStartCurveEndCVs, ConvertHairSelectionToRestCurveEndCVs,
 ConvertHairSelectionToStartAndRestCurveEndCVs) = (_end_cvs(c) for c in _END_CVS)


# --- output curves ---------------------------------------------------------------------------------------------------

def _output_group(system):
    h = _hair()
    name = f"{system.name}OutputCurves"
    ob = bpy.data.objects.get(name)
    if ob is None:
        ob = h._empty(name)
        ob[h.KIND] = "outputCurves"
        ob[h.SYSTEM] = system
    return ob


def _output_curve(f, group):
    """An output curve for follicle ``f``: its start curve's CVs in world space, ``curveN`` / ``curveShapeM``."""
    h = _hair()
    src = h._ref(f, h.START)
    if src is None:
        return None
    pts, degree = h._curve_points(src)
    bpy.context.view_layer.update()
    pts = h._maya_points(src.matrix_world, pts)
    taken = h._taken()
    name = f"curve{_next('curve', _transform_names())}"
    shape = f"curveShape{_next('curveShape', taken)}"
    points = [tuple(pts[i:i + 3]) for i in range(0, len(pts), 3)]
    cob = _shim._object(_shim.curve(p=points, d=min(degree, len(points) - 1), n=name))
    if cob.data is not None:
        cob.data.name = shape
    cob.parent = group
    cob.matrix_parent_inverse.identity()
    cob[h.KIND] = "output"
    cob[h.SYSTEM] = h._ref(f, h.SYSTEM)
    f[OUTPUT] = cob
    return cob


def AddCurvesToHairSystem(*args, **kwargs):
    """nHair > Add Output Curves to Hair: an output curve per follicle of the selected hair systems."""
    _runtime("AddCurvesToHairSystem", args, kwargs)
    h = _hair()
    systems = h._systems_of(_shim._selection())
    if not systems:
        raise RuntimeError("AddCurvesToHairSystem: select a hair system")
    made = []
    for system in systems:
        group = _output_group(system)
        for f in h._follicles(system):
            if h._ref(f, OUTPUT) is None:
                c = _output_curve(f, group)
                if c is not None:
                    made.append(c.name)
    _shim._view_layer()
    h._select(made[-1:])
    return None


def _new_system(name=None, shape=None):
    """A hair system (``hairSystemN`` unless named), the nucleus and its Follicles group."""
    h = _hair()
    if name is None:
        system = h._numbered_empty("hairSystem", "hairSystem", display='PLAIN_AXES', size=0.5)
    else:
        system = h._empty(name, "hairSystem", shape, display='PLAIN_AXES', size=0.5)
    system[h.KIND] = "hairSystem"
    h._set_attrs(system, {"simulationMethod": 3, "startFrame": 1.0, "active": True})
    system["allset_nucleus"] = h._nucleus().name
    group = h._empty(f"{system.name}Follicles")
    group[h.KIND] = "follicles"
    group[h.SYSTEM] = system
    return system, group


def MakeCurvesDynamic(*args, **kwargs):
    """nHair > Make Selected Curves Dynamic (default options): each selected curve goes under a new follicle of a new
    hair system, with an output curve; the hair system shape is selected."""
    _runtime("MakeCurvesDynamic", args, kwargs)
    h = _hair()
    h._r11b()._object_mode()
    curves = [o for o in _shim._selection() if o.type in ('CURVE', 'SURFACE') and h._kind(o) is None]
    if not curves:
        raise RuntimeError("MakeCurvesDynamic: select curves")
    system, group = _new_system()
    out_group = _output_group(system)
    for i, c in enumerate(curves):
        taken = h._taken()
        n = h._number("follicle", taken)
        fol = h._empty(f"follicle{n}", "follicle", f"follicleShape{n}", parent=group, display='SPHERE', size=0.05)
        fol[h.KIND] = "follicle"
        fol[h.SYSTEM] = system
        fol[h.ORDER] = i
        h._set_attrs(fol, {"parameterU": 0.0, "parameterV": 0.0, "restPose": 0, "pointLock": 0,
                           "simulationMethod": 2, "startDirection": 0})
        mw = c.matrix_world.copy()
        c.parent = fol
        c.matrix_parent_inverse.identity()
        c.matrix_world = mw
        fol[h.START] = c
        _output_curve(fol, out_group)
    _shim._view_layer()
    h._select([_shim.shape_of(system)])
    return None


# --- Assign Hair System ----------------------------------------------------------------------------------------------

def _unquote(text):
    text = str(text).strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        text = text[1:-1]
    return text


def assignHairSystem(*args, **kwargs):
    """nHair > Assign Hair System: ``assignHairSystem ""`` (New Hair System) moves the selected follicles to a copy
    of their hair system; ``assignHairSystem <hairSystem>`` to that hair system."""
    _Flags("assignHairSystem", kwargs).done()
    h = _hair()
    target = _unquote(args[0]) if args else ""
    sel = [str(n) for n in (_shim.ls(sl=True) or [])]
    fols = h._maya_selection_order([o for o in _shim._selection() if h._kind(o) == "follicle"])
    if not fols:
        raise RuntimeError("assignHairSystem: select follicles")
    if target:
        system = h._resolve(target)
        if system is None or h._kind(system) != "hairSystem":
            raise RuntimeError(f"assignHairSystem: no hair system '{target}'")
        group = next((o for o in bpy.data.objects
                      if h._kind(o) == "follicles" and h._ref(o, h.SYSTEM) is system), None)
        if group is None:
            group = h._empty(f"{system.name}Follicles")
            group[h.KIND] = "follicles"
            group[h.SYSTEM] = system
    else:
        old = h._ref(fols[0], h.SYSTEM)
        base = f"{_shim.shape_of(old)}copy" if old is not None else "hairSystem1copy"
        system, group = _new_system(base, f"{base}Shape")
        _output_group(system)
        pfx = h._numbered_empty("pfxHair", "pfxHair", size=0.01)
        pfx[h.KIND] = "pfxHair"
        pfx[h.SYSTEM] = system
    for f in fols:
        mw = f.matrix_world.copy()
        f.parent = group
        f.matrix_parent_inverse.identity()
        f.matrix_world = mw
        f[h.SYSTEM] = system
    _shim._view_layer()
    h._select([n for n in sel if _shim.objExists(n)])
    return None


# --- Transplant Hair -------------------------------------------------------------------------------------------------

def _closest_uv(mesh_ob, world_point):
    """(u, v) of the point of ``mesh_ob`` closest to ``world_point`` (its active UVs), or None."""
    dg = bpy.context.evaluated_depsgraph_get()
    ev = mesh_ob.evaluated_get(dg)
    local = mesh_ob.matrix_world.inverted_safe() @ world_point
    hit, loc, _normal, index = ev.closest_point_on_mesh(local)
    if not hit:
        return None
    me = ev.to_mesh()
    try:
        uvl = me.uv_layers.active
        if uvl is None:
            return None
        me.calc_loop_triangles()
        best = None
        for tri in me.loop_triangles:
            if tri.polygon_index != index:
                continue
            co = [me.vertices[vi].co for vi in tri.vertices]
            uv = [Vector((*uvl.data[li].uv, 0.0)) for li in tri.loops]
            w = barycentric_transform(loc, co[0], co[1], co[2], Vector((1, 0, 0)), Vector((0, 1, 0)),
                                      Vector((0, 0, 1)))
            err = -min(w.x, w.y, 1.0 - w.x - w.y)
            if best is None or err < best[0]:
                p = barycentric_transform(loc, co[0], co[1], co[2], uv[0], uv[1], uv[2])
                best = (err, (p.x, p.y))
        return best[1] if best is not None else None
    finally:
        ev.to_mesh_clear()


def _clamp01(x):
    return min(1.0, max(0.0, float(x)))


def TransplantHair(*args, **kwargs):
    """nHair > Transplant Hair (default options: closest point): the selected hair system's follicles move to the
    selected mesh, renamed like Maya's; the follicles are selected."""
    _runtime("TransplantHair", args, kwargs)
    h = _hair()
    sel = _shim._selection()
    systems = h._systems_of(sel)
    meshes = [o for o in sel if o.type == 'MESH']
    if not systems or not meshes:
        raise RuntimeError("TransplantHair: select a hair system, then a mesh")
    mesh = meshes[-1]
    bpy.context.view_layer.update()
    taken = h._taken()
    base = f"{mesh.name}Follicle"
    pattern = re.compile(re.escape(base) + r"\d+$")
    moved = []
    for system in systems:
        for f in h._follicles(system):
            uv = _closest_uv(mesh, f.matrix_world.translation)
            if uv is None:
                continue
            u, v = _clamp01(uv[0]), _clamp01(uv[1])
            frame = h._surface_frames(mesh, [(u, v)]).get((u, v))
            num = int(h._follicle_digits(u, v))
            if f"{base}{num}" in taken:
                num = 1 + max(int(n[len(base):]) for n in taken if pattern.match(n))
            name = f"{base}{num}"
            taken.add(name)
            f.name = name
            if "allset_shape_name" in f:
                f["allset_shape_name"] = f"{mesh.name}FollicleShape{num}"
            f[h.MESH] = mesh
            h._set_attrs(f, {"parameterU": u, "parameterV": v})
            if frame is not None:
                parent = f.parent.matrix_world if f.parent is not None else None
                f.matrix_basis = (parent.inverted_safe() @ frame) if parent is not None else frame
            moved.append(f.name)
    _shim._view_layer()
    h._select(moved)
    return None


# --- nConstraint > Replace Members -----------------------------------------------------------------------------------

def nConstraintReplaceMembers(*args, **kwargs):
    """nConstraint > Replace Members: the selected vertices become the selected dynamicConstraint's members."""
    _runtime("nConstraintReplaceMembers", args, kwargs)
    from . import cmds_r14a_ops as r14a
    cons = r14a._selected_constraints("nConstraintReplaceMembers")
    verts = r14a._selected_vertices()
    if not verts:
        raise RuntimeError("nConstraintReplaceMembers: select the new member vertices")
    r14a._object_mode()
    for con in cons:
        for mesh, ids in r14a._members(con):
            vg = mesh.vertex_groups.get(con.name)
            if vg is not None and ids:
                vg.remove(ids)
        have = [n for n in con.get(r14a.MEMBER_MESHES, ())]
        for mesh, ids in verts.items():
            r14a._member_group(mesh, con.name).add(ids, 1.0, 'REPLACE')
            if mesh.name not in have:
                have.append(mesh.name)
        con[r14a.MEMBER_MESHES] = have
    return None


# --- wrapped commands ------------------------------------------------------------------------------------------------

def listConnections(*args, **kwargs):
    """``listConnections``; also ``<follicle> -type hairSystem`` (its hair system) and ``<follicle>.inputMesh
    -shapes`` (its mesh's shape)."""
    names = [str(n) for n in _flatten(args)]
    h = _hair()
    if len(names) == 1:
        node, _dot, attr = names[0].partition(".")
        ob = h._resolve(node)
        if ob is not None and h._kind(ob) == "follicle":
            typ = kwargs.get("type", kwargs.get("t"))
            shapes = kwargs.get("shapes", kwargs.get("sh"))
            if not attr and typ == "hairSystem" and set(kwargs) <= {"type", "t"}:
                s = h._ref(ob, h.SYSTEM)
                return [s.name] if s is not None else None
            if attr in ("inputMesh", "inm") and shapes and set(kwargs) <= {"shapes", "sh", "source", "s"}:
                m = h._ref(ob, h.MESH)
                return [_shim.shape_of(m)] if m is not None else None
    return _BASE["listConnections"](*args, **kwargs)


_VISIBILITY = ("visibility", "v")


def getAttr(*args, **kwargs):
    """``getAttr``; also ``<hair curve shape>.visibility`` of an intermediate curve shape (True)."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and not kwargs:
        node, _dot, attr = names[0].partition(".")
        if attr in _VISIBILITY and _hair()._curve_shape_owner(node) is not None:
            return True
    return _BASE["getAttr"](*args, **kwargs)
