# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 9: dynamics (Fields/Solvers, legacy rigid bodies, nParticles, nCloth,
Effects, Select / Delete All by Type), on Blender's own simulation data (operators/maya_dynamics.py):

- Fields: ``air`` ``drag`` ``gravity`` ``newton`` ``radial`` ``turbulence`` ``uniform`` ``vortex`` ``volumeAxis``
  (and the Air ... Vortex runtime commands) make ``<type>Field1``: a Blender force-field Empty (Wind, Drag, Force,
  Turbulence, Vortex) carrying Maya's attributes (magnitude, attenuation, maxDistance, direction ...).
  ``connectDynamic -f field obj`` records the connection; Blender's fields act on every simulation in reach.
- Legacy rigid bodies: ``rigidBody -active / -passive`` (CreateActiveRigidBody / CreatePassiveRigidBody) = Blender's
  rigid body (a Maya passive body is an Animated active one, so Set Active / Passive Key can key it), the node
  ``rigidBodyN``; ``rigidSolver`` = the scene's Rigid Body World; ``constrain -pin / -hinge / -spring / -nail``
  (CreatePinConstraint ...) = a Rigid Body Constraint Empty ``rigid<Kind>ConstraintN``; SetActiveKey /
  SetPassiveKey key ``rigidBodyN.active`` (Blender: the rigid body's Animated switch); BreakRigidBodyConnection
  leaves the object where it is, out of the simulation; SetRigidBodyInterpenetration = a hidden Blender constraint
  with collisions off between the selected bodies (no Maya node).
- ``particle`` / ``nParticle`` (+ ``nucleus1``) = a Point Cloud object; ``soft -convert`` = a Soft Body modifier
  and the ``<mesh>Particle`` child; EmitFromObject = ``emitter1`` under the object (a Blender particle system on
  it) + ``particle1``; ParticleFill = an nParticle filling the mesh on a grid; ``particleInstancer`` = Instance on
  Points (Geometry Nodes) on the particle object + the ``instancer1`` node.
- ``createNCloth`` / ``makeCollideNCloth`` (nClothMakeCollide) = a Cloth / Collision modifier, the
  ``nCloth1`` / ``nRigid1`` transforms; the cloth's mesh shape becomes ``outputCloth1``.
- Effects > Fire: emitter, particles, gravity / drag / turbulence fields and the fire direction rig.
- Select All by Type and Delete All by Type for Particles, nParticles, nCloths, nRigids, Rigid Bodies; Delete by
  Type > Rigid Bodies.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from ..operators import maya_dynamics as dyn

_FIELD_CMDS = ("air", "drag", "gravity", "newton", "radial", "turbulence", "uniform", "vortex", "volumeAxis")
_RUNTIME = ["Air", "Drag", "Gravity", "Newton", "Radial", "Turbulence", "Uniform", "Vortex", "VolumeAxis",
            "CreateActiveRigidBody", "CreatePassiveRigidBody", "CreateNailConstraint", "CreatePinConstraint",
            "CreateHingeConstraint", "CreateSpringConstraint", "SetActiveKey", "SetPassiveKey",
            "BreakRigidBodyConnection", "SetRigidBodyInterpenetration", "CreateRigidBodySolver",
            "SelectAllParticles", "SelectAllNParticles", "SelectAllNCloths", "SelectAllNRigids",
            "SelectAllRigidBodies", "DeleteAllParticles", "DeleteAllNParticles", "DeleteAllNCloths",
            "DeleteAllNRigids", "DeleteAllRigidBodies", "DeleteRigidBodies", "nClothMakeCollide", "EmitFromObject",
            "ParticleFill", "Fire", "nClothCreate"]
_WRAPPED = ["nodeType", "objExists", "ls", "getAttr", "setAttr", "keyframe", "listConnections"]
__all__ = list(_FIELD_CMDS) + ["connectDynamic", "rigidBody", "rigidSolver", "constrain", "particle", "nParticle",
                               "soft", "particleInstancer", "createNCloth", "makeCollideNCloth"] + _RUNTIME + _WRAPPED
MEL_PROCS = ("makeCollideNCloth", "nClothMakeCollide", "nClothCreate")

_BASE = {}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


# --- names / objects -------------------------------------------------------------------------------------------------

def _rigid_names():
    return {ob.get(dyn.RIGID_BODY): ob for ob in bpy.context.scene.objects
            if isinstance(ob.get(dyn.RIGID_BODY), str) and ob.rigid_body is not None}


def _taken():
    from . import cmds_nodes
    names = cmds_nodes._all_names()
    names |= {s for s in (_shim.shape_of(o) for o in bpy.data.objects) if s}
    names |= set(_rigid_names())
    names |= {m.name for o in bpy.data.objects for m in getattr(o, "modifiers", ())}
    sw = bpy.context.scene.get("allset_rigid_solver")
    if isinstance(sw, str):
        names.add(sw)
    return names


def _next(base, taken=None):
    from ..operators import naming
    taken = _taken() if taken is None else taken
    return f"{base}{naming.next_number(base, taken)}"


def _unique(name):
    taken = _taken()
    return name if name not in taken else _next(_base(name), taken)


def _base(name):
    from ..operators import naming
    return naming.base_name(name)


def _link(ob, parent=None):
    coll = bpy.context.collection or bpy.context.scene.collection
    coll.objects.link(ob)
    _shim.new_rotation_mode(ob)
    if parent is not None:
        ob.parent = parent
        ob.matrix_parent_inverse.identity()
    return ob


def _empty(name, node_type=None, shape_type=None, shape_name=None, parent=None, display='PLAIN_AXES'):
    ob = bpy.data.objects.new(name, None)
    ob.empty_display_type = display
    if node_type:
        ob["allset_node_type"] = node_type
    if shape_type:
        ob["allset_shape_type"] = shape_type
        ob["allset_shape_name"] = shape_name or _shim.shape_name_for(name)
    return _link(ob, parent)


def _maya_pos(p):
    return _shim.from_maya([_shim._to_bu(float(x)) for x in p])


def _world_maya(ob):
    """``ob``'s world position in Maya numbers."""
    return [_shim._from_bu(v) for v in _shim.to_maya(ob.matrix_world.translation)]


def _set_attrs(ob, attrs):
    store = dict(ob.get(dyn.DYN_ATTRS, {}))
    store.update(attrs)
    ob[dyn.DYN_ATTRS] = store


def _attrs(ob):
    v = ob.get(dyn.DYN_ATTRS)
    return v.to_dict() if hasattr(v, "to_dict") else dict(v or {})


def _node_type(ob):
    t = ob.get("allset_node_type")
    return t if isinstance(t, str) else None


def _shape_kind(ob):
    t = ob.get("allset_shape_type")
    return t if isinstance(t, str) else None


def _by_shape(kind):
    return [o for o in bpy.context.scene.objects if _shape_kind(o) == kind]


def _by_node(kind):
    return [o for o in bpy.context.scene.objects if _node_type(o) == kind]


# --- fields ----------------------------------------------------------------------------------------------------------

# Maya type -> (Blender field type, Maya defaults); direction / axis in Maya axes (Blender's fields push along the
# Empty's local Z = Maya Y: +Y / -Y map to the strength's sign, other directions keep Blender's Z)
FIELDS = {
    "airField": ('WIND', {"magnitude": 4.0, "attenuation": 1.0, "maxDistance": 20.0, "useMaxDistance": True,
                          "directionX": 0.0, "directionY": 1.0, "directionZ": 0.0, "speed": 5.0,
                          "inheritVelocity": 0.9}),
    "dragField": ('DRAG', {"magnitude": 0.05, "attenuation": 1.0, "maxDistance": -1.0, "useMaxDistance": False}),
    "gravityField": ('WIND', {"magnitude": 9.8, "attenuation": 0.0, "maxDistance": -1.0, "useMaxDistance": False,
                              "directionX": 0.0, "directionY": -1.0, "directionZ": 0.0}),
    "newtonField": ('FORCE', {"magnitude": 5.0, "attenuation": 1.0, "maxDistance": -1.0, "useMaxDistance": False,
                              "minDistance": 0.2}),
    "radialField": ('FORCE', {"magnitude": 5.0, "attenuation": 1.0, "maxDistance": -1.0, "useMaxDistance": False,
                              "radialType": 0.0}),
    "turbulenceField": ('TURBULENCE', {"magnitude": 5.0, "attenuation": 1.0, "maxDistance": -1.0,
                                       "useMaxDistance": False, "frequency": 1.0, "phaseX": 0.0, "phaseY": 0.0,
                                       "phaseZ": 0.0}),
    "uniformField": ('WIND', {"magnitude": 5.0, "attenuation": 1.0, "maxDistance": -1.0, "useMaxDistance": False,
                              "directionX": 1.0, "directionY": 0.0, "directionZ": 0.0}),
    "vortexField": ('VORTEX', {"magnitude": 5.0, "attenuation": 1.0, "maxDistance": -1.0, "useMaxDistance": False,
                               "axisX": 0.0, "axisY": 1.0, "axisZ": 0.0}),
    "volumeAxisField": ('FORCE', {"magnitude": 5.0, "attenuation": 0.0, "maxDistance": -1.0,
                                  "useMaxDistance": False, "directionX": 1.0, "directionY": 0.0,
                                  "directionZ": 0.0}),
}
# command flags (long, short) -> attribute
_FIELD_FLAGS = (("magnitude", "m"), ("attenuation", "att"), ("maxDistance", "mxd"), ("directionX", "dx"),
                ("directionY", "dy"), ("directionZ", "dz"), ("speed", "s"), ("inheritVelocity", "iv"),
                ("minDistance", "mnd"), ("frequency", "f"), ("phaseX", "px"), ("phaseY", "py"), ("phaseZ", "pz"),
                ("type", "typ"), ("axisX", "ax"), ("axisY", "ay"), ("axisZ", "az"))
_FLAG_ATTR = {"type": "radialType"}


def _is_field(ob):
    return _node_type(ob) in FIELDS


def _sync_field(ob):
    """Maya's attributes -> the Blender force field."""
    a = _attrs(ob)
    kind = _node_type(ob)
    bl_type = FIELDS[kind][0]
    fs = ob.field
    if fs.type != bl_type:
        fs.type = bl_type
    mag = float(a.get("magnitude", 0.0))
    up = float(a.get("directionY", a.get("axisY", 1.0)))
    if kind == "dragField":
        fs.linear_drag = mag
        fs.strength = 1.0
    elif kind == "newtonField":
        fs.strength = -mag                 # Maya: a positive Newton magnitude attracts
    elif kind in ("gravityField", "airField", "uniformField", "vortexField"):
        fs.strength = -mag if up < 0 else mag
    else:
        fs.strength = mag
    if kind == "airField":
        fs.flow = 1.0
    if kind == "turbulenceField":
        freq = float(a.get("frequency", 1.0))
        fs.size = _shim._to_bu(1.0 / freq) if freq > 0 else fs.size
    fs.falloff_type = 'SPHERE'
    fs.falloff_power = float(a.get("attenuation", 0.0))
    mxd = float(a.get("maxDistance", -1.0))
    fs.use_max_distance = bool(a.get("useMaxDistance", False)) and mxd >= 0
    if mxd >= 0:
        fs.distance_max = _shim._to_bu(mxd)


def _make_field(kind, name=None, pos=None, attrs=None, parent=None):
    name = _unique(name) if name else _next(kind)
    ob = _empty(name, kind, parent=parent)
    _shim._view_layer()
    if ob.field is None or ob.field.type == 'NONE':
        with _override(ob):
            bpy.ops.object.forcefield_toggle()
    vals = dict(FIELDS[kind][1])
    vals.update(attrs or {})
    _set_attrs(ob, vals)
    _sync_field(ob)
    if pos is not None:
        ob.location = _maya_pos(pos)
    return ob


def _connect(field, targets):
    for t in targets:
        have = list(t.get("allset_dyn_fields", ()))
        if field.name not in have:
            t["allset_dyn_fields"] = have + [field.name]


def _field_cmd(kind):
    cmd = kind[:-5]

    def fn(*args, **kwargs):
        f = _Flags(cmd, kwargs)
        query = f.get("query", "q", False)
        edit = f.get("edit", "e", False)
        name = f.get("name", "n")
        pos = f.get("position", "pos")
        vals = {}
        for long, short in _FIELD_FLAGS:
            v = f.get(long, short)
            if v is not None:
                vals[_FLAG_ATTR.get(long, long)] = v
        f.done()
        names = list(_flatten(args))
        if query or edit:
            obs = [_shim._object(n) for n in names] or [o for o in _shim._selection() if _node_type(o) == kind]
            if not obs:
                raise RuntimeError(f"{cmd}: name the field")
            if query:
                keys = list(vals) or (["position"] if pos is not None else [])
                if not keys:
                    raise RuntimeError(f"{cmd}: name the attribute to query")
                key = keys[0]
                if key == "position":
                    return [tuple(_world_maya(obs[0]))]
                return _attrs(obs[0]).get(key)
            for ob in obs:
                _set_attrs(ob, {k: float(v) for k, v in vals.items()})
                _sync_field(ob)
                if pos is not None:
                    ob.location = _maya_pos(pos)
            return None
        sel = [_shim._object(n) for n in names] or _shim._selection()
        ob = _make_field(kind, name, pos, {k: float(v) for k, v in vals.items()})
        _connect(ob, sel)
        _shim._view_layer()
        _shim._select_only([ob])
        return [ob.name]
    fn.__name__ = cmd
    fn.__doc__ = f"``{cmd}`` = Fields/Solvers > {cmd[:1].upper() + cmd[1:]}: a {kind} at the origin (``-pos``), " \
                 "Maya's default attributes (flags set them; -q / -e on a field); the selected objects connect."
    return fn


air, drag, gravity, newton, radial, turbulence, uniform, vortex, volumeAxis = (
    _field_cmd(k + "Field") for k in _FIELD_CMDS)


def _field_runtime(cmd):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        return getattr(_shim, cmd[:1].lower() + cmd[1:])()
    fn.__name__ = cmd
    fn.__doc__ = f"Fields/Solvers > {cmd} (default options) on the selection."
    return fn


Air, Drag, Gravity, Newton, Radial, Turbulence, Uniform, Vortex, VolumeAxis = (
    _field_runtime(c[:1].upper() + c[1:]) for c in _FIELD_CMDS)


def connectDynamic(*args, **kwargs):
    """``connectDynamic -f field obj``: the object is connected to the fields (``-d`` disconnects)."""
    f = _Flags("connectDynamic", kwargs)
    fields = f.get("fields", "f")
    delete = f.get("delete", "d", False)
    f.get("emitters", "em")
    f.get("collisions", "c")
    f.done()
    targets = [_shim._object(n) for n in _flatten(args)] or _shim._selection()
    fields = [fields] if isinstance(fields, str) else list(_flatten([fields or []]))
    for fname in fields:
        field = _shim._object(fname)
        if delete:
            for t in targets:
                t["allset_dyn_fields"] = [n for n in t.get("allset_dyn_fields", ()) if n != field.name]
        else:
            _connect(field, targets)
    return [t.name for t in targets]


# --- legacy rigid bodies ---------------------------------------------------------------------------------------------

SOLVER = "rigidSolver"


def _ensure_solver(name=None):
    scene = bpy.context.scene
    if scene.rigidbody_world is None:
        with bpy.context.temp_override(scene=scene):
            bpy.ops.rigidbody.world_add()
    if name or not isinstance(scene.get("allset_rigid_solver"), str):
        scene["allset_rigid_solver"] = name or SOLVER
    return scene["allset_rigid_solver"]


def _solvers():
    scene = bpy.context.scene
    if scene.rigidbody_world is None:
        return []
    name = scene.get("allset_rigid_solver")
    return [name if isinstance(name, str) else SOLVER]


def _override(ob):
    return bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob],
                                     selected_editable_objects=[ob])


def _make_rigid(ob, active, name=None):
    _ensure_solver()
    if ob.rigid_body is None:
        with _override(ob):
            bpy.ops.rigidbody.object_add(type='ACTIVE')
    rb = ob.rigid_body
    rb.type = 'ACTIVE'
    rb.kinematic = not active          # a Maya passive body: Blender's Animated active body (keyable)
    rb.mass = 1.0
    rb.restitution = 0.6               # Maya bounciness 0.6, static / dynamic friction 0.2
    rb.friction = 0.2
    if not isinstance(ob.get(dyn.RIGID_BODY), str):
        ob[dyn.RIGID_BODY] = _unique(name) if name else _next("rigidBody")
    return ob[dyn.RIGID_BODY]


def _rigid_owner(name):
    return _rigid_names().get(str(name).rsplit("|", 1)[-1])


def _rigid_targets(names):
    obs = []
    for n in names:
        ob = _rigid_owner(n) or _shim._object(n)
        obs.append(ob)
    return obs


def rigidBody(*args, **kwargs):
    """``rigidBody -active / -passive [-n name] [-m mass] [-b bounciness] [-sf / -df friction] objects`` = Create
    Active / Passive Rigid Body; ``-e`` changes them, ``-q -active`` / ``-q -n`` asks."""
    f = _Flags("rigidBody", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    active = f.get("active", "act")
    passive = f.get("passive", "pas")
    name = f.get("name", "n")
    mass = f.get("mass", "m")
    bounce = f.get("bounciness", "b")
    sf = f.get("staticFriction", "sf")
    df = f.get("dynamicFriction", "df")
    damping = f.get("damping", "dp")
    f.get("solver", "slv")
    f.done()
    names = list(_flatten(args))
    obs = _rigid_targets(names) if names else _shim._selection()
    if query:
        if not obs or obs[0].rigid_body is None:
            raise RuntimeError("rigidBody: no rigid body named")
        rb = obs[0].rigid_body
        if active is not None:
            return not rb.kinematic
        if passive is not None:
            return bool(rb.kinematic)
        if mass is not None:
            return rb.mass
        return obs[0].get(dyn.RIGID_BODY)
    if not obs:
        raise RuntimeError("rigidBody: select the objects")
    out = []
    for ob in obs:
        if edit and ob.rigid_body is None:
            raise RuntimeError(f"rigidBody: {ob.name} has no rigid body")
        is_active = not passive if passive is not None else (bool(active) if active is not None else
                                                             (not ob.rigid_body.kinematic if edit else True))
        out.append(_make_rigid(ob, is_active, None if edit else name))
        rb = ob.rigid_body
        if mass is not None:
            rb.mass = float(mass)
        if bounce is not None:
            rb.restitution = float(bounce)
        if sf is not None or df is not None:
            rb.friction = float(df if df is not None else sf)
        if damping is not None:
            rb.linear_damping = rb.angular_damping = float(damping)
    return None if edit else out


def _rigid_runtime(active):
    def fn(*args, **kwargs):
        cmd = "CreateActiveRigidBody" if active else "CreatePassiveRigidBody"
        _runtime(cmd, args, kwargs)
        sel = [o for o in _shim._selection() if o.type == 'MESH']
        if not sel:
            raise RuntimeError(f"{cmd}: select meshes")
        for ob in sel:
            _make_rigid(ob, active)
        return None
    return fn


CreateActiveRigidBody = _rigid_runtime(True)
CreateActiveRigidBody.__doc__ = "Fields/Solvers > Create Active Rigid Body on the selected meshes."
CreatePassiveRigidBody = _rigid_runtime(False)
CreatePassiveRigidBody.__doc__ = "Fields/Solvers > Create Passive Rigid Body on the selected meshes."


def rigidSolver(*args, **kwargs):
    """``rigidSolver -create [-n name]`` = Create Rigid Body Solver (the scene's Rigid Body World, one per scene);
    ``-q -current`` names it."""
    f = _Flags("rigidSolver", kwargs)
    create = f.get("create", "cr", False)
    query = f.get("query", "q", False)
    f.get("current", "cu", False)
    f.get("edit", "e", False)
    name = f.get("name", "n")
    f.done()
    if query:
        sol = _solvers()
        return sol[0] if sol else None
    if create or not _solvers():
        had = bool(_solvers())
        return _ensure_solver(name if name else (None if not had else _next(SOLVER)))
    return _solvers()[0]


def CreateRigidBodySolver(*args, **kwargs):
    """Fields/Solvers > Create Rigid Body Solver (rigidSolver -create)."""
    _runtime("CreateRigidBodySolver", args, kwargs)
    return rigidSolver(create=True)


# Maya rigidConstraint constraintType: pin 1, nail 2, barrier 5, spring 7, hinge 8 (Maya 2027.3)
CONSTRAINTS = {"nail": (2, 'POINT', "rigidNailConstraint"), "pin": (1, 'POINT', "rigidPinConstraint"),
               "hinge": (8, 'HINGE', "rigidHingeConstraint"), "spring": (7, 'GENERIC_SPRING', "rigidSpringConstraint"),
               "barrier": (5, 'GENERIC', "rigidBarrierConstraint")}


def _make_constraint(kind, bodies, name=None):
    ctype, bl_type, base = CONSTRAINTS[kind]
    _ensure_solver()
    name = _unique(name) if name else _next(base)
    ob = _empty(name, "rigidConstraint")
    if kind in ("pin", "hinge") and len(bodies) == 2:
        a, b = (_world_maya(o) for o in bodies)
        ob.location = _maya_pos([(x + y) / 2.0 for x, y in zip(a, b)])
    elif kind in ("nail", "barrier") and bodies:
        ob.location = bodies[0].matrix_world.translation
    _shim._view_layer()
    with _override(ob):
        bpy.ops.rigidbody.constraint_add(type=bl_type)
    rbc = ob.rigid_body_constraint
    if bodies:
        rbc.object1 = bodies[0]
        rbc.object2 = bodies[1] if len(bodies) > 1 else None
    if bl_type == 'GENERIC_SPRING':
        rbc.use_spring_x = rbc.use_spring_y = rbc.use_spring_z = True
    if kind == "barrier":                      # the body stays above the barrier plane (Maya Y = Blender Z)
        rbc.use_limit_lin_z = True
        rbc.limit_lin_z_lower, rbc.limit_lin_z_upper = 0.0, 1.0e6
    _set_attrs(ob, {"constraintType": ctype})
    return ob


def constrain(*args, **kwargs):
    """``constrain -pin / -hinge / -spring / -nail / -barrier [-n name] bodies`` = Create Pin / Hinge / Spring / Nail /
    Barrier Constraint between rigid bodies (a Blender Rigid Body Constraint Empty); returns its name, selected."""
    f = _Flags("constrain", kwargs)
    kinds = [k for k in CONSTRAINTS if f.get(k, None, False)]
    name = f.get("name", "n")
    f.get("position", "p")
    f.get("orientation", "o")
    f.done()
    names = list(_flatten(args))
    bodies = _rigid_targets(names) if names else _shim._selection()
    bodies = [o for o in bodies if o.rigid_body is not None]
    kind = kinds[0] if kinds else "nail"
    if not bodies or (kind not in ("nail", "barrier") and len(bodies) < 2):
        raise RuntimeError("constrain: select the rigid bodies")
    ob = _make_constraint(kind, bodies[:2], name)
    _shim._view_layer()
    _shim._select_only([ob])
    return [ob.name]


def _constraint_runtime(kind):
    def fn(*args, **kwargs):
        cmd = f"Create{kind.title()}Constraint"
        _runtime(cmd, args, kwargs)
        return constrain(**{kind: True})
    fn.__doc__ = f"Fields/Solvers > Create {kind.title()} Constraint between the selected rigid bodies."
    return fn


CreateNailConstraint = _constraint_runtime("nail")
CreatePinConstraint = _constraint_runtime("pin")
CreateHingeConstraint = _constraint_runtime("hinge")
CreateSpringConstraint = _constraint_runtime("spring")


def _rigid_selection(cmd):
    sel = [o for o in _shim._selection() if o.rigid_body is not None and isinstance(o.get(dyn.RIGID_BODY), str)]
    if not sel:
        raise RuntimeError(f"{cmd}: select rigid bodies")
    return sel


def _key_active(active):
    cmd = "SetActiveKey" if active else "SetPassiveKey"

    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        frame = bpy.context.scene.frame_current
        for ob in _rigid_selection(cmd):
            ob.rigid_body.kinematic = not active
            ob.keyframe_insert("rigid_body.kinematic", frame=frame)
        return None
    fn.__doc__ = f"Fields/Solvers > {'Set Active Key' if active else 'Set Passive Key'}: the selected rigid " \
                 "bodies' active attribute keyed at the current frame (Blender: the Animated switch)."
    return fn


SetActiveKey = _key_active(True)
SetPassiveKey = _key_active(False)


def BreakRigidBodyConnection(*args, **kwargs):
    """Fields/Solvers > Break Rigid Body Connections: the selected bodies stay where they are and the simulation
    no longer moves them (Blender: Animated on; the rigidBody node stays, like Maya's)."""
    _runtime("BreakRigidBodyConnection", args, kwargs)
    for ob in _rigid_selection("BreakRigidBodyConnection"):
        mat = ob.matrix_world.copy()
        ob["allset_rb_broken"] = True
        ob.rigid_body.kinematic = True
        ob.matrix_world = mat
    return None


def SetRigidBodyInterpenetration(*args, **kwargs):
    """Fields/Solvers > Set Rigid Body Interpenetration: the selected bodies pass through each other (a hidden
    Blender Generic constraint with collisions off per pair; Maya makes no node)."""
    _runtime("SetRigidBodyInterpenetration", args, kwargs)
    sel = _rigid_selection("SetRigidBodyInterpenetration")
    keep = list(sel)
    for i, a in enumerate(sel):
        for b in sel[i + 1:]:
            ob = bpy.data.objects.new(f"{a.name}_{b.name}_interpenetrate", None)
            ob[dyn.HELPER] = True
            _link(ob)
            _shim._view_layer()
            with _override(ob):
                bpy.ops.rigidbody.constraint_add(type='GENERIC')
            rbc = ob.rigid_body_constraint
            rbc.object1, rbc.object2 = a, b
            rbc.disable_collisions = True
            ob.hide_viewport = ob.hide_render = True
    _shim._select_only(keep)
    return None


def _remove_rigid(ob):
    with _override(ob):
        bpy.ops.rigidbody.object_remove()
    for key in (dyn.RIGID_BODY, "allset_rb_broken", dyn.RB_IGNORE):
        if key in ob:
            del ob[key]
    from .. import compat
    fcs = compat.id_fcurve_collection(ob)
    if fcs is not None:
        for fc in [fc for fc in fcs if fc.data_path.startswith("rigid_body.")]:
            fcs.remove(fc)


def DeleteAllRigidBodies(*args, **kwargs):
    """Edit > Delete All by Type > Rigid Bodies: every rigidBody node goes (the objects stay)."""
    _runtime("DeleteAllRigidBodies", args, kwargs)
    keep = _shim._selection()
    for ob in list(_rigid_names().values()):
        _remove_rigid(ob)
    _shim._select_only(keep)
    return None


def DeleteRigidBodies(*args, **kwargs):
    """Edit > Delete by Type > Rigid Bodies: the selected rigidBody nodes go (a selected transform is no rigidBody
    node: Maya leaves it)."""
    _runtime("DeleteRigidBodies", args, kwargs)
    from . import cmds_nodes
    owners = _rigid_names()
    for name in list(cmds_nodes._EXTRA.get("items", ())):
        ob = owners.get(name)
        if ob is not None:
            _remove_rigid(ob)
    return None


def SelectAllRigidBodies(*args, **kwargs):
    """Select > All by Type > Rigid Bodies: the objects with a rigid body."""
    _runtime("SelectAllRigidBodies", args, kwargs)
    obs = sorted(_rigid_names().values(), key=lambda o: o.name)
    _select(obs)
    return None


# --- particles / nParticles / nucleus --------------------------------------------------------------------------------

def _nucleus():
    found = _by_node("nucleus")
    if found:
        return found[0]
    ob = _empty(_next("nucleus"), "nucleus")
    _set_attrs(ob, {"gravity": 9.8, "gravityDirectionX": 0.0, "gravityDirectionY": -1.0, "gravityDirectionZ": 0.0,
                    "airDensity": 1.0, "startFrame": 1.0, "spaceScale": 1.0, "subSteps": 3.0})
    return ob


def _set_points(ob, pts):
    pc = ob.data
    pc.resize(len(pts))
    flat = [c for p in pts for c in _maya_pos(p)]
    if pts:
        pc.attributes["position"].data.foreach_set("vector", flat)
    pc.update_tag()


def _particle_object(kind, name, pts, parent=None):
    """A Maya particle / nParticle node: a Point Cloud object ``name`` with shape ``<name>Shape``."""
    base = "particle" if kind == "particle" else "nParticle"
    name = _unique(name) if name else _next(base)
    shape = _shim.shape_name_for(name)
    pc = bpy.data.pointclouds.new(shape)
    ob = bpy.data.objects.new(name, pc)
    if pc.name != shape:
        from ..operators import naming
        old = bpy.data.pointclouds.get(shape)
        if old is not None and naming.orphan(old):
            bpy.data.pointclouds.remove(old)
        pc.name = shape
    ob["allset_shape_type"] = kind
    _link(ob, parent)
    _set_points(ob, pts)
    if kind == "nParticle":
        nuc = _nucleus()
        ob["allset_nucleus"] = nuc.name
    return ob


def _particle_cmd(kind):
    def fn(*args, **kwargs):
        f = _Flags(kind, kwargs)
        query = f.get("query", "q", False)
        count = f.get("count", "ct", False)
        pts = f.get("position", "p")
        name = f.get("name", "n")
        f.get("jitterRadius", "jr")
        f.get("conserve", "c")
        f.done()
        names = list(_flatten(args))
        if query:
            ob = _shim._object(names[0]) if names else next(
                (o for o in _shim._selection() if _shape_kind(o) in ("particle", "nParticle")), None)
            if ob is None or _shape_kind(ob) not in ("particle", "nParticle"):
                raise RuntimeError(f"{kind}: name the particle object")
            if count:
                return len(ob.data.points)
            return ob.name
        if pts is not None and pts and not isinstance(pts[0], (list, tuple)):
            pts = [pts]
        ob = _particle_object(kind, name, [tuple(float(x) for x in p) for p in (pts or [])])
        _shim._view_layer()
        _shim._select_only([ob])
        return [ob.name, _shim.shape_of(ob)]
    fn.__name__ = kind
    fn.__doc__ = f"``{kind} -p (x, y, z) ... [-n name]`` = a {kind} object (a Blender Point Cloud); " \
                 "``-q -count`` = its particle count."
    return fn


particle = _particle_cmd("particle")
nParticle = _particle_cmd("nParticle")


def _select(obs, shapes=False):
    names = [(_shim.shape_of(o) if shapes else o.name) for o in obs]
    if names:
        _shim.select(names, replace=True)
    else:
        _shim.select(clear=True)


def _select_all(cmd, kind):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        _select(sorted(_by_shape(kind), key=lambda o: o.name))
        return None
    fn.__doc__ = f"Select > All by Type: every {kind} object."
    return fn


SelectAllParticles = _select_all("SelectAllParticles", "particle")
SelectAllNParticles = _select_all("SelectAllNParticles", "nParticle")
SelectAllNCloths = _select_all("SelectAllNCloths", "nCloth")
SelectAllNRigids = _select_all("SelectAllNRigids", "nRigid")


def _shapeless(ob):
    """``ob`` without its particle shape: a plain transform of the same name, place and children (Maya: deleting
    the shape leaves the transform)."""
    name, parent, mat = ob.name, ob.parent, ob.matrix_world.copy()
    selected = ob.select_get()
    kids = list(ob.children)
    data = ob.data
    ob.name = name + "_dyn_old"
    new = bpy.data.objects.new(name, None)
    _link(new, parent)
    new.matrix_world = mat
    for k in kids:
        km = k.matrix_world.copy()
        k.parent = new
        k.matrix_world = km
    bpy.data.objects.remove(ob)
    if data is not None and data.users == 0:
        bpy.data.pointclouds.remove(data)
    if selected:
        new.select_set(True)
    return new


def DeleteAllParticles(*args, **kwargs):
    """Edit > Delete All by Type > Particles: the particle objects go."""
    _runtime("DeleteAllParticles", args, kwargs)
    for ob in _by_shape("particle"):
        data = ob.data
        bpy.data.objects.remove(ob)
        if data is not None and data.users == 0:
            bpy.data.pointclouds.remove(data)
    _shim._view_layer()
    return None


def DeleteAllNParticles(*args, **kwargs):
    """Edit > Delete All by Type > nParticles: the nParticle shapes go, their transforms and the nucleus stay."""
    _runtime("DeleteAllNParticles", args, kwargs)
    for ob in _by_shape("nParticle"):
        _shapeless(ob)
    _shim._view_layer()
    return None


# --- soft bodies / emitters / fill / instancer ------------------------------------------------------------------------

def _add_dyn_mod(ob, name, mtype):
    md = ob.modifiers.new(name, mtype)
    ob[dyn.DYN_MODS] = list(ob.get(dyn.DYN_MODS, ())) + [md.name]
    return md


def _drop_dyn_mod(ob, name):
    md = ob.modifiers.get(name)
    if md is not None:
        ob.modifiers.remove(md)
    left = [n for n in ob.get(dyn.DYN_MODS, ()) if n != name]
    if left:
        ob[dyn.DYN_MODS] = left
    elif dyn.DYN_MODS in ob:
        del ob[dyn.DYN_MODS]


def soft(*args, **kwargs):
    """``soft -convert`` (nParticles > Soft Body, make soft): the mesh gets a Blender Soft Body and a particle
    child ``<mesh>Particle`` with a particle per vertex; returns the particle object."""
    f = _Flags("soft", kwargs)
    f.get("convert", "c", False)
    f.get("duplicate", "d", False)
    f.get("duplicateHistory", "dh", False)
    f.get("goal", "g")
    f.get("hideOriginal", "h", False)
    name = f.get("name", "n")
    f.done()
    obs = [_shim._object(n) for n in _flatten(args)] or _shim._selection()
    obs = [o for o in obs if o.type == 'MESH']
    if not obs:
        raise RuntimeError("soft: select a mesh")
    out = []
    keep = _shim._selection()
    for ob in obs:
        md = _add_dyn_mod(ob, _next("softBody"), 'SOFT_BODY')
        md.settings.use_goal = False
        pts = [_shim.to_maya([v / _shim.linear_factor() for v in vert.co]) for vert in ob.data.vertices]
        part = _particle_object("particle", name or f"{ob.name}Particle", pts, parent=ob)
        part[dyn.DYN_INPUT] = ob.name
        out.append(part.name)
    _shim._view_layer()
    _shim._select_only(keep)
    return out


def EmitFromObject(*args, **kwargs):
    """nParticles > Emit from Object (omni, defaults): ``emitter1`` under each selected mesh (a Blender particle
    system on it emits) and the particle object ``particle1``; the emitter is selected."""
    _runtime("EmitFromObject", args, kwargs)
    sel = [o for o in _shim._selection() if o.type == 'MESH']
    if not sel:
        raise RuntimeError("EmitFromObject: select the emitting objects")
    part = _particle_object("particle", None, [])
    emitters = []
    for ob in sel:
        em = _empty(_next("emitter"), "pointEmitter", parent=ob)
        _set_attrs(em, {"emitterType": 1.0, "rate": 100.0, "speed": 1.0, "speedRandom": 0.0, "minDistance": 0.0,
                        "maxDistance": 0.0})
        md = _add_dyn_mod(ob, em.name, 'PARTICLE_SYSTEM')
        s = md.particle_system.settings
        s.count = 100 * 24
        s.normal_factor = _shim._to_bu(1.0)
        em["allset_dyn_target"] = part.name
        emitters.append(em)
    _shim._view_layer()
    _shim._select_only(emitters)
    return None


FILL_RESOLUTION = 10


def _fill_points(ob, resolution):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    tree = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get())
    lo = Vector([min(v.co[i] for v in ob.data.vertices) for i in range(3)])
    hi = Vector([max(v.co[i] for v in ob.data.vertices) for i in range(3)])
    step = max(hi - lo) / resolution
    n = [max(1, int(round((hi[i] - lo[i]) / step))) for i in range(3)]
    d = Vector((0.0123, 0.0371, 0.9991)).normalized()
    pts = []
    for i in range(n[0]):
        for j in range(n[1]):
            for k in range(n[2]):
                co = lo + Vector(((i + 0.5) * step, (j + 0.5) * step, (k + 0.5) * step))
                count, start = 0, co.copy()
                while True:
                    hit = tree.ray_cast(start, d)
                    if hit[0] is None:
                        break
                    count += 1
                    start = hit[0] + d * 1e-6
                if count % 2 == 1:
                    w = ob.matrix_world @ co
                    pts.append([_shim._from_bu(c) for c in _shim.to_maya(w)])
    return pts


def ParticleFill(*args, **kwargs):
    """nParticles > Fill Object (defaults): an nParticle object filling the selected mesh on a grid (Resolution 10
    along the longest side); selected."""
    _runtime("ParticleFill", args, kwargs)
    sel = [o for o in _shim._selection() if o.type == 'MESH']
    if not sel:
        raise RuntimeError("ParticleFill: select a closed mesh")
    pts = [p for ob in sel for p in _fill_points(ob, FILL_RESOLUTION)]
    ob = _particle_object("nParticle", None, pts)
    _shim._view_layer()
    _shim._select_only([ob])
    return None


def _instance_tree(name, source):
    tree = bpy.data.node_groups.new(name, 'GeometryNodeTree')
    tree.interface.new_socket("Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
    tree.interface.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    nodes, links = tree.nodes, tree.links
    gin = nodes.new('NodeGroupInput')
    gout = nodes.new('NodeGroupOutput')
    info = nodes.new('GeometryNodeObjectInfo')
    info.inputs["Object"].default_value = source
    info.inputs["As Instance"].default_value = True
    inst = nodes.new('GeometryNodeInstanceOnPoints')
    join = nodes.new('GeometryNodeJoinGeometry')
    links.new(gin.outputs[0], inst.inputs["Points"])
    links.new(info.outputs["Geometry"], inst.inputs["Instance"])
    links.new(gin.outputs[0], join.inputs[0])
    links.new(inst.outputs[0], join.inputs[0])
    links.new(join.outputs[0], gout.inputs[0])
    tree["allset_instancer"] = True
    return tree


def particleInstancer(*args, **kwargs):
    """``particleInstancer particles -addObject -object obj [-n name]`` = nParticles > Instancer: the object is
    instanced on every particle (Geometry Nodes Instance on Points on the particle object) + the ``instancer1``
    node; returns its name."""
    f = _Flags("particleInstancer", kwargs)
    f.get("addObject", "a", False)
    objs = f.get("object", "obj")
    name = f.get("name", "n")
    f.get("cycle", "cy")
    f.get("levelOfDetail", "lod")
    f.done()
    names = list(_flatten(args))
    parts = [_shim._object(n) for n in names] if names else [o for o in _shim._selection()
                                                           if _shape_kind(o) in ("particle", "nParticle")]
    parts = [o for o in parts if _shape_kind(o) in ("particle", "nParticle")]
    sources = [_shim._object(n) for n in _flatten([objs or []])]
    if not parts or not sources:
        raise RuntimeError("particleInstancer: name the particle object and -object")
    keep = _shim._selection()
    inst = _empty(_unique(name) if name else _next("instancer"), "instancer")
    _set_attrs(inst, {"levelOfDetail": 0.0, "rotationOrder": 0.0, "rotationAngleUnits": 0.0})
    inst["allset_dyn_target"] = parts[0].name
    for part in parts:
        md = _add_dyn_mod(part, inst.name, 'NODES')
        md.node_group = _instance_tree(inst.name, sources[0])
    _shim._view_layer()
    _shim._select_only(keep)
    return inst.name


# --- nCloth / nRigid -------------------------------------------------------------------------------------------------

def _dyn_transform(kind, mesh, mtype):
    base = kind                               # nCloth / nRigid
    name = _next(base)
    shape = _shim.shape_name_for(name)
    ob = _empty(name, shape_type=kind, shape_name=shape)
    ob[dyn.DYN_INPUT] = mesh.name
    ob["allset_nucleus"] = _nucleus().name
    _add_dyn_mod(mesh, shape, mtype)
    return ob


def createNCloth(*args, **kwargs):
    """``createNCloth 0`` (nCloth > Create nCloth, local space): each selected mesh gets a Blender Cloth modifier
    ``nClothShapeN`` under the ``nClothN`` transform; its shape becomes ``outputClothN``. Returns the nCloth
    shapes."""
    f = _Flags("createNCloth", kwargs)
    f.done()
    vals = list(_flatten(args))
    if len(vals) > 1:
        raise TypeError("createNCloth: one argument (world space 0 / 1)")
    sel = [o for o in _shim._selection() if o.type == 'MESH']
    if not sel:
        raise RuntimeError("createNCloth: select meshes")
    out = []
    for mesh in sel:
        ob = _dyn_transform("nCloth", mesh, 'CLOTH')
        mesh["allset_dyn_shape"] = mesh.data.name
        mesh.data.name = _next("outputCloth")
        out.append(_shim.shape_of(ob))
    _shim._view_layer()
    _select([o for o in bpy.context.scene.objects if _shim.shape_of(o) in out], shapes=True)
    return out


def nClothCreate(*args, **kwargs):
    """nCloth > Create nCloth (default options) on the selected meshes."""
    _runtime("nClothCreate", args, kwargs)
    createNCloth(0)
    return None


def makeCollideNCloth(*args, **kwargs):
    """nParticles / nCloth > Make Collide (nClothMakeCollide): each selected mesh gets a Blender Collision
    modifier ``nRigidShapeN`` under the ``nRigidN`` transform (and ``nucleus1``); the nRigid shapes are selected."""
    _runtime("makeCollideNCloth", args, kwargs)
    sel = [o for o in _shim._selection() if o.type == 'MESH']
    if not sel:
        raise RuntimeError("makeCollideNCloth: select meshes")
    made = [_dyn_transform("nRigid", mesh, 'COLLISION') for mesh in sel]
    _shim._view_layer()
    _select(made, shapes=True)
    return [_shim.shape_of(o) for o in made]


def nClothMakeCollide(*args, **kwargs):
    """nParticles > Make Collide (makeCollideNCloth)."""
    _runtime("nClothMakeCollide", args, kwargs)
    makeCollideNCloth()
    return None


def _drop_dyn_transform(ob):
    mesh = bpy.data.objects.get(str(ob.get(dyn.DYN_INPUT, "")))
    shape = _shim.shape_of(ob)
    if mesh is not None:
        _drop_dyn_mod(mesh, shape)
        old = mesh.get("allset_dyn_shape")
        if _shape_kind(ob) == "nCloth" and isinstance(old, str):
            mesh.data.name = old
            del mesh["allset_dyn_shape"]
    bpy.data.objects.remove(ob)


def _delete_all(cmd, kind):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        for ob in _by_shape(kind):
            _drop_dyn_transform(ob)
        _shim._view_layer()
        return None
    fn.__doc__ = f"Edit > Delete All by Type > {kind}s: the {kind} nodes go, their meshes stay."
    return fn


DeleteAllNCloths = _delete_all("DeleteAllNCloths", "nCloth")
DeleteAllNRigids = _delete_all("DeleteAllNRigids", "nRigid")


# --- Effects > Fire --------------------------------------------------------------------------------------------------

def Fire(*args, **kwargs):
    """Effects > Fire (defaults) on the selected mesh: an omni emitter under it, the particle object ``particle1``
    (selected as its shape), gravity / drag fields and a turbulence field under the mesh, and the fire direction
    rig (``group1``, hidden: the fireDirection / fireOrientation locators, aim-constrained, and the fire texture's
    place3dTexture)."""
    _runtime("Fire", args, kwargs)
    sel = [o for o in _shim._selection() if o.type == 'MESH']
    if not sel:
        raise RuntimeError("Fire: select the burning object")
    ob = sel[-1]
    part = _particle_object("particle", None, [])
    em = _empty(_next("emitter"), "pointEmitter", parent=ob)
    _set_attrs(em, {"emitterType": 1.0, "rate": 100.0, "speed": 1.0})
    md = _add_dyn_mod(ob, em.name, 'PARTICLE_SYSTEM')
    md.particle_system.settings.normal_factor = _shim._to_bu(1.0)
    em["allset_dyn_target"] = part.name
    shape = _shim.shape_of(part)
    for kind, parent in (("gravityField", None), ("dragField", None), ("turbulenceField", ob)):
        f = _make_field(kind, parent=parent)
        _connect(f, [part])
    _shim._view_layer()
    loc_dir = _shim.spaceLocator(n=f"{shape}_fireDirection")[0]
    _shim.setAttr(loc_dir + ".translateY", 1.0)
    loc_ori = _shim.spaceLocator(n=f"{shape}_fireOrientation")[0]
    tex = _shim.shadingNode("place3dTexture", asUtility=True)
    tex = tex[0] if isinstance(tex, (list, tuple)) else tex
    _shim.setAttr(tex + ".translate", 0.0, 119.0 / 480.0, 0.0, type="double3")
    _shim.setAttr(tex + ".scale", 2.0, 5.0, 2.0, type="double3")
    _shim.aimConstraint(loc_dir, loc_ori, aimVector=(0, 1, 0), upVector=(1, 0, 0), worldUpVector=(1, 0, 0))
    grp = _shim.group(loc_dir, loc_ori, tex)
    grp = grp[0] if isinstance(grp, (list, tuple)) else grp
    # Maya's Fire leaves the rig group's pivot at this fixed point whatever the burning object (p64_fire_pivot).
    _shim.xform(grp, objectSpace=True, pivots=(-0.125, 119.0 / 480.0 - 0.625, -0.25))
    _shim.setAttr(grp + ".visibility", False)
    part[dyn.DYN_ATTRS] = {"fireDirection": loc_dir, "fireOrientation": loc_ori, "fireTexture": tex}
    _shim._view_layer()
    _shim.select(shape, replace=True)
    return None


# --- wrapped commands ------------------------------------------------------------------------------------------------

def _particle_like(ob):
    return _shape_kind(ob) in ("particle", "nParticle", "nCloth", "nRigid")


def _extra_node(name):
    """(Maya type, owner object) of a node with no object of its own: a rigidBody, the rigidSolver."""
    name = str(name).rsplit("|", 1)[-1]
    ob = _rigid_owner(name)
    if ob is not None:
        return "rigidBody", ob
    if name in _solvers():
        return "rigidSolver", None
    return None


def nodeType(*args, **kwargs):
    """``nodeType``; also rigidBody / rigidSolver nodes."""
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs:
        hit = _extra_node(str(names[0]).split(".")[0])
        if hit is not None and bpy.data.objects.get(str(names[0]).split(".")[0]) is None:
            return hit[0]
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    """``objExists``; also rigidBody / rigidSolver nodes."""
    if not kwargs and _extra_node(str(name).split(".")[0]) is not None:
        return True
    return _BASE["objExists"](name, **kwargs)


_FIELD_TYPES = set(FIELDS)


def ls(*args, **kwargs):
    """``ls``; ``-type rigidBody / rigidSolver / field / particle`` (no names: Maya's particle type takes in
    nParticle, nCloth and nRigid shapes)."""
    typ = kwargs.get("type", kwargs.get("typ"))
    if isinstance(typ, str) and not list(_flatten(args)) and set(kwargs) <= {"type", "typ"}:
        if typ == "rigidBody":
            return sorted(_rigid_names())
        if typ == "rigidSolver":
            return _solvers()
        if typ == "field":
            return [o.name for o in bpy.context.scene.objects if _is_field(o)]
        if typ in ("particle", "nBase"):
            out = _BASE["ls"](*args, **kwargs)
            kinds = ("particle", "nParticle", "nCloth", "nRigid") if typ == "particle" else \
                ("nParticle", "nCloth", "nRigid")
            extra = [_shim.shape_of(o) for o in bpy.context.scene.objects if _shape_kind(o) in kinds]
            return out + [s for s in extra if s not in out]
    return _BASE["ls"](*args, **kwargs)


def _plug(attr):
    text = str(attr)
    if "." not in text:
        return None, None, None
    node, plug = text.split(".", 1)
    node = node.rsplit("|", 1)[-1]
    ob = _rigid_owner(node)
    if ob is not None and bpy.data.objects.get(node) is None:
        return "rigidBody", ob, plug
    ob = bpy.data.objects.get(node)
    if ob is not None and dyn.DYN_ATTRS in ob and plug in _attrs(ob):
        return "dyn", ob, plug
    if node in _solvers():
        return "rigidSolver", None, plug
    return None, None, None


_RB_ATTRS = {"mass": "mass", "bounciness": "restitution", "staticFriction": "friction",
             "dynamicFriction": "friction", "damping": "linear_damping"}


def getAttr(attr, **kwargs):
    """``getAttr``; also the dynamics nodes' Maya attributes (fields, emitters, rigidBody, rigidConstraint ...)."""
    kind, ob, plug = _plug(attr)
    if kind is None or set(kwargs) - {"time", "t"}:
        return _BASE["getAttr"](attr, **kwargs)
    if kind == "rigidBody":
        rb = ob.rigid_body
        if plug in ("active", "act"):
            return not rb.kinematic
        if plug == "ignore":
            return bool(ob.get(dyn.RB_IGNORE, False))
        if plug in _RB_ATTRS:
            return float(getattr(rb, _RB_ATTRS[plug]))
        raise ValueError(f"getAttr: No object matches name: {attr}")
    if kind == "rigidSolver":
        w = bpy.context.scene.rigidbody_world
        vals = {"stepSize": 1.0 / max(1, w.substeps_per_frame) / 24.0, "state": w.enabled,
                "solverMethod": 2}
        if plug in vals:
            return vals[plug]
        raise ValueError(f"getAttr: No object matches name: {attr}")
    value = _attrs(ob)[plug]
    if isinstance(value, float) and value.is_integer() and plug in ("constraintType", "radialType",
                                                                    "emitterType"):
        return int(value)
    return value


def setAttr(attr, *values, **kwargs):
    """``setAttr``; also the dynamics nodes' Maya attributes (a field's Blender force field follows)."""
    kind, ob, plug = _plug(attr)
    if kind is None or not values or set(kwargs) - {"type", "typ"}:
        return _BASE["setAttr"](attr, *values, **kwargs)
    v = values[0]
    if kind == "rigidBody":
        rb = ob.rigid_body
        if plug in ("active", "act"):
            rb.kinematic = not bool(v)
        elif plug == "ignore":
            ob[dyn.RB_IGNORE] = bool(v)
            rb.enabled = not bool(v)
        elif plug in _RB_ATTRS:
            setattr(rb, _RB_ATTRS[plug], float(v))
        else:
            raise RuntimeError(f"setAttr: No object matches name: {attr}")
        return None
    if kind == "rigidSolver":
        raise RuntimeError(f"setAttr: {attr} is not settable here")
    old = _attrs(ob)[plug]
    _set_attrs(ob, {plug: (bool(v) if isinstance(old, bool) else float(v))})
    if _is_field(ob):
        _sync_field(ob)
    return None


def _kinematic_curve(ob):
    from .. import compat
    try:
        fcs = compat.id_fcurves(ob)
    except (AttributeError, TypeError):
        return None
    return next((fc for fc in fcs if fc.data_path == "rigid_body.kinematic"), None)


def keyframe(*args, **kwargs):
    """``keyframe``; ``-q -tc / -vc / -kc`` of a rigidBody's ``active`` (Blender: the keyed Animated switch)."""
    names = list(_flatten(args))
    if len(names) == 1 and (kwargs.get("query") or kwargs.get("q")):
        kind, ob, plug = _plug(names[0])
        if kind == "rigidBody" and plug in ("active", "act"):
            f = _Flags("keyframe", kwargs)
            f.get("query", "q")
            tc = f.get("timeChange", "tc", False)
            vc = f.get("valueChange", "vc", False)
            kc = f.get("keyframeCount", "kc", False)
            f.done()
            fc = _kinematic_curve(ob)
            keys = list(fc.keyframe_points) if fc is not None else []
            if kc:
                return len(keys)
            if not keys:
                return None
            if vc:
                return [0.0 if k.co[1] >= 0.5 else 1.0 for k in keys]
            if tc:
                return [float(k.co[0]) for k in keys]
            return len(keys)
    return _BASE["keyframe"](*args, **kwargs)


def listConnections(*args, **kwargs):
    """``listConnections obj -type rigidBody``: the object's rigidBody (Maya lists a shape by its transform)."""
    typ = kwargs.get("type", kwargs.get("t"))
    names = list(_flatten(args))
    if typ == "rigidBody" and len(names) == 1 and set(kwargs) <= {"type", "t"}:
        ob = bpy.data.objects.get(str(names[0]).rsplit("|", 1)[-1])
        if ob is not None and ob.rigid_body is not None and isinstance(ob.get(dyn.RIGID_BODY), str):
            return [ob.name]
    return _BASE["listConnections"](*args, **kwargs)

