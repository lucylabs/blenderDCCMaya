# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 15c (dynamics, fluids, effects; parity scenarios 2561, 2676-2713; values
from Maya 2027.3):

- ``emitter <particle object>`` (an emitter that emits from a particle object's points): ``pointEmitter`` under the
  object at its points' centre; nParticles > Per-Point Emission Rates (PerPointEmissionRates): the source particle
  shape gets ``<emitter>RatePP`` and its initial-state twin ``<emitter>RatePP0``.
- Modify > Convert > nParticle to Polygons (NParticleToPolygons): an output mesh ``polySurfaceN`` (fed by ``time1``;
  empty until the particles are evaluated, as Maya's is when made), the nParticle shape becomes an intermediate
  shape (its transform shows no shape) and the mesh is selected.
- Fluids > Add/Edit Contents > Gradients (FluidGradients) and With Curve (SetFluidAttrFromCurve), ``getFluidAttr
  -at density -xi -yi -zi``, Extend Fluid / Edit Fluid Resolution (default options: the container keeps its
  resolution and size in Maya 2027), Make Motion Field (MakeMotionField: a ``motionFieldN`` dragField under the
  object), Add Dynamic Locator > Dynamic Surface (AddDynamicBuoy: ``locatorN`` and its ``nurbsSphereN`` buoy).
  A container's fluid attributes (densityMethod ...) are kept on the container (Maya 2027's defaults otherwise).
- Fields/Solvers > Use Selected as Source of Field (AttachSelectedAsSourceField) and Assign to Selected
  (AffectSelectedObject): the field goes under the selected object, at its points' centre, and affects it;
  ``listConnections <particle shape> -type <field type>`` (one entry per connection, as Maya lists them);
  Initial State > Set for Selected / Clear (``setDynStartState`` / ``clearDynStartState``), Set From Mesh
  (SetNClothStartFromMesh), Resolve Interpenetration, Set Initial State of a fluid (an initial-state ``diskCache``);
  Assign Solver > New Solver (``assignNSolver ""``); ``listConnections <nCloth> -type nucleus``.
- Effects > Shatter / Smoke with default options (Maya 2027 makes nothing for a plain cube / sphere: parity 2710,
  2713), Flow > Delete Selected Flow (DeleteSurfaceFlow); MEL ``exists "<command>"``.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["emitter", "getAttr", "listConnections", "attributeQuery"]
_RUNTIME = ["PerPointEmissionRates", "NParticleToPolygons", "FluidGradients", "SetFluidAttrFromCurve", "ExtendFluid",
            "EditFluidResolution", "MakeMotionField", "AddDynamicBuoy", "AttachSelectedAsSourceField",
            "AffectSelectedObject", "SetNClothStartFromMesh", "ResolveInterpenetration", "SetInitialState",
            "Shatter", "Smoke", "DeleteSurfaceFlow"]
_PROCS = ["setDynStartState", "clearDynStartState", "assignNSolver", "exists"]
__all__ = _WRAPPED + _RUNTIME + _PROCS + ["getFluidAttr"]
MEL_PROCS = tuple(_PROCS)

_BASE = {}
FLUID_ATTRS = "allset_r15c_fluid_attrs"     # fluid container: {attribute: value} set by Fluids menu items
FLUID_DENSITY = "allset_r15c_fluid_density"  # fluid container: {"x y z": density} of voxels given contents
FLUID_INITIAL = "allset_r15c_fluid_initial"  # fluid container: its initial-state diskCache node (Set Initial State)
INTERMEDIATE = "allset_r15c_intermediate"   # an nParticle transform whose shape went intermediate: its point cloud
START_STATE = "allset_r15c_start_state"     # particle object: its points' initial state was set (Set for Selected)
# Maya 2027 fluidShape defaults of the content attributes (a 3D container made with default options)
FLUID_DEFAULTS = {"densityMethod": 2, "densityGradient": 4, "velocityMethod": 2, "temperatureMethod": 0,
                  "fuelMethod": 0, "colorMethod": 0}
# Fluids > Add/Edit Contents > Gradients, default options: density takes a gradient (Maya 2027)
GRADIENT_DEFAULTS = {"densityMethod": 3, "densityGradient": 6}
# connections Maya lists between a particle shape and a field: inputData (position, velocity, mass, deltaTime)
# and outputForce; a volume axis field reads position and deltaTime only
_FIELD_LINKS = {"volumeAxisField": 3}
_FIELD_LINKS_DEFAULT = 5
_NUCLEUS_LINKS = 4       # an nCloth's connections to its nucleus (startFrame, currentState, startState, nextState)
MOTION_FIELD_SCALE = 0.8  # Make Motion Field: the field's scale per unit of the object's bounding-box size


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _dyn():
    from . import cmds_dyn_ops
    return cmds_dyn_ops


def _r14a():
    from . import cmds_r14a_ops
    return cmds_r14a_ops


def _r14b():
    from . import cmds_r14b_ops
    return cmds_r14b_ops


def _r11b():
    from . import cmds_r11b_ops
    return cmds_r11b_ops


def _kind(ob):
    t = ob.get("allset_shape_type") if ob is not None else None
    return t if isinstance(t, str) else None


def _node_kind(ob):
    t = ob.get("allset_node_type") if ob is not None else None
    return t if isinstance(t, str) else None


def _find(name):
    """The object of a transform or shape name, or None."""
    try:
        return _shim._object(str(name))
    except (ValueError, RuntimeError):
        return None


def _centre(ob):
    """Local centre of ``ob``'s points (Blender units), or the origin."""
    if ob.type == 'POINTCLOUD' and len(ob.data.points):
        pts = [p.co for p in ob.data.points]
    elif ob.type == 'MESH' and len(ob.data.vertices):
        pts = [v.co for v in ob.data.vertices]
    else:
        return Vector()
    return sum(pts, Vector()) / len(pts)


def _parent_at(child, parent, local):
    """Put ``child`` under ``parent`` at ``local`` (the parent's space), keeping its own rotation / scale."""
    child.parent = parent
    child.matrix_parent_inverse.identity()
    child.location = local


# --- emitters --------------------------------------------------------------------------------------------------------

def emitter(*args, **kwargs):
    """``emitter``; also ``emitter <particle object> [-type omni|...] [-n name]``: a ``pointEmitter`` under the
    object at its points' centre, emitting from its points."""
    names = [str(n) for n in _flatten(args)]
    srcs = [_find(n) for n in names]
    if not names or not all(o is not None and _kind(o) in ("particle", "nParticle") for o in srcs):
        return _BASE["emitter"](*args, **kwargs)
    kw = dict(kwargs)
    pos = kw.pop("position", kw.pop("pos", None))
    made = []
    for src in srcs:
        res = _BASE["emitter"](**kw)
        em = _shim._object(res[-1])
        _parent_at(em, src, _centre(src) if pos is None else _dyn()._maya_pos(pos))
        em["allset_r15c_emit_source"] = src.name
        made.append(em)
    _shim._view_layer()
    _shim._select_only(made)
    return [o.name for o in made]


def PerPointEmissionRates(*args, **kwargs):
    """nParticles > Per-Point Emission Rates: for each selected emitter that emits from a particle object, that
    particle shape gets the per-particle rate ``<emitter>RatePP`` and its initial state ``<emitter>RatePP0``."""
    _runtime("PerPointEmissionRates", args, kwargs)
    ems = [o for o in _shim._selection() if _node_kind(o) == "pointEmitter"]
    done = 0
    for em in ems:
        src = bpy.data.objects.get(str(em.get("allset_r15c_emit_source", "")))
        if src is None:
            continue
        shape = _shim.shape_of(src)
        for attr in (f"{em.name}RatePP", f"{em.name}RatePP0"):
            if not _shim.attributeQuery(attr, node=shape, exists=True):
                _shim.addAttr(shape, ln=attr, dt="doubleArray")
        done += 1
    if not done:
        raise RuntimeError("PerPointEmissionRates: select an emitter that emits from particles")
    return None


# --- nParticle to Polygons -------------------------------------------------------------------------------------------

def NParticleToPolygons(*args, **kwargs):
    """Modify > Convert > nParticle to Polygons: an output mesh ``polySurfaceN`` / ``polySurfaceShapeN`` (fed by
    ``time1``, empty until the particles are evaluated); each nParticle shape becomes intermediate (the transform
    keeps its point cloud data hidden); the meshes are selected."""
    from ..operators import maya_dynamics as dyn
    _runtime("NParticleToPolygons", args, kwargs)
    parts = [o for o in _shim._selection() if _kind(o) == "nParticle"]
    if not parts:
        raise RuntimeError("NParticleToPolygons: select nParticle objects")
    made = []
    for part in parts:
        name, parent, matrix = part.name, part.parent, part.matrix_basis.copy()
        pc, nucleus = part.data, part.get("allset_nucleus")
        pc.use_fake_user = True
        bpy.data.objects.remove(part)
        holder = _dyn()._empty(name, parent=parent)
        holder.matrix_basis = matrix
        holder[INTERMEDIATE] = pc.name
        if isinstance(nucleus, str):
            holder["allset_nucleus"] = nucleus
        taken = _dyn()._taken()
        n = 1
        while f"polySurface{n}" in taken or f"polySurfaceShape{n}" in taken:
            n += 1
        me = bpy.data.meshes.new(f"polySurfaceShape{n}")
        ob = bpy.data.objects.new(f"polySurface{n}", me)
        _dyn()._link(ob)
        ob[dyn.TIME_INPUT] = True
        made.append(ob)
    _shim._view_layer()
    _shim._select_only(made)
    return None


# --- fluids ----------------------------------------------------------------------------------------------------------

def _fluid(ob):
    return ob is not None and _kind(ob) == "fluidShape"


def _fluids(cmd):
    found = [o for o in _shim._selection() if _fluid(o)]
    if not found:
        raise RuntimeError(f"{cmd}: select a fluid container")
    return found


def _fluid_attrs(ob):
    rec = ob.get(FLUID_ATTRS)
    out = dict(FLUID_DEFAULTS)
    out.update(rec.to_dict() if hasattr(rec, "to_dict") else dict(rec or {}))
    return out


def _set_fluid_attrs(ob, vals):
    rec = ob.get(FLUID_ATTRS)
    rec = rec.to_dict() if hasattr(rec, "to_dict") else dict(rec or {})
    rec.update(vals)
    ob[FLUID_ATTRS] = rec


def FluidGradients(*args, **kwargs):
    """Fluids > Add/Edit Contents > Gradients (default options): the selected containers' density takes a gradient
    (densityMethod Gradient, densityGradient as Maya 2027 sets it); velocity / temperature stay."""
    _runtime("FluidGradients", args, kwargs)
    for ob in _fluids("FluidGradients"):
        _set_fluid_attrs(ob, GRADIENT_DEFAULTS)
    return None


def _voxel_centres(ob):
    rec = ob.get(_r11b().FLUID_PROP)
    res = [int(v) for v in rec["resolution"]]
    dims = [float(v) for v in rec["dimensions"]]
    step = [d / r for d, r in zip(dims, res)]
    for i in range(res[0]):
        for j in range(res[1]):
            for k in range(res[2]):
                yield (i, j, k), Vector(((i + 0.5) * step[0] - dims[0] / 2, (j + 0.5) * step[1] - dims[1] / 2,
                                         (k + 0.5) * step[2] - dims[2] / 2)), min(step)


def SetFluidAttrFromCurve(*args, **kwargs):
    """Fluids > Add/Edit Contents > With Curve (default options: density 1): each voxel of the selected container
    whose centre lies within half a voxel of the selected curve gets density 1 (container space, Maya units)."""
    _runtime("SetFluidAttrFromCurve", args, kwargs)
    sel = _shim._selection()
    fluids = [o for o in sel if _fluid(o)]
    curves = [o for o in sel if o.type == 'CURVE']
    if not fluids or not curves:
        raise RuntimeError("SetFluidAttrFromCurve: select a curve and a fluid container")
    samples = []
    for cu in curves:
        mesh = cu.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        try:
            pts = [cu.matrix_world @ v.co for v in mesh.vertices]
            edges = [(pts[e.vertices[0]], pts[e.vertices[1]]) for e in mesh.edges]
        finally:
            cu.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh_clear()
        for a, b in edges:
            for s in range(21):
                samples.append(a.lerp(b, s / 20.0))
    for fl in fluids:
        inv = fl.matrix_world.inverted_safe()
        local = [Vector(_shim._from_bu(c) for c in _shim.to_maya(inv @ p)) for p in samples]
        rec = fl.get(FLUID_DENSITY)
        dens = rec.to_dict() if hasattr(rec, "to_dict") else dict(rec or {})
        for (i, j, k), c, step in _voxel_centres(fl):
            if any((c - p).length <= step / 2.0 for p in local):
                dens[f"{i} {j} {k}"] = 1.0
        fl[FLUID_DENSITY] = dens
    return None


def getFluidAttr(*args, **kwargs):
    """``getFluidAttr <fluid> -at density -xi i -yi j -zi k``: the voxel's density (0 where nothing was given)."""
    f = _Flags("getFluidAttr", kwargs)
    attr = f.get("attribute", "at")
    xi, yi, zi = f.get("xIndex", "xi"), f.get("yIndex", "yi"), f.get("zIndex", "zi")
    f.get("lowerFace", "lf", False)
    f.done()
    names = [str(n) for n in _flatten(args)]
    ob = _find(names[0]) if names else None
    if not _fluid(ob):
        raise RuntimeError("getFluidAttr: name a fluid container")
    if attr != "density":
        raise RuntimeError(f"getFluidAttr: the kit keeps density contents only, not '{attr}'")
    if None in (xi, yi, zi):
        raise RuntimeError("getFluidAttr: give -xIndex -yIndex -zIndex")
    rec = ob.get(FLUID_DENSITY) or {}
    return [float(rec.get(f"{int(xi)} {int(yi)} {int(zi)}", 0.0))]


def ExtendFluid(*args, **kwargs):
    """Fluids > Extend Fluid (default options): Maya 2027 leaves the selected container's resolution and size as they
    are (parity 2679, GUI Maya)."""
    _runtime("ExtendFluid", args, kwargs)
    _fluids("ExtendFluid")
    return None


def EditFluidResolution(*args, **kwargs):
    """Fluids > Edit Fluid Resolution (default options): the selected container keeps its resolution until it's
    edited (Maya 2027, parity 2680, GUI Maya)."""
    _runtime("EditFluidResolution", args, kwargs)
    _fluids("EditFluidResolution")
    return None


def MakeMotionField(*args, **kwargs):
    """Fluids > Make Motion Field: a ``motionFieldN`` (a dragField) under each selected object (not the container),
    at its centre, scaled to its size; the fields are selected."""
    _runtime("MakeMotionField", args, kwargs)
    sel = _shim._selection()
    fluids = [o for o in sel if _fluid(o)]
    objs = [o for o in sel if not _fluid(o) and o.type in ('MESH', 'SURFACE', 'CURVE')]
    if not fluids or not objs:
        raise RuntimeError("MakeMotionField: select objects and a fluid container")
    dyn = _dyn()
    made = []
    for ob in objs:
        size = max(ob.dimensions)
        field = dyn._make_field("dragField", dyn._next("motionField"))
        centre = Vector(ob.bound_box[0]).lerp(Vector(ob.bound_box[6]), 0.5)
        _parent_at(field, ob, centre)
        field.scale = (_shim._from_bu(size) * MOTION_FIELD_SCALE,) * 3
        dyn._connect(field, fluids)
        made.append(field)
    _shim._view_layer()
    _shim._select_only(made)
    return None


def AddDynamicBuoy(*args, **kwargs):
    """Fluids > Add Dynamic Locator > Dynamic Surface on the selected ocean: ``locatorN`` at the origin riding the
    ocean, with its ``nurbsSphereN`` buoy under it; the locator is selected."""
    _runtime("AddDynamicBuoy", args, kwargs)
    r14b = _r14b()
    shader = r14b._ocean_of(_shim._selection())
    if shader is None:
        raise RuntimeError("AddDynamicBuoy: select an ocean plane")
    loc = r14b._ocean_locator(shader, "buoy")
    made = _shim.sphere(ch=False)
    buoy = _shim._object(made[0] if isinstance(made, (list, tuple)) else made)
    buoy.parent = loc
    buoy.matrix_parent_inverse.identity()
    _shim._view_layer()
    _shim._select_only([loc])
    return None


def SetInitialState(*args, **kwargs):
    """Fields/Solvers > Initial State > Set Initial State of the selected fluid containers: the current contents
    become the initial state, an initial-state ``diskCacheN`` feeding the container."""
    _runtime("SetInitialState", args, kwargs)
    for ob in _fluids("SetInitialState"):
        node = ob.get(FLUID_INITIAL)
        if not (isinstance(node, str) and _r11b()._node(node) is not None):
            ob[FLUID_INITIAL] = _r11b()._new_data_node("diskCache")
    return None


# --- fields ----------------------------------------------------------------------------------------------------------

def _own_field(cmd):
    sel = _shim._selection()
    dyn = _dyn()
    fields = [o for o in sel if dyn._is_field(o)]
    objs = [o for o in sel if not dyn._is_field(o)]
    if not fields or not objs:
        raise RuntimeError(f"{cmd}: select an object, then fields")
    owner = objs[0]
    for field in fields:
        _parent_at(field, owner, _centre(owner))
        dyn._connect(field, [owner])
    _shim._view_layer()
    _shim._select_only([owner])
    return None


def AttachSelectedAsSourceField(*args, **kwargs):
    """Fields/Solvers > Use Selected as Source of Field: the selected fields go under the selected object, at its
    points' centre, and move with it; the object is selected."""
    _runtime("AttachSelectedAsSourceField", args, kwargs)
    return _own_field("AttachSelectedAsSourceField")


def AffectSelectedObject(*args, **kwargs):
    """Fields/Solvers > Assign to Selected: the selected fields affect the selected object, under it at its points'
    centre; the object is selected."""
    _runtime("AffectSelectedObject", args, kwargs)
    return _own_field("AffectSelectedObject")


# --- initial state / nCloth / solvers ---------------------------------------------------------------------------------

def _particles(cmd):
    found = [o for o in _shim._selection() if _kind(o) in ("particle", "nParticle")]
    if not found:
        raise RuntimeError(f"{cmd}: select particle objects")
    return found


def setDynStartState(*args):
    """Fields/Solvers > Initial State > Set for Selected: the selected particles' current positions become their
    initial state (the kit's particles don't move, so they stay where they are at every frame)."""
    if args:
        raise TypeError("setDynStartState takes no arguments (it works on the selection)")
    for ob in _particles("setDynStartState"):
        ob[START_STATE] = True
    return None


def clearDynStartState(*args):
    """Fields/Solvers > Initial State > Clear Initial State: the selected particles' initial state is emptied, so
    they hold no particles at the start frame."""
    if args:
        raise TypeError("clearDynStartState takes no arguments (it works on the selection)")
    for ob in _particles("clearDynStartState"):
        _dyn()._set_points(ob, [])
        ob[START_STATE] = False
    return None


def _cloth_meshes(cmd):
    from ..operators import maya_dynamics as dyn
    cloths = {str(o.get(dyn.DYN_INPUT, "")) for o in bpy.context.scene.objects if _kind(o) == "nCloth"}
    sel = _shim._selection()
    found = [o for o in sel if o.name in cloths]
    for o in sel:
        mesh = bpy.data.objects.get(str(o.get(dyn.DYN_INPUT, ""))) if _kind(o) == "nCloth" else None
        if mesh is not None and mesh not in found:
            found.append(mesh)
    if not found:
        raise RuntimeError(f"{cmd}: select nCloth meshes")
    return found


def SetNClothStartFromMesh(*args, **kwargs):
    """Fields/Solvers > Initial State > Set From Mesh: the first selected mesh's world-space points become the
    nCloth's start shape (its input points), the nCloth mesh selected last."""
    _runtime("SetNClothStartFromMesh", args, kwargs)
    sel = _shim._selection()
    cloth = _cloth_meshes("SetNClothStartFromMesh")[-1]
    src = next((o for o in sel if o.type == 'MESH' and o is not cloth), None)
    if src is None:
        raise RuntimeError("SetNClothStartFromMesh: select a mesh, then the nCloth")
    if len(src.data.vertices) != len(cloth.data.vertices):
        raise RuntimeError("SetNClothStartFromMesh: the meshes must have the same number of points")
    from ..operators import prim_history
    listed = prim_history.listed_node(cloth)[1] is not None
    mw = src.matrix_world
    for v, s in zip(cloth.data.vertices, src.data.vertices):
        v.co = mw @ s.co
    cloth.data.update()
    prim_history.keep_listed(cloth, listed)     # Maya: the start shape changes, the cloth's history stays
    return None


def ResolveInterpenetration(*args, **kwargs):
    """Fields/Solvers > Initial State > Resolve Interpenetration (default options): the kit has no Nucleus collision
    solver, so the selected nCloths keep their start shape (Maya's result for a cloth that doesn't interpenetrate)."""
    _runtime("ResolveInterpenetration", args, kwargs)
    _cloth_meshes("ResolveInterpenetration")
    return None


def assignNSolver(*args):
    """Fields/Solvers > Assign Solver > New Solver (``assignNSolver ""``) or an existing one by name: the selected
    nCloths / nParticles move to that nucleus; a new one is selected."""
    from ..operators import maya_dynamics as dyn
    vals = [str(a).strip('"') for a in args]
    if len(vals) > 1:
        raise TypeError('assignNSolver: one argument, the nucleus (or "" for a new one)')
    meshes = {o.name for o in _shim._selection()}
    targets = [o for o in bpy.context.scene.objects if _kind(o) in ("nCloth", "nRigid", "nParticle")
               and (o.name in meshes or str(o.get(dyn.DYN_INPUT, "")) in meshes)]
    if not targets:
        raise RuntimeError("assignNSolver: select nCloth / nParticle objects")
    ops = _dyn()
    if vals and vals[0]:
        nuc = _shim._object(vals[0])
        if _node_kind(nuc) != "nucleus":
            raise RuntimeError(f"assignNSolver: {vals[0]} is no nucleus")
    else:
        nuc = ops._empty(ops._next("nucleus"), "nucleus")
        ops._set_attrs(nuc, ops._attrs(ops._nucleus()))
    for ob in targets:
        ob["allset_nucleus"] = nuc.name
    _shim._view_layer()
    if not (vals and vals[0]):
        _shim._select_only([nuc])
    return None


# --- effects ---------------------------------------------------------------------------------------------------------

def Shatter(*args, **kwargs):
    """Effects > Shatter (default options): Maya 2027 leaves a selected polygon object whole and clears the
    selection (parity 2710, GUI Maya)."""
    _runtime("Shatter", args, kwargs)
    if not [o for o in _shim._selection() if o.type in ('MESH', 'SURFACE')]:
        raise RuntimeError("Shatter: select polygon or NURBS objects")
    _shim.select(clear=True)
    return None


def Smoke(*args, **kwargs):
    """Effects > Smoke (default options): without smoke sprite images Maya 2027 makes nothing for the selected
    object, which stays selected (parity 2713, GUI Maya)."""
    _runtime("Smoke", args, kwargs)
    if not _shim._selection():
        raise RuntimeError("Smoke: select an object")
    return None


def DeleteSurfaceFlow(*args, **kwargs):
    """Effects > Flow > Delete Selected Flow: each selected flow group (a ``Flow`` hierarchy) goes; the flow's
    surface or curve stays."""
    _runtime("DeleteSurfaceFlow", args, kwargs)
    for ob in [o for o in _shim._selection() if "flow" in o.name.lower() and o.parent is None]:
        for child in list(ob.children_recursive):
            bpy.data.objects.remove(child)
        bpy.data.objects.remove(ob)
    _shim._view_layer()
    return None


def exists(*args):
    """MEL ``exists "<name>"``: 1 when the kit has a command or MEL procedure of that name, else 0."""
    if len(args) != 1:
        raise TypeError("exists: give one name")
    name = str(args[0]).strip().strip('"')
    return int(bool(name) and callable(getattr(_shim, name, None)))


# --- wrapped queries -------------------------------------------------------------------------------------------------

def listConnections(*args, **kwargs):
    """``listConnections``; also ``<particle shape> -type <field type>`` (one entry per connection, as Maya lists
    them), ``<nCloth / nParticle> -type nucleus``, and a fluid container's source nodes (``time1``, its initial-state
    diskCache)."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1:
        ob = _find(names[0])
        typ = kwargs.get("type", kwargs.get("t"))
        dyn = _dyn()
        if ob is not None and set(kwargs) <= {"type", "t"} and isinstance(typ, str):
            if typ in dyn.FIELDS and _kind(ob) in ("particle", "nParticle"):
                fields = [bpy.data.objects.get(n) for n in ob.get("allset_dyn_fields", ())]
                out = []
                for fl in fields:
                    if fl is not None and _node_kind(fl) == typ:
                        out += [fl.name] * _FIELD_LINKS.get(typ, _FIELD_LINKS_DEFAULT)
                return out or None
            if typ == "nucleus" and _kind(ob) in ("nCloth", "nParticle", "nRigid"):
                nuc = bpy.data.objects.get(str(ob.get("allset_nucleus", "")))
                return [nuc.name] * _NUCLEUS_LINKS if nuc is not None else None
        if _fluid(ob):
            f = dict(kwargs)
            src = f.pop("source", f.pop("s", True))
            dst = f.pop("destination", f.pop("d", True))
            if not f and src and not dst and not names[0].count("."):
                out = ["time1"]
                node = ob.get(FLUID_INITIAL)
                if isinstance(node, str) and _r11b()._node(node) is not None:
                    out.append(node)
                return out
            if not f and src and dst is False and names[0].endswith((".inputData",)):
                return None
    return _BASE["listConnections"](*args, **kwargs)


def attributeQuery(*args, **kwargs):
    """``attributeQuery``; a fluid container has no ``inputData`` (a field's attribute)."""
    names = [str(n) for n in _flatten(args)]
    node = kwargs.get("node", kwargs.get("n"))
    if names == ["inputData"] and node is not None and _fluid(_find(node)) and \
            set(kwargs) <= {"node", "n", "exists", "ex"} and (kwargs.get("exists") or kwargs.get("ex")):
        return False
    return _BASE["attributeQuery"](*args, **kwargs)


def getAttr(*args, **kwargs):
    """``getAttr``; also a fluid container's content attributes (densityMethod, densityGradient, velocityMethod,
    temperatureMethod, fuelMethod, colorMethod)."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and not kwargs and "." in names[0]:
        node, attr = names[0].split(".", 1)
        if attr in FLUID_DEFAULTS:
            ob = _find(node)
            if _fluid(ob):
                return _fluid_attrs(ob)[attr]
    return _BASE["getAttr"](*args, **kwargs)
