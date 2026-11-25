# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 14b: nHair, Fluids, Ocean (parity scenarios 2440-2558; values from Maya
2027.3). Maya's nodes are kept as Empties named and typed like Maya's, so scripts can make, list, select, query and
delete them; nothing is simulated (Blender has no nHair / Maya fluid / ocean shader solver):

- nHair > Create Hair (CreateHair, default options: Paint Effects output, an 8 x 8 grid of follicles in the mesh's
  UV range, 10-point start curves 5 units long, dynamic follicles locked at the base): ``hairSystemN`` /
  ``hairSystemShapeN``, ``nucleus1`` (shared with nCloth / nParticles), ``hairSystemNFollicles`` holding one
  ``<mesh>Follicle<U><V>`` per grid point (Maya's name: U and V as round(param * 99), V two digits) placed and
  turned on the mesh like Maya's follicle (Z along the normal, X against the U direction), each with its start curve
  ``curveN`` (an intermediate curve shape in Maya: an Empty without a shape here, its points kept on it), and
  ``pfxHairN`` / ``pfxHairShapeN``; the hair system shape is selected. Follicle attributes ``parameterU`` /
  ``parameterV`` / ``restPose`` / ``pointLock`` / ``simulationMethod``; ``listConnections <follicle>.startPosition /
  .restPosition / .inputMesh / .outHair``.
- Delete Hair (the selected follicles and their curves go; the other start curves are displayed, as plain curves,
  and the Paint Effects hair shape is hidden, as Maya leaves them) and Delete Entire Hair System (the nucleus
  stays).
- Set Start Position / Set Rest Position From Current / From Start / From Rest of the selected follicles (or their
  hair system): new curves numbered like Maya's (From Current takes one number for its temporary copy), the old curve
  goes, ``restPose`` 3 (From Curve) once a rest curve is set; From Current selects the last new curve. At the start
  frame the current position is the start position (no simulation).
- Convert Selection > To Follicles / Start Curves / Rest Curves (displayed as plain curves to be selected, the Paint
  Effects hair hidden) / Hair Systems.
- Randomize Follicles (default options): each follicle's U / V move by up to 0.025 (a seeded random, not Maya's).
- Modify Curves > Smooth (SmoothHairCurves, default options): 5 passes of 0.4 / 0.3 / 0.3 neighbour averaging of the
  selected curves' inner CVs, the end CVs stay.
- Fluids > Emitter / Emit from Object (``fluidEmitterN``: an Empty of node type fluidEmitter under the container or
  the object), Make Collide (``geoConnectorN``: a data node, selected), Pond (``PondN`` / ``PondShapeN``: 100 x 100 x
  1 voxels in 20 x 20 x 3 units, turned -90 about X), 3D Container with Emitter.
- Hypershade > Create > Fluid Texture 2D / 3D, Fluid Shape, Height Field (``shadingNode``: Empties with Maya's
  transform and shape names; the shape is returned and selected).
- Fluids > Ocean (CreateOcean): the ``oceanShaderN`` material on ``oceanPlaneN`` (a NURBS plane scaled 575) and the
  preview plane ``transformN`` / ``oceanPreviewPlaneN`` (a heightField, scale 10 1 10; its shape is selected); Add
  Preview Plane (scale 2 1 2), Add Dynamic Locator > Surface / Dynamic Simple / Dynamic Boat (``locatorN``), Create
  Boat > Float Selected Object(s) / Make Boat / Make Motor Boat (each object goes under a new locator at its place),
  Create Wake (``OceanWakeEmitterN`` and the ``fluidTexture3DN`` / ``OceanWakeTextureN`` wake texture). The ocean's
  wave heights (a surface locator rides them in Maya) are not computed.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import math
import random

import bpy
from mathutils import Matrix, Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["shadingNode", "getAttr", "setAttr", "listConnections", "listRelatives", "nodeType", "objExists", "ls"]
_HAIR_RUNTIME = ["CreateHair", "DeleteHair", "DeleteEntireHairSystem", "SetHairStartPositionFromCurrent",
                 "SetHairStartPositionFromRest", "SetHairRestPositionFromStart", "SetHairRestPositionFromCurrent",
                 "ConvertHairSelectionToFollicles", "ConvertHairSelectionToStartCurves",
                 "ConvertHairSelectionToRestCurves", "ConvertHairSelectionToHairSystems", "RandomizeFollicles",
                 "SmoothHairCurves"]
_FLUID_RUNTIME = ["FluidEmitter", "EmitFluidFromObject", "MakeFluidCollide", "CreatePond", "Create3DContainerEmitter",
                  "CreateOcean", "AddOceanPreviewPlane", "AddOceanSurfaceLocator", "AddOceanDynamicLocator",
                  "AddBoatLocator", "FloatSelectedObjects", "MakeBoats", "MakeMotorBoats", "CreateOceanWake"]
__all__ = _WRAPPED + _HAIR_RUNTIME + _FLUID_RUNTIME
MEL_PROCS = ()

_BASE = {}
KIND = "allset_hair_kind"            # object: "hairSystem" / "follicle" / "curve" / "pfxHair" / "follicles"
ATTRS = "allset_r14b_attrs"          # object: {Maya attribute: value} its getAttr / setAttr read and write
SYSTEM = "allset_hair_system"        # follicle / pfxHair / follicle group: its hair system object
START = "allset_hair_start"          # follicle: its start curve object
REST = "allset_hair_rest"            # follicle: its rest curve object
MESH = "allset_hair_mesh"            # follicle: the mesh it sits on
ORDER = "allset_hair_order"          # follicle: its creation index (Maya lists follicles in that order)
CURVE_SHAPE = "allset_hair_curve_shape"     # intermediate curve Empty: its Maya shape name (curveShapeN)
CURVE_POINTS = "allset_hair_curve_points"   # intermediate curve Empty: CVs (Maya numbers, follicle space), flat
CURVE_DEGREE = "allset_hair_curve_degree"
PFX_HIDDEN = "allset_hair_pfx_hidden"  # pfxHair Empty: its shape name while Maya's display hides it
OCEAN = "allset_ocean_shader"        # ocean plane / preview plane / locator / wake: its ocean shader's name
FLUID_TARGET = "allset_fluid_target"  # fluid emitter: the fluid container it emits into
DATA_TYPES = ("geoConnector",)

# Create Hair's default options (Maya 2027.3: 8 x 8 follicles on a 0-1 UV range, parity scenario 2440)
HAIR_U = 8
HAIR_V = 8
HAIR_POINTS = 10
HAIR_LENGTH = 5.0
REST_FROM_CURVE = 3                  # follicle.restPose: 0 Same as Start, ... 3 From Curve
RANDOM_UV = 0.025                    # Randomize Follicles: largest U / V offset
SMOOTH_PASSES = 5                    # Smooth Hair Curves: matches Maya 2027.3's result (parity scenario 2443)
SMOOTH_KEEP = 0.4
OCEAN_SCALE = 575.0
PREVIEW_SCALE = 10.0
ADDED_PREVIEW_SCALE = 2.0
POND_RES = (100, 100, 1)
POND_SIZE = (20.0, 20.0, 3.0)
BOAT_ROTATE_ORDER = 2                # zxy: a boat locator (Dynamic Boat, Make Boat / Motor Boat) turns like a boat
CONTAINER_RES = (10, 10, 10)
CONTAINER_SIZE = (10.0, 10.0, 10.0)


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _r11b():
    from . import cmds_r11b_ops
    return cmds_r11b_ops


# --- names / objects -------------------------------------------------------------------------------------------------

def _curve_shapes():
    return {o.get(CURVE_SHAPE) for o in bpy.data.objects if isinstance(o.get(CURVE_SHAPE), str)}


def _taken():
    return _r11b()._taken() | _curve_shapes()


def _number(base, taken, shape_base=None):
    from ..operators import naming
    return naming.next_number(base, taken, taken, shape_base or base + "Shape")


def _kind(ob):
    k = ob.get(KIND) if ob is not None else None
    return k if isinstance(k, str) else None


def _ref(ob, key):
    v = ob.get(key) if ob is not None else None
    return v if isinstance(v, bpy.types.Object) and v.name in bpy.data.objects else None


def _attrs(ob):
    v = ob.get(ATTRS)
    return v.to_dict() if hasattr(v, "to_dict") else dict(v or {})


def _set_attrs(ob, values):
    store = _attrs(ob)
    store.update(values)
    ob[ATTRS] = store


def _link(ob, parent=None):
    (bpy.context.collection or bpy.context.scene.collection).objects.link(ob)
    _shim.new_rotation_mode(ob)
    if parent is not None:
        ob.parent = parent
        ob.matrix_parent_inverse.identity()
    return ob


def _empty(name, shape_type=None, shape_name=None, node_type=None, parent=None, display='PLAIN_AXES', size=1.0):
    """A new Empty ``name`` standing for a Maya transform (``node_type``: a transform-type node such as nucleus or
    fluidEmitter) with a ``shape_type`` shape ``shape_name``."""
    ob = bpy.data.objects.new(name, None)
    ob.empty_display_type = display
    ob.empty_display_size = size
    if node_type:
        ob["allset_node_type"] = node_type
    if shape_type:
        ob["allset_shape_type"] = shape_type
        ob["allset_shape_name"] = shape_name
    return _link(ob, parent)


def _numbered_empty(base, shape_type, shape_base=None, display='PLAIN_AXES', size=1.0, parent=None):
    """``<base>N`` with a ``<shape_base>ShapeN`` shape, Maya's numbering (one number past both names taken)."""
    shape_base = shape_base or base
    n = _number(base, _taken(), shape_base + "Shape")
    return _empty(f"{base}{n}", shape_type, f"{shape_base}Shape{n}", display=display, size=size, parent=parent)


def _resolve(name):
    """The object a Maya name (transform, shape, ``parent|shape`` path) stands for, or None."""
    text = str(name)
    parts = [p for p in text.split("|") if p]
    if not parts:
        return None
    short = parts[-1]
    ob = bpy.data.objects.get(short)
    if ob is not None:
        return ob
    owner = bpy.data.objects.get(parts[-2]) if len(parts) > 1 else None
    if owner is not None and _shim.shape_of(owner) == short:
        return owner
    for o in bpy.data.objects:
        if _shim.shape_of(o) == short or o.get(CURVE_SHAPE) == short:
            return o
    return None


def _select(names):
    if names:
        _shim.select(names, replace=True)
    else:
        _shim.select(clear=True)


def _remove(ob):
    for child in list(ob.children):
        _remove(child)
    bpy.data.objects.remove(ob)


def _to_bu_vec(p):
    return _shim.from_maya([_shim._to_bu(float(x)) for x in p])


# --- nHair: surface points -------------------------------------------------------------------------------------------

def _surface_frames(mesh_ob, params):
    """{(u, v): Blender world matrix} of follicles at UV ``params`` on ``mesh_ob`` (points off its UVs are left out):
    Z along the face normal, X against the surface's U direction, like Maya's follicle."""
    dg = bpy.context.evaluated_depsgraph_get()
    ev = mesh_ob.evaluated_get(dg)
    me = ev.to_mesh()
    out = {}
    try:
        uvl = me.uv_layers.active
        if uvl is None:
            return out
        me.calc_loop_triangles()
        mw = mesh_ob.matrix_world
        tris = []
        for tri in me.loop_triangles:
            uv = [Vector(uvl.data[li].uv) for li in tri.loops]
            co = [mw @ me.vertices[vi].co for vi in tri.vertices]
            tris.append((uv, co))
        for (u, v) in params:
            hit = _locate(tris, u, v)
            if hit is not None:
                out[(u, v)] = hit
    finally:
        ev.to_mesh_clear()
    return out


def _locate(tris, u, v):
    p = Vector((u, v))
    for uv, co in tris:
        a, b, c = uv
        d = (b.x - a.x) * (c.y - a.y) - (c.x - a.x) * (b.y - a.y)
        if abs(d) < 1e-12:
            continue
        w1 = ((p.x - a.x) * (c.y - a.y) - (c.x - a.x) * (p.y - a.y)) / d
        w2 = ((b.x - a.x) * (p.y - a.y) - (p.x - a.x) * (b.y - a.y)) / d
        w0 = 1.0 - w1 - w2
        if min(w0, w1, w2) < -1e-9:
            continue
        pos = co[0] * w0 + co[1] * w1 + co[2] * w2
        e1, e2 = co[1] - co[0], co[2] - co[0]
        du1, dv1 = b.x - a.x, b.y - a.y
        du2, dv2 = c.x - a.x, c.y - a.y
        dpdu = (e1 * dv2 - e2 * dv1) / d
        normal = e1.cross(e2).normalized()
        x = -(dpdu - normal * dpdu.dot(normal))
        if x.length < 1e-12:
            x = normal.orthogonal()
        x.normalize()
        y = normal.cross(x)
        # the kit's local axes are Maya's too (Maya Y = Blender local Z, Maya Z = Blender local -Y)
        m = Matrix((x, -normal, y)).transposed().to_4x4()
        m.translation = pos
        return m
    return None


def _follicle_digits(u, v):
    """The ``<U><V>`` of Maya's follicle name ``<mesh>Follicle<U><V>``: round(param * 99), V with two digits."""
    return f"{int(math.floor(u * 99 + 0.5))}{int(math.floor(v * 99 + 0.5)):02d}"


# --- nHair: nodes ----------------------------------------------------------------------------------------------------

def _nucleus():
    from . import cmds_dyn_ops
    return cmds_dyn_ops._nucleus()


def _straight_points():
    step = HAIR_LENGTH / (HAIR_POINTS - 1)
    return [c for i in range(HAIR_POINTS) for c in (0.0, 0.0, i * step)]


def _new_curve(follicle, points, degree=3, number=None, basis=None):
    """A start / rest curve under ``follicle``: ``curveN`` (Maya: an intermediate ``curveShapeN``), its transform
    ``basis`` (Blender local matrix; None: identity)."""
    taken = _taken()
    n = number if number is not None else _number("curve", taken)
    ob = _empty(f"curve{n}", parent=follicle, size=0.01)
    if basis is not None:
        ob.matrix_basis = basis
    ob[KIND] = "curve"
    ob[CURVE_SHAPE] = f"curveShape{n}"
    ob[CURVE_POINTS] = [float(c) for c in points]
    ob[CURVE_DEGREE] = int(degree)
    return ob


def _follicles(system):
    obs = [o for o in bpy.data.objects if _kind(o) == "follicle" and _ref(o, SYSTEM) is system]
    return sorted(obs, key=lambda o: (int(o.get(ORDER, 0)), o.name))


def CreateHair(*args, **kwargs):
    """nHair > Create Hair (default options) on the selected meshes."""
    _runtime("CreateHair", args, kwargs)
    _r11b()._object_mode()
    meshes = [o for o in _shim._selection() if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("CreateHair: select a polygon mesh")
    system = _numbered_empty("hairSystem", "hairSystem", display='PLAIN_AXES', size=0.5)
    system[KIND] = "hairSystem"
    _set_attrs(system, {"simulationMethod": 3, "startFrame": 1.0, "active": True})
    nucleus = _nucleus()
    system["allset_nucleus"] = nucleus.name
    group = _empty(f"{system.name}Follicles")
    group[KIND] = "follicles"
    group[SYSTEM] = system
    taken = _taken()
    params = [((i + 0.5) / HAIR_U, (j + 0.5) / HAIR_V) for i in range(HAIR_U) for j in range(HAIR_V)]
    order = 0
    for mesh in meshes:
        frames = _surface_frames(mesh, params)
        for (u, v) in params:
            m = frames.get((u, v))
            if m is None:
                continue
            digits = _follicle_digits(u, v)
            name, shape = f"{mesh.name}Follicle{digits}", f"{mesh.name}FollicleShape{digits}"
            if name in taken or shape in taken:
                n = _number(f"{mesh.name}Follicle{digits}_", taken)
                name, shape = f"{name}_{n}", f"{shape}_{n}"
            taken |= {name, shape}
            fol = _empty(name, "follicle", shape, parent=group, display='SPHERE', size=0.05)
            fol.matrix_basis = m
            fol[KIND] = "follicle"
            fol[SYSTEM] = system
            fol[MESH] = mesh
            fol[ORDER] = order
            order += 1
            _set_attrs(fol, {"parameterU": float(u), "parameterV": float(v), "restPose": 0, "pointLock": 1,
                             "simulationMethod": 2, "startDirection": 1})
            fol[START] = _new_curve(fol, _straight_points())
    pfx = _numbered_empty("pfxHair", "pfxHair", size=0.01)
    pfx[KIND] = "pfxHair"
    pfx[SYSTEM] = system
    _shim._view_layer()
    _select([_shim.shape_of(system)])
    return None


def _systems_of(obs):
    """The hair systems of the selected hair system / follicle / curve / pfxHair objects, in selection order."""
    out = []
    for ob in obs:
        kind = _kind(ob)
        sys_ob = ob if kind == "hairSystem" else None
        if kind in ("follicle", "pfxHair", "follicles"):
            sys_ob = _ref(ob, SYSTEM)
        elif kind == "curve" and ob.parent is not None:
            sys_ob = _ref(ob.parent, SYSTEM)
        if sys_ob is not None and sys_ob not in out:
            out.append(sys_ob)
    return out


def _selected_follicles():
    """The selected follicles (a curve stands for its follicle, a hair system for all of its follicles), in
    selection order."""
    out = []
    for ob in _shim._selection():
        kind = _kind(ob)
        if kind == "follicle":
            items = [ob]
        elif kind == "curve" and _kind(ob.parent) == "follicle":
            items = [ob.parent]
        elif kind == "hairSystem":
            items = _follicles(ob)
        else:
            items = []
        out += [f for f in items if f not in out]
    return out


def _maya_selection_order(obs):
    """``obs`` in the order the script selected them (``ls -sl``)."""
    names = _shim.ls(sl=True) or []
    pos = {}
    for i, n in enumerate(names):
        ob = _resolve(n)
        if ob is not None:
            pos.setdefault(ob.name, i)
    return sorted(obs, key=lambda o: pos.get(o.name, len(pos)))


def DeleteEntireHairSystem(*args, **kwargs):
    """nHair > Delete Entire Hair System: the selected hair systems with their follicles, curves, follicle group and
    Paint Effects node (the nucleus stays)."""
    _runtime("DeleteEntireHairSystem", args, kwargs)
    systems = _systems_of(_shim._selection())
    if not systems:
        raise RuntimeError("DeleteEntireHairSystem: select a hair system")
    for system in systems:
        names = [o.name for o in bpy.data.objects
                 if _kind(o) in ("follicle", "pfxHair", "follicles") and _ref(o, SYSTEM) is system]
        names.append(system.name)
        for name in names:
            ob = bpy.data.objects.get(name)
            if ob is not None:
                _remove(ob)
    _shim._view_layer()
    _shim.select(clear=True)
    return None


def _make_curve_object(ob):
    """An intermediate start curve Empty as a plain NURBS curve (same name, under the same follicle)."""
    name, shape = ob.name, ob.get(CURVE_SHAPE)
    pts = list(ob.get(CURVE_POINTS, ()))
    degree = int(ob.get(CURVE_DEGREE, 3))
    parent = ob.parent
    basis = ob.matrix_basis.copy()
    bpy.data.objects.remove(ob)
    points = [tuple(pts[i:i + 3]) for i in range(0, len(pts), 3)]
    made = _shim.curve(p=points, d=min(degree, len(points) - 1), n=name)
    cob = _shim._object(made)
    if isinstance(shape, str) and cob.data is not None:
        cob.data.name = shape
    cob.parent = parent
    cob.matrix_parent_inverse.identity()
    cob.matrix_basis = basis
    cob[KIND] = "curve"
    return cob


def DeleteHair(*args, **kwargs):
    """nHair > Delete Hair: the selected follicles (or a selected curve's follicle) and their curves go; Maya then
    displays the remaining start curves (plain curves) and hides the Paint Effects hair shape."""
    _runtime("DeleteHair", args, kwargs)
    fols = [f for f in _selected_follicles()]
    if not fols:
        raise RuntimeError("DeleteHair: select follicles or hair curves")
    systems = []
    for f in fols:
        s = _ref(f, SYSTEM)
        if s is not None and s not in systems:
            systems.append(s)
        _remove(f)
    for system in systems:
        _shown_curves(system, START)
    _shim._view_layer()
    _shim.select(clear=True)
    return None


def _curve_points(ob):
    """CVs of a hair curve (Empty or curve object) in Maya numbers, follicle space."""
    if ob.data is None:
        pts = list(ob.get(CURVE_POINTS, ()))
        return pts, int(ob.get(CURVE_DEGREE, 3))
    out = []
    for sp in ob.data.splines:
        for p in sp.points:
            out += [_shim._from_bu(c) for c in _shim.to_maya(p.co.xyz)]
        return out, int(sp.order_u - 1)
    return out, 3


def _maya_points(matrix, pts):
    """Flat Maya-number CVs ``pts`` taken through Blender matrix ``matrix``."""
    out = []
    for i in range(0, len(pts), 3):
        v = matrix @ _to_bu_vec(pts[i:i + 3])
        out += [_shim._from_bu(c) for c in _shim.to_maya(v)]
    return out


def _set_position(cmd, target, source, select_last):
    """Set Start / Rest Position: a new ``target`` curve copied from ``source`` ('start' / 'rest' / 'current') for
    each selected follicle; the old ``target`` curve goes."""
    fols = _maya_selection_order(_selected_follicles())
    if not fols:
        raise RuntimeError(f"{cmd}: select follicles or a hair system")
    taken = _taken()
    n = _number("curve", taken)
    if source == "current":
        n += 1                  # Maya's temporary copy of the current positions takes a number
    made = []
    for f in fols:
        src = _ref(f, REST if source == "rest" else START)
        if src is None:
            continue
        pts, degree = _curve_points(src)
        basis = src.matrix_basis.copy()
        if source == "current":
            # Maya's current-position curve is made in world space and parented under the follicle as it is
            bpy.context.view_layer.update()
            pts = _maya_points(src.matrix_world, pts)
            basis = f.matrix_world.inverted_safe()
        old = _ref(f, START if target == "start" else REST)
        new = _new_curve(f, pts, degree, number=n, basis=basis)
        n += 1
        made.append(new)
        if target == "start":
            f[START] = new
        else:
            f[REST] = new
            _set_attrs(f, {"restPose": REST_FROM_CURVE})
        if old is not None:
            _remove(old)
    _shim._view_layer()
    if select_last and made:
        _select([made[-1].name])
    else:
        _shim.select(clear=True)
    return None


def SetHairStartPositionFromCurrent(*args, **kwargs):
    """nHair > Set Start Position > From Current."""
    _runtime("SetHairStartPositionFromCurrent", args, kwargs)
    return _set_position("SetHairStartPositionFromCurrent", "start", "current", True)


def SetHairStartPositionFromRest(*args, **kwargs):
    """nHair > Set Start Position > From Rest (follicles without a rest curve keep their start curve)."""
    _runtime("SetHairStartPositionFromRest", args, kwargs)
    return _set_position("SetHairStartPositionFromRest", "start", "rest", False)


def SetHairRestPositionFromStart(*args, **kwargs):
    """nHair > Set Rest Position > From Start."""
    _runtime("SetHairRestPositionFromStart", args, kwargs)
    return _set_position("SetHairRestPositionFromStart", "rest", "start", False)


def SetHairRestPositionFromCurrent(*args, **kwargs):
    """nHair > Set Rest Position > From Current."""
    _runtime("SetHairRestPositionFromCurrent", args, kwargs)
    return _set_position("SetHairRestPositionFromCurrent", "rest", "current", True)


def _convert(cmd, args, kwargs, pick):
    _runtime(cmd, args, kwargs)
    systems = _systems_of(_shim._selection())
    names = []
    for system in systems:
        names += [n for n in pick(system) if n not in names]
    _select(names)
    return None


def ConvertHairSelectionToFollicles(*args, **kwargs):
    """nHair > Convert Selection > To Follicles: the follicles of the selected hair systems."""
    return _convert("ConvertHairSelectionToFollicles", args, kwargs, lambda s: [f.name for f in _follicles(s)])


def _hide_pfx(system):
    """Maya's hair display set to the start / rest curves: the Paint Effects hair shape is hidden (an intermediate
    shape: its name is kept aside)."""
    for pfx in [o for o in bpy.data.objects if _kind(o) == "pfxHair" and _ref(o, SYSTEM) is system]:
        name = pfx.get("allset_shape_name")
        if isinstance(name, str):
            pfx[PFX_HIDDEN] = name
            del pfx["allset_shape_name"]
            del pfx["allset_shape_type"]


def _shown_curves(system, key):
    """The start / rest curves of ``system``'s follicles, shown as plain curves (Maya displays them to select; its
    Paint Effects hair is hidden then)."""
    out = []
    for f in _follicles(system):
        c = _ref(f, key)
        if c is not None and c.data is None:
            c = _make_curve_object(c)
            f[key] = c
        if c is not None:
            out.append(c.name)
    if out:
        _hide_pfx(system)
    return out


def ConvertHairSelectionToStartCurves(*args, **kwargs):
    """nHair > Convert Selection > To Start Curves: the start curves, displayed as plain curves."""
    return _convert("ConvertHairSelectionToStartCurves", args, kwargs, lambda s: _shown_curves(s, START))


def ConvertHairSelectionToRestCurves(*args, **kwargs):
    """nHair > Convert Selection > To Rest Curves (none set: nothing is selected)."""
    return _convert("ConvertHairSelectionToRestCurves", args, kwargs, lambda s: _shown_curves(s, REST))


def ConvertHairSelectionToHairSystems(*args, **kwargs):
    """nHair > Convert Selection > To Hair Systems: the hair system shapes."""
    return _convert("ConvertHairSelectionToHairSystems", args, kwargs, lambda s: [_shim.shape_of(s)])


def _place_follicle(f):
    mesh = _ref(f, MESH)
    if mesh is None:
        return
    a = _attrs(f)
    key = (float(a.get("parameterU", 0.5)), float(a.get("parameterV", 0.5)))
    m = _surface_frames(mesh, [key]).get(key)
    if m is not None:
        parent = f.parent.matrix_world if f.parent is not None else Matrix.Identity(4)
        f.matrix_basis = parent.inverted_safe() @ m


def RandomizeFollicles(*args, **kwargs):
    """nHair > Randomize Follicles (default options) of the selected follicles: U / V move by up to 0.025 (seeded,
    not Maya's random numbers), within 0-1; the follicles follow the surface."""
    _runtime("RandomizeFollicles", args, kwargs)
    fols = _selected_follicles()
    if not fols:
        raise RuntimeError("RandomizeFollicles: select follicles")
    rng = random.Random(len(fols))
    for f in fols:
        a = _attrs(f)
        u = min(1.0, max(0.0, float(a.get("parameterU", 0.5)) + rng.uniform(-RANDOM_UV, RANDOM_UV)))
        v = min(1.0, max(0.0, float(a.get("parameterV", 0.5)) + rng.uniform(-RANDOM_UV, RANDOM_UV)))
        _set_attrs(f, {"parameterU": u, "parameterV": v})
        _place_follicle(f)
    _shim._view_layer()
    return None


def SmoothHairCurves(*args, **kwargs):
    """nHair > Modify Curves > Smooth (default options) of the selected curves: 5 passes of neighbour averaging
    (0.4 own, 0.3 each neighbour) of the inner CVs; the end CVs stay."""
    _runtime("SmoothHairCurves", args, kwargs)
    curves = [o for o in _shim._selection() if o.type == 'CURVE']
    if not curves:
        raise RuntimeError("SmoothHairCurves: select curves")
    side = (1.0 - SMOOTH_KEEP) / 2.0
    for ob in curves:
        for sp in ob.data.splines:
            pts = sp.points if sp.type == 'NURBS' else sp.bezier_points
            cos = [Vector(p.co.xyz) for p in pts]
            if len(cos) < 3:
                continue
            for _i in range(SMOOTH_PASSES):
                cos = [cos[0]] + [cos[i] * SMOOTH_KEEP + (cos[i - 1] + cos[i + 1]) * side
                                  for i in range(1, len(cos) - 1)] + [cos[-1]]
            for p, c in zip(pts, cos):
                if sp.type == 'NURBS':
                    p.co = (c.x, c.y, c.z, p.co[3])
                else:
                    p.co = c
        ob.data.update_tag()
    _shim._view_layer()
    return None


# --- Fluids ----------------------------------------------------------------------------------------------------------

def _fluids(obs):
    return [o for o in obs if o.get("allset_shape_type") == "fluidShape"]


def _emitter(parent, target, emitter_type, name_base="fluidEmitter", number=None):
    n = number if number is not None else _number(name_base, _taken())
    ob = _empty(f"{name_base}{n}", node_type="fluidEmitter", parent=parent, display='SPHERE', size=0.25)
    if target is not None:
        ob[FLUID_TARGET] = target.name
    _set_attrs(ob, {"emitterType": emitter_type})
    return ob


def FluidEmitter(*args, **kwargs):
    """Fluids > Add/Edit Contents > Emitter (default options): ``fluidEmitterN`` (omni) under each selected fluid
    container, selected."""
    _runtime("FluidEmitter", args, kwargs)
    fluids = _fluids(_shim._selection())
    if not fluids:
        raise RuntimeError("FluidEmitter: select a fluid container")
    made = [_emitter(f, f, 1) for f in fluids]
    _shim._view_layer()
    _select([o.name for o in made])
    return None


def EmitFluidFromObject(*args, **kwargs):
    """Fluids > Add/Edit Contents > Emit from Object (default options): a surface ``fluidEmitterN`` under each
    selected object, emitting into the selected fluid container; the container and the emitter are selected."""
    _runtime("EmitFluidFromObject", args, kwargs)
    sel = _shim._selection()
    fluids = _fluids(sel)
    objs = [o for o in sel if o not in fluids and o.type in ('MESH', 'SURFACE', 'CURVE')]
    if not fluids or not objs:
        raise RuntimeError("EmitFluidFromObject: select an object and a fluid container")
    made = [_emitter(o, fluids[0], 2) for o in objs]
    _shim._view_layer()
    _select([fluids[0].name] + [o.name for o in made])
    return None


def MakeFluidCollide(*args, **kwargs):
    """Fluids > Make Collide: a ``geoConnectorN`` (a data node) per selected mesh, colliding with the selected fluid
    container; the geoConnectors are selected."""
    from . import cmds_nodes
    _runtime("MakeFluidCollide", args, kwargs)
    sel = _shim._selection()
    fluids = _fluids(sel)
    objs = [o for o in sel if o not in fluids and o.type in ('MESH', 'SURFACE')]
    if not fluids or not objs:
        raise RuntimeError("MakeFluidCollide: select a fluid container and a mesh")
    made = [_r11b()._new_data_node("geoConnector", members=[o.name] + [f.name for f in fluids]) for o in objs]
    cmds_nodes.select_nodes(made)
    return None


def CreatePond(*args, **kwargs):
    """Fluids > Pond (default options): ``PondN`` / ``PondShapeN``, 100 x 100 x 1 voxels in 20 x 20 x 3 units,
    turned -90 about X (lying flat), selected."""
    _runtime("CreatePond", args, kwargs)
    r11b = _r11b()
    ob = r11b._empty("Pond", "fluidShape", display='CUBE', size=_shim._to_bu(max(POND_SIZE)) / 2.0)
    ob[r11b.FLUID_PROP] = {"resolution": list(POND_RES), "dimensions": list(POND_SIZE)}
    _shim.setAttr(ob.name + ".rotateX", -90.0)
    _shim._select_only([ob])
    return None


def Create3DContainerEmitter(*args, **kwargs):
    """Fluids > 3D Container with Emitter (default options): ``fluidN`` (10 x 10 x 10 voxels in 10 units) and an omni
    ``fluidEmitterN`` under it; the emitter is selected."""
    _runtime("Create3DContainerEmitter", args, kwargs)
    shape = _r11b().create3DFluid(*(CONTAINER_RES + CONTAINER_SIZE))
    fluid = _shim._object(shape)
    em = _emitter(fluid, fluid, 1)
    _shim._view_layer()
    _select([em.name])
    return None


# --- Hypershade: fluid textures, fluid shape, height field -----------------------------------------------------------

_SHADING = {"fluidTexture2D": ("fluidTexture2D", "fluidTexture2D"), "fluidTexture3D": ("fluidTexture3D",
                                                                                         "fluidTexture3D"),
            "fluidShape": ("fluid", "fluid"), "heightField": ("transform", None)}


def _shading_object(typ, name=None):
    base, shape_base = _SHADING[typ]
    taken = _taken()
    if typ == "heightField":
        tname = f"transform{_number('transform', taken)}"
        sname = str(name) if name and str(name) not in taken else f"heightField{_number('heightField', taken)}"
        return _empty(tname, typ, sname, size=0.5)
    if name:
        sname = _r11b()._unique(str(name))
        n = _number(base, taken, shape_base + "Shape")
        return _empty(f"{base}{n}", typ, sname, display='CUBE', size=0.5)
    ob = _numbered_empty(base, typ, shape_base, display='CUBE', size=0.5)
    return ob


def shadingNode(*args, **kwargs):
    """``shadingNode``; also fluidTexture2D / fluidTexture3D (-asTexture), fluidShape (-asShader) and heightField
    (-asUtility): an Empty with Maya's transform and shape names; the shape is returned and selected."""
    types = [str(t) for t in _flatten(args)]
    if len(types) == 1 and types[0] in _SHADING:
        f = _Flags("shadingNode", kwargs)
        name = f.get("name", "n")
        for long, short in (("asShader", "asShader"), ("asUtility", "au"), ("asTexture", "at"),
                            ("asLight", "al"), ("asRendering", "ar"), ("asPostProcess", "app"),
                            ("isColorManaged", "icm"), ("shared", "s")):
            f.get(long, short, False)
        skip = f.get("skipSelect", "ss", False)
        f.done()
        _r11b()._object_mode()
        ob = _shading_object(types[0], name)
        _shim._view_layer()
        if not skip:
            _select([_shim.shape_of(ob)])
        return _shim.shape_of(ob)
    return _BASE["shadingNode"](*args, **kwargs)


# --- Ocean -----------------------------------------------------------------------------------------------------------

def _ocean_material():
    from .. import compat
    from ..operators import material
    n = _number("oceanShader", {m.name for m in bpy.data.materials} | _taken())
    mat = bpy.data.materials.new(f"oceanShader{n}")
    mat[material.TYPE_PROP] = "oceanShader"
    compat.ensure_material_nodes(mat)
    return mat


def _preview_plane(shader, scale):
    taken = _taken()
    digits = shader.name[len("oceanShader"):]
    ob = _empty(f"transform{_number('transform', taken)}", "heightField", f"oceanPreviewPlane{digits}", size=0.5)
    ob.scale = (scale, scale, 1.0)          # Maya scale X Z = Blender X Y
    ob[OCEAN] = shader.name
    return ob


def CreateOcean(*args, **kwargs):
    """Fluids > Ocean (default options): ``oceanShaderN`` on ``oceanPlaneN`` (a NURBS plane scaled 575) and the
    preview plane ``transformN`` / ``oceanPreviewPlaneN`` (scale 10 1 10), whose shape is selected."""
    _runtime("CreateOcean", args, kwargs)
    _r11b()._object_mode()
    shader = _ocean_material()
    n = _number("oceanPlane", _taken())
    made = _shim.nurbsPlane(n=f"oceanPlane{n}", ax=(0, 1, 0), w=1, d=3, u=1, v=1, ch=False)
    plane = _shim._object(made[0] if isinstance(made, (list, tuple)) else made)
    if plane.data is not None:
        plane.data.name = f"oceanPlaneShape{n}"
    plane.scale = (OCEAN_SCALE,) * 3
    plane[OCEAN] = shader.name
    if plane.data is not None and hasattr(plane.data, "materials"):
        plane.data.materials.append(shader)
    preview = _preview_plane(shader, PREVIEW_SCALE)
    _shim._view_layer()
    _select([_shim.shape_of(preview)])
    return None


def _ocean_of(obs):
    for ob in obs:
        name = ob.get(OCEAN)
        if isinstance(name, str) and bpy.data.materials.get(name) is not None:
            return bpy.data.materials[name]
    return None


def AddOceanPreviewPlane(*args, **kwargs):
    """Fluids > Ocean > Add Preview Plane on the selected ocean: a ``transformN`` / ``oceanPreviewPlaneN`` heightField
    (scale 2 1 2), its shape selected (Maya names it like the first preview plane)."""
    from . import cmds_select_ops
    _runtime("AddOceanPreviewPlane", args, kwargs)
    shader = _ocean_of(_shim._selection())
    if shader is None:
        raise RuntimeError("AddOceanPreviewPlane: select an ocean plane")
    ob = _preview_plane(shader, ADDED_PREVIEW_SCALE)
    _shim._view_layer()
    _shim._select_only([ob])
    cmds_select_ops._remember([ob], shape_only=[ob])
    return None


def _ocean_locator(shader, kind, at=None):
    name = _shim.spaceLocator()
    name = name[0] if isinstance(name, (list, tuple)) else name
    loc = _shim._object(name)
    loc[OCEAN] = shader.name
    loc["allset_ocean_locator"] = kind
    if at is not None:
        loc.location = at
    return loc


def _add_locator(cmd, kind):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        shader = _ocean_of(_shim._selection())
        if shader is None:
            raise RuntimeError(f"{cmd}: select an ocean plane")
        loc = _ocean_locator(shader, kind)
        if kind == "boat":
            _shim.setAttr(loc.name + ".rotateOrder", BOAT_ROTATE_ORDER)
        _shim._view_layer()
        _select([loc.name])
        return None
    fn.__name__ = cmd
    fn.__doc__ = f"Fluids > Ocean > Add Dynamic Locator ({kind}) on the selected ocean: ``locatorN`` at the origin."
    return fn


AddOceanSurfaceLocator = _add_locator("AddOceanSurfaceLocator", "surface")
AddOceanDynamicLocator = _add_locator("AddOceanDynamicLocator", "dynamic")
AddBoatLocator = _add_locator("AddBoatLocator", "boat")


def _boats(cmd, kind):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        sel = _shim._selection()
        shader = _ocean_of(sel)
        objs = [o for o in sel if not isinstance(o.get(OCEAN), str)]
        if shader is None or not objs:
            raise RuntimeError(f"{cmd}: select objects and an ocean plane")
        made = []
        for ob in objs:
            mw = ob.matrix_world.copy()
            loc = _ocean_locator(shader, kind, at=mw.translation.copy())
            if kind != "float":
                _shim.setAttr(loc.name + ".rotateOrder", BOAT_ROTATE_ORDER)
            bpy.context.view_layer.update()
            ob.parent = loc
            ob.matrix_parent_inverse.identity()
            ob.matrix_basis = loc.matrix_world.inverted_safe() @ mw
            made.append(loc)
        _shim._view_layer()
        _select([o.name for o in made])
        return None
    fn.__name__ = cmd
    fn.__doc__ = (f"Fluids > Ocean > Create Boat ({kind}): each selected object goes under a new ``locatorN`` at its "
                  "place, riding the selected ocean; the locators are selected.")
    return fn


FloatSelectedObjects = _boats("FloatSelectedObjects", "float")
MakeBoats = _boats("MakeBoats", "boat")
MakeMotorBoats = _boats("MakeMotorBoats", "motorBoat")


def CreateOceanWake(*args, **kwargs):
    """Fluids > Ocean > Create Wake (default options) on the selected ocean: the wake emitter ``OceanWakeEmitterN``
    (Maya 2027's first one is number 2) and its wake texture ``fluidTexture3DN`` / ``OceanWakeTextureN`` (turned
    -90 about X); the emitter is selected."""
    _runtime("CreateOceanWake", args, kwargs)
    shader = _ocean_of(_shim._selection())
    if shader is None:
        raise RuntimeError("CreateOceanWake: select an ocean plane")
    taken = _taken()
    n = _number("fluidTexture3D", taken)
    tex = _empty(f"fluidTexture3D{n}", "fluidTexture3D", f"OceanWakeTexture{_number('OceanWakeTexture', taken)}",
                 display='CUBE', size=0.5)
    _shim.setAttr(tex.name + ".rotateX", -90.0)
    tex[OCEAN] = shader.name
    em = _emitter(None, tex, 1, "OceanWakeEmitter", number=_number("OceanWakeEmitter", _taken()) + 1)
    em[OCEAN] = shader.name
    _shim._view_layer()
    _select([em.name])
    return None


# --- wrapped commands ------------------------------------------------------------------------------------------------

def _plug(text):
    node, _dot, attr = str(text).partition(".")
    if not attr:
        return None, None
    ob = _resolve(node)
    if ob is None or (ATTRS not in ob and _kind(ob) is None):
        return None, None
    return ob, attr


def getAttr(*args, **kwargs):
    """``getAttr``; also the hair / fluid / ocean nodes' Maya attributes this module keeps."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and not kwargs:
        ob, attr = _plug(names[0])
        if ob is not None and attr in _attrs(ob):
            v = _attrs(ob)[attr]
            return v.to_list() if hasattr(v, "to_list") else v
    return _BASE["getAttr"](*args, **kwargs)


def setAttr(*args, **kwargs):
    """``setAttr``; also the hair / fluid / ocean nodes' Maya attributes (a follicle's parameterU / V move it)."""
    flat = list(_flatten(args))
    if len(flat) == 2 and set(kwargs) <= {"type", "typ"}:
        ob, attr = _plug(flat[0])
        if ob is not None and attr in _attrs(ob):
            old = _attrs(ob)[attr]
            v = flat[1]
            v = bool(v) if isinstance(old, bool) else int(v) if isinstance(old, int) else float(v)
            _set_attrs(ob, {attr: v})
            if _kind(ob) == "follicle" and attr in ("parameterU", "parameterV"):
                _place_follicle(ob)
            return None
    return _BASE["setAttr"](*args, **kwargs)


def _connection(ob, attr, source):
    """Names a follicle plug connects to (Maya lists DAG nodes by their transform)."""
    if _kind(ob) != "follicle":
        return None
    if source:
        if attr in ("startPosition", "sp"):
            c = _ref(ob, START)
            return [c.name] if c is not None else None
        if attr in ("restPosition", "rp"):
            c = _ref(ob, REST)
            return [c.name] if c is not None else None
        if attr in ("inputMesh", "inm"):
            m = _ref(ob, MESH)
            return [m.name] if m is not None else None
        return None
    if attr in ("outHair", "oha"):
        s = _ref(ob, SYSTEM)
        return [s.name] if s is not None else None
    return None


_CONNECTION_PLUGS = ("startPosition", "sp", "restPosition", "rp", "inputMesh", "inm", "outHair", "oha")


def listConnections(*args, **kwargs):
    """``listConnections``; also a follicle's startPosition / restPosition / inputMesh (sources) and outHair."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and set(kwargs) <= {"source", "s", "destination", "d"}:
        ob, attr = _plug(names[0])
        if ob is not None and _kind(ob) == "follicle" and attr in _CONNECTION_PLUGS:
            src = kwargs.get("source", kwargs.get("s", True))
            dst = kwargs.get("destination", kwargs.get("d", True))
            out = []
            if src:
                out += _connection(ob, attr, True) or []
            if dst:
                out += _connection(ob, attr, False) or []
            return out or None
    return _BASE["listConnections"](*args, **kwargs)


def _curve_empty(name):
    ob = bpy.data.objects.get(str(name).rsplit("|", 1)[-1])
    return ob if ob is not None and _kind(ob) == "curve" and ob.data is None and CURVE_SHAPE in ob else None


def _curve_shape_owner(name):
    short = str(name).rsplit("|", 1)[-1]
    if bpy.data.objects.get(short) is not None:
        return None
    return next((o for o in bpy.data.objects if o.get(CURVE_SHAPE) == short and o.data is None), None)


def listRelatives(*args, **kwargs):
    """``listRelatives``; ``-shapes`` of a hair curve lists its intermediate curve shape, ``-parent`` of that shape
    its curve."""
    names = [str(n) for n in _flatten(args)]
    shapes = kwargs.get("shapes", kwargs.get("s"))
    parent = kwargs.get("parent", kwargs.get("p"))
    if len(names) == 1 and shapes and set(kwargs) <= {"shapes", "s", "fullPath", "f"}:
        ob = _curve_empty(names[0])
        if ob is not None:
            return [ob[CURVE_SHAPE]]
    if len(names) == 1 and parent and set(kwargs) <= {"parent", "p"}:
        ob = _curve_shape_owner(names[0])
        if ob is not None:
            return [ob.name]
    return _BASE["listRelatives"](*args, **kwargs)


def nodeType(*args, **kwargs):
    """``nodeType``; also a hair curve's intermediate curve shape (nurbsCurve)."""
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs and _curve_shape_owner(names[0]) is not None:
        return "nurbsCurve"
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    """``objExists``; also a hair curve's intermediate curve shape."""
    if not kwargs and _curve_shape_owner(str(name).split(".")[0]) is not None:
        return True
    return _BASE["objExists"](name, **kwargs)


def _path_if_shared(name):
    """A selected shape whose name another shape shares as ``transform|shape`` (Maya's ``ls -sl``)."""
    if not isinstance(name, str) or "|" in name or "." in name or bpy.data.objects.get(name) is not None:
        return name
    owners = [o for o in bpy.data.objects if _shim.shape_of(o) == name]
    picked = [o for o in owners if o.select_get()]
    return f"{picked[0].name}|{name}" if len(owners) > 1 and picked else name


def ls(*args, **kwargs):
    """``ls``; also ``-type geoConnector`` (data nodes), ``-type oceanShader`` (the ocean materials) and the hair
    curves' intermediate shapes in ``-type nurbsCurve``; ``ls -sl`` names a selected shape that shares its name
    (Add Preview Plane) by its path."""
    typ = kwargs.get("type", kwargs.get("typ"))
    if isinstance(typ, str) and not list(_flatten(args)) and set(kwargs) <= {"type", "typ"}:
        if typ in DATA_TYPES:
            return sorted(n for n, d in _r11b()._nodes().items() if d.get("type") == typ)
        if typ == "oceanShader":
            from ..operators import material
            return sorted(m.name for m in bpy.data.materials if m.get(material.TYPE_PROP) == "oceanShader")
        if typ == "nurbsCurve":
            out = _BASE["ls"](*args, **kwargs) or []
            extra = [o[CURVE_SHAPE] for o in bpy.context.scene.objects
                     if _kind(o) == "curve" and o.data is None and CURVE_SHAPE in o]
            return out + [s for s in extra if s not in out]
    out = _BASE["ls"](*args, **kwargs)
    if set(kwargs) <= {"sl", "selection"} and (kwargs.get("sl") or kwargs.get("selection")) and \
            not list(_flatten(args)) and isinstance(out, list):
        out = [_path_if_shared(n) for n in out]
    return out
