# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 14a (Nucleus; parity scenarios 2400-2513, values from Maya 2027.3):

- nCloth: the cloth mesh lists its input shape (``clothShape``, an intermediate object) next to ``outputCloth1``;
  ``nClothShapeN.localSpaceOutput`` / ``isDynamic`` / ``restShapeMesh``. Display Input Mesh / Display Current Mesh
  (nClothDisplayInputMesh / nClothDisplayCurrentMesh: the Cloth modifier's display goes off / on and the shown
  shape takes its name), Delete History (nClothDeleteHistory: the creation history goes, the nCloth stays), Rest
  Shape (nClothRestToInputStart / nClothRestToInput / nClothRestToMesh), Convert nCloth Output Space
  (nClothLocalToWorld: the simulated mesh moves to a new ``polySurfaceN`` at the world origin holding
  ``outputClothN`` in world space, the cloth transform keeps the input shape; nClothWorldToLocal back).
- nConstraint: Component, Transform Constraint, Component to Component, Force Field, Point to Surface, Slide on
  Surface, Tearable Surface, Disable Collision, Attract to Matching Mesh, Weld Adjacent Borders, Exclude Collide
  Pairs make ``dynamicConstraintN`` (shape ``dynamicConstraintShapeN``, Maya's constraintMethod / connectionMethod;
  the cloth's members are a vertex group of the constraint's name, the Blender cloth's pin group for a Transform
  Constraint and its object-collision group for Disable Collision; a passive mesh gets its nRigid like Maya's).
  Add / Remove / Select Members, Remove Dynamic Constraint (dynamicConstraintRemove), Edit > Delete All by Type and
  Select > All by Type > Dynamic Constraints.
- Modify > Evaluate Nodes (``doEnableNodeItems true|false <type>``) of nCloth / nParticle / nRigid /
  dynamicConstraint: the node state (Blender: the Cloth / Collision modifier's display); Display > Hide / Show >
  nCloths, nParticles, nRigids, Dynamic Constraints.
- Fields/Solvers: Volume Curve (CreateCurveField: ``volumeAxisFieldN`` with the curve as its volume shape), Connect
  to Time (ConnectToTime; ``disconnectAttr time1.outTime <particle>.currentTime``), Initial State > Set for All
  Dynamic (SaveInitialStateAll), Create Barrier Constraint (CreateBarrierConstraint).
- nParticles: ``particle -e -order -attribute position -vectorValue`` / ``-q -order -attribute``, Goal (``goal``,
  ``goalWeight[N]``), Create Springs (CreateSpring: ``springN``), Create Emitter (NCreateEmitter: ``emitterN``,
  ``nParticleN``, ``nucleus1``), ``emitter``, Use Selected Emitter.

Blender's cloth has no Maya nConstraint solver (no tearing, welding, sliding, attraction between meshes); the
constraints are the Maya nodes with their attributes and members. Loaded by cmds_shim.py (``__all__`` are the
commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from ..operators import maya_dynamics as dyn

_WRAPPED = ["getAttr", "setAttr", "listRelatives", "listConnections", "disconnectAttr", "connectAttr", "nodeType",
            "objExists", "particle", "select"]
_CONSTRAINT_MEL = ["nConstraintComponent", "nConstraintTransform", "nConstraintComponentToComponent",
                   "nConstraintForceField", "nConstraintPointToSurface", "nConstraintSlideOnSurface",
                   "nConstraintTearableSurface", "nConstraintDisableCollision", "nConstraintAttractToMatch",
                   "nConstraintWeldBorders", "nConstraintCollisionExclusion", "nConstraintAddMembers",
                   "nConstraintRemoveMembers", "nConstraintSelectMembers", "dynamicConstraintRemove"]
_CLOTH_MEL = ["nClothDeleteHistory", "nClothDisplayInputMesh", "nClothDisplayCurrentMesh", "nClothRestToInputStart",
              "nClothRestToInput", "nClothRestToMesh", "nClothLocalToWorld", "nClothWorldToLocal"]
_HIDE = {"NCloths": "nCloth", "NParticles": "nParticle", "NRigids": "nRigid",
         "DynamicConstraints": "dynamicConstraint"}
_RUNTIME = (["DeleteAllDynamicConstraints", "SelectAllDynamicConstraints", "CreateCurveField", "ConnectToTime",
             "SaveInitialStateAll", "CreateBarrierConstraint", "Goal", "CreateSpring", "NCreateEmitter",
             "UseSelectedEmitter"] + ["Hide" + k for k in _HIDE] + ["Show" + k for k in _HIDE])
__all__ = _WRAPPED + _CONSTRAINT_MEL + _CLOTH_MEL + _RUNTIME + ["doEnableNodeItems", "goal", "emitter"]
MEL_PROCS = tuple(_CONSTRAINT_MEL + _CLOTH_MEL + ["doEnableNodeItems"])

_BASE = {}
ATTRS = "allset_r14a_attrs"            # a Nucleus node object: its Maya attribute values (beside the defaults)
INPUT_SHAPE = "allset_r14a_input_shape"  # nCloth > Local Space -> World Space: the cloth transform's input shape name
WORLD_OUTPUT = "allset_r14a_world_output"  # ... its world-space output object (polySurfaceN)
LOCAL_OF = "allset_r14a_local_of"      # the world-space output: the cloth transform it came from
TIME_OFF = "allset_r14a_time_off"      # a particle object whose currentTime isn't driven by time1
GOALS = "allset_r14a_goals"            # a particle object: its goal objects (goal -g)
EMITTERS = "allset_r14a_emitters"      # a particle object: the emitters connected to it (Use Selected Emitter)
TARGETS = "allset_r14a_targets"        # a dynamicConstraint: the Nucleus objects it connects
MEMBER_MESHES = "allset_r14a_members"  # a dynamicConstraint: the meshes whose vertex group holds its members
PICKED = "allset_r14a_picked"          # scene: objects selected with components (``select dynamicConstraint1 v.vtx[1]``)

# Maya's defaults of the attributes the kit keeps per Nucleus node type
DEFAULTS = {
    "nCloth": {"localSpaceOutput": True, "isDynamic": True, "nodeState": 0},
    "nRigid": {"isDynamic": True, "nodeState": 0},
    "nParticle": {"isDynamic": True, "nodeState": 0},
    "particle": {"isDynamic": True, "nodeState": 0},
    "dynamicConstraint": {"enable": True, "constraintMethod": 1, "connectionMethod": 0, "nodeState": 0},
    "spring": {"stiffness": 1.0, "damping": 0.2, "restLength": 0.0, "nodeState": 0},
}
# nConstraint menu item -> (constraintMethod, connectionMethod, placed at the members' centre, the selected
# non-cloth meshes become nRigids, vertex selection taken to its edges' vertices) as Maya 2027 makes them
CONSTRAINTS = {
    "nConstraintComponent": (1, 0, False, False, True),
    "nConstraintTransform": (1, 0, True, False, False),
    "nConstraintComponentToComponent": (1, 2, False, False, False),
    "nConstraintForceField": (1, 0, True, False, False),
    "nConstraintPointToSurface": (1, 0, False, True, False),
    "nConstraintSlideOnSurface": (1, 0, False, True, False),
    "nConstraintTearableSurface": (0, 1, False, False, False),
    "nConstraintDisableCollision": (1, 0, True, False, False),
    "nConstraintAttractToMatch": (1, 0, False, True, False),
    "nConstraintWeldBorders": (0, 1, False, False, False),
    "nConstraintCollisionExclusion": (1, 2, False, False, False),
}
# Maya connects an emitter to a particle shape with these plugs (listConnections lists one entry per connection)
EMITTER_PLUGS = ("newParticles", "emitterDataInput", "emitterDataOutput", "sweptGeometry", "seed", "inheritFactor")


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _ops():
    from . import cmds_dyn_ops
    return cmds_dyn_ops


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


# --- Nucleus nodes and their attributes ----------------------------------------------------------------------------

def _kind(ob):
    t = ob.get("allset_shape_type") if ob is not None else None
    return t if isinstance(t, str) and t in DEFAULTS else None


def _node(name):
    """The Nucleus object a node name (transform or shape) stands for, else None."""
    short = str(name).rsplit("|", 1)[-1]
    ob = bpy.data.objects.get(short)
    if ob is not None:
        return ob if _kind(ob) else None
    for o in bpy.context.scene.objects:
        if _kind(o) and _shim.shape_of(o) == short:
            return o
    return None


def _attrs(ob):
    vals = dict(DEFAULTS.get(_kind(ob), {}))
    own = ob.get(ATTRS)
    if own is not None:
        vals.update(own.to_dict() if hasattr(own, "to_dict") else dict(own))
    return vals


def _set(ob, **vals):
    own = ob.get(ATTRS)
    store = own.to_dict() if hasattr(own, "to_dict") else dict(own or {})
    store.update(vals)
    ob[ATTRS] = store


def _by_kind(kind):
    return sorted((o for o in bpy.context.scene.objects if _kind(o) == kind), key=lambda o: o.name)


def _virtual_shapes():
    """{shape name: owner object} of the intermediate shapes the kit keeps no data for: an nCloth mesh's input
    (or, with Display Input Mesh, its output) shape; a world-space cloth transform's input shape."""
    out = {}
    for ob in bpy.context.scene.objects:
        if ob.type == 'MESH' and any(md.type == 'CLOTH' for md in dyn.dyn_modifiers(ob)):
            hidden = ob.get(dyn.SHOW_INPUT) or (None if ob.get(LOCAL_OF) else ob.get("allset_dyn_shape"))
            if isinstance(hidden, str):
                out[hidden] = ob
        name = ob.get(INPUT_SHAPE)
        if isinstance(name, str):
            out[name] = ob
    return out


def _split(attr):
    text = str(attr)
    if "." not in text:
        return None, None
    node, plug = text.split(".", 1)
    return node.rsplit("|", 1)[-1], plug


def getAttr(*args, **kwargs):
    """``getAttr``; also the Nucleus nodes' attributes (nCloth localSpaceOutput / isDynamic, dynamicConstraint
    constraintMethod / connectionMethod / enable, goalWeight[N] ...) and an nCloth's intermediate input shape."""
    if len(args) == 1 and not set(kwargs) - {"time", "t"}:
        node, plug = _split(args[0])
        if node is not None:
            virtual = _virtual_shapes()
            if node in virtual and bpy.data.objects.get(node) is None:
                if plug in ("intermediateObject", "io"):
                    return True
                if plug in ("visibility", "v"):
                    return True
            ob = _node(node)
            if ob is not None:
                vals = _attrs(ob)
                if plug in vals:
                    return vals[plug]
    return _BASE["getAttr"](*args, **kwargs)


def setAttr(*args, **kwargs):
    """``setAttr``; also the Nucleus nodes' attributes kept here (an nCloth's localSpaceOutput ...)."""
    if len(args) == 2 and not set(kwargs) - {"type", "typ"}:
        node, plug = _split(args[0])
        ob = _node(node) if node is not None else None
        if ob is not None and plug in _attrs(ob) and plug not in ("visibility", "v"):
            old = _attrs(ob)[plug]
            v = args[1]
            _set(ob, **{plug: bool(v) if isinstance(old, bool) else int(v) if isinstance(old, int) else float(v)})
            if plug in ("nodeState", "isDynamic", "enable"):
                _sync_state(ob)
            return None
    return _BASE["setAttr"](*args, **kwargs)


def listRelatives(*args, **kwargs):
    """``listRelatives -shapes``; an nCloth mesh also lists its intermediate input shape (Maya: clothShape)."""
    out = _BASE["listRelatives"](*args, **kwargs)
    names = list(_flatten(args))
    if len(names) != 1 or set(kwargs) - {"shapes", "s", "fullPath", "f", "path", "p"}:
        return out
    if not (kwargs.get("shapes") or kwargs.get("s")):
        return out
    owner = bpy.data.objects.get(str(names[0]).rsplit("|", 1)[-1])
    extra = [n for n, o in _virtual_shapes().items() if o is owner]
    if not extra:
        return out
    return extra + [n for n in (out or []) if n not in extra]


def nodeType(*args, **kwargs):
    """``nodeType``; an nCloth's intermediate shape is a mesh."""
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs and str(names[0]) in _virtual_shapes() \
            and bpy.data.objects.get(str(names[0])) is None:
        return "mesh"
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    """``objExists``; also an nCloth's intermediate shape."""
    if not kwargs and str(name).split(".")[0] in _virtual_shapes():
        return True
    return _BASE["objExists"](name, **kwargs)


def _particle_like(ob):
    return _kind(ob) in ("particle", "nParticle")


def listConnections(*args, **kwargs):
    """``listConnections``; also ``<particle>.currentTime`` (time1), ``<nCloth>.restShapeMesh`` / ``inputMesh``,
    ``<particle> -type pointEmitter`` (Use Selected Emitter)."""
    names = list(_flatten(args))
    if len(names) == 1:
        node, plug = _split(names[0]) if "." in str(names[0]) else (str(names[0]).rsplit("|", 1)[-1], None)
        ob = _node(node)
        allowed = {"source", "s", "destination", "d", "shapes", "sh", "plugs", "p"}
        if ob is not None and plug is not None and not set(kwargs) - allowed:
            src = kwargs.get("source", kwargs.get("s", True))
            plugs = kwargs.get("plugs", kwargs.get("p", False))
            if _particle_like(ob) and plug in ("currentTime", "cti"):
                if not src or ob.get(TIME_OFF):
                    return None
                return ["time1.outTime"] if plugs else ["time1"]
            if _kind(ob) == "nCloth" and plug in ("restShapeMesh", "rsm", "inputMesh", "imsh"):
                if not src:
                    return None
                key = "restShapeMesh" if plug in ("restShapeMesh", "rsm") else "inputMesh"
                shape = _attrs(ob).get(key) if key == "restShapeMesh" else _input_shape_of(ob)
                if not shape:
                    return None
                if kwargs.get("shapes", kwargs.get("sh")):
                    return [shape]
                owner = _shape_owner(shape)
                return [owner.name if owner is not None else shape]
        typ = kwargs.get("type", kwargs.get("t"))
        if ob is not None and plug is None and typ == "pointEmitter" and set(kwargs) <= {"type", "t"}:
            ems = [n for n in ob.get(EMITTERS, ()) if bpy.data.objects.get(n) is not None]
            return [n for n in ems for _p in EMITTER_PLUGS] or None
    return _BASE["listConnections"](*args, **kwargs)


def _time_plug(src, dst):
    s_node, s_plug = _split(src)
    d_node, d_plug = _split(dst)
    if s_node != "time1" or s_plug not in ("outTime", "o"):
        return None
    ob = _node(d_node) if d_node else None
    return ob if ob is not None and _particle_like(ob) and d_plug in ("currentTime", "cti") else None


def disconnectAttr(*args, **kwargs):
    """``disconnectAttr``; also ``time1.outTime`` from a particle shape's ``currentTime``."""
    names = list(_flatten(args))
    if len(names) == 2 and not kwargs:
        ob = _time_plug(names[0], names[1])
        if ob is not None:
            ob[TIME_OFF] = True
            return None
    return _BASE["disconnectAttr"](*args, **kwargs)


def connectAttr(*args, **kwargs):
    """``connectAttr``; also ``time1.outTime`` to a particle shape's ``currentTime``."""
    names = list(_flatten(args))
    if len(names) == 2 and not set(kwargs) - {"force", "f"}:
        ob = _time_plug(names[0], names[1])
        if ob is not None:
            if TIME_OFF in ob:
                del ob[TIME_OFF]
            return None
    return _BASE["connectAttr"](*args, **kwargs)


def select(*args, **kwargs):
    """``select``; objects named together with components (``select dynamicConstraint1 cloth.vtx[10:11]``,
    ``select cloth.vtx[0:4] box``) stay picked for the nConstraint commands while the components are edited (the
    kit's selection is the components then)."""
    names = [str(n) for n in _flatten(args)]
    result = _BASE["select"](*args, **kwargs)
    scene = bpy.context.scene
    comps = [n for n in names if "." in n]
    obs = [n.rsplit("|", 1)[-1] for n in names if "." not in n]
    obs = [n for n in obs if bpy.data.objects.get(n) is not None]
    if comps and obs and set(kwargs) <= {"replace", "r"}:
        scene[PICKED] = obs
    elif PICKED in scene:
        del scene[PICKED]
    return result


def _picked():
    """The selected objects, with the ones picked together with components (see ``select``)."""
    sel = list(_shim._selection())
    if bpy.context.mode == 'EDIT_MESH':
        for n in bpy.context.scene.get(PICKED, ()):
            ob = bpy.data.objects.get(n)
            if ob is not None and ob not in sel:
                sel.append(ob)
    return sel


# --- nCloth ---------------------------------------------------------------------------------------------------------

def _shape_owner(shape):
    for ob in bpy.context.scene.objects:
        if _shim.shape_of(ob) == shape:
            return ob
    return _virtual_shapes().get(shape)


def _cloth_mesh(cloth):
    return bpy.data.objects.get(str(cloth.get(dyn.DYN_INPUT, "")))


def _input_shape_of(cloth):
    """The input (intermediate) shape name of nCloth object ``cloth``."""
    mesh = _cloth_mesh(cloth)
    if mesh is None:
        return None
    src = bpy.data.objects.get(str(mesh.get(LOCAL_OF, "")))
    if src is not None:
        return src.get(INPUT_SHAPE)
    if mesh.get(dyn.SHOW_INPUT):
        return mesh.data.name
    v = mesh.get("allset_dyn_shape")
    return v if isinstance(v, str) else None


def _cloths(cmd):
    """(nCloth object, mesh) of the selection: the selected cloth meshes, their transforms or nCloth nodes."""
    sel = _shim._selection()
    names = {o.name for o in sel}
    for o in sel:
        if o.get(WORLD_OUTPUT):
            names.add(str(o[WORLD_OUTPUT]))
    out = []
    for cloth in _by_kind("nCloth"):
        mesh = _cloth_mesh(cloth)
        if mesh is not None and (cloth.name in names or mesh.name in names):
            out.append((cloth, mesh))
    if not out:
        raise RuntimeError(f"{cmd}: select an nCloth object")
    return out


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _transform_mesh(mesh, mat):
    """``mesh``'s points moved by ``mat``; a live creation node (polyPlane1) stays live."""
    from ..operators import prim_history
    owner = prim_history.owner_of(mesh)
    live = owner is not None and prim_history.is_valid(owner)
    mesh.data.transform(mat)
    if live and owner is mesh.data:
        owner[prim_history.KEY]["sig"] = prim_history.signature(owner)


def _cloth_mod(mesh):
    return next((md for md in dyn.dyn_modifiers(mesh) if md.type == 'CLOTH'), None)


def nClothDisplayInputMesh(*args, **kwargs):
    """nCloth > Display Input Mesh: the input shape is shown (the Cloth modifier's display off, the mesh takes the
    input shape's name), the output shape becomes the intermediate one."""
    _runtime("nClothDisplayInputMesh", args, kwargs)
    for _cloth, mesh in _cloths("nClothDisplayInputMesh"):
        if mesh.get(dyn.SHOW_INPUT) or mesh.get(LOCAL_OF):
            continue
        md = _cloth_mod(mesh)
        out_name = mesh.data.name
        mesh[dyn.SHOW_INPUT] = out_name
        if md is not None:
            md.show_viewport = md.show_render = False
        mesh.data.name = str(mesh.get("allset_dyn_shape", out_name))
    _shim._view_layer()
    return None


def nClothDisplayCurrentMesh(*args, **kwargs):
    """nCloth > Display Current Mesh: the simulated output shape is shown again."""
    _runtime("nClothDisplayCurrentMesh", args, kwargs)
    for _cloth, mesh in _cloths("nClothDisplayCurrentMesh"):
        out_name = mesh.get(dyn.SHOW_INPUT)
        if not isinstance(out_name, str):
            continue
        del mesh[dyn.SHOW_INPUT]
        md = _cloth_mod(mesh)
        if md is not None:
            md.show_viewport = md.show_render = True
        mesh.data.name = out_name
    _shim._view_layer()
    return None


def nClothDeleteHistory(*args, **kwargs):
    """nCloth > Delete History: the cloth mesh's construction history goes (its creation node, modelling
    modifiers), the nCloth and its time1 stay."""
    _runtime("nClothDeleteHistory", args, kwargs)
    from ..operators import extrude, history, mesh_maya, prim_history
    context = bpy.context
    for _cloth, mesh in _cloths("nClothDeleteHistory"):
        mesh_maya.drop_history_inputs(mesh)
        extrude.park(mesh.name)
        prim_history.drop(mesh)
        keep = {md.name for md in dyn.dyn_modifiers(mesh)} | {md.name for md in mesh.modifiers
                                                              if history.is_preview(md)}
        if any(md.name not in keep for md in mesh.modifiers):
            history._bake(context, mesh, keep)
    _shim._view_layer()
    return None


def _set_rest(cmd, shape_for):
    for cloth, mesh in _cloths(cmd):
        rest = shape_for(cloth, mesh)
        _set(cloth, restShapeMesh=rest or "")
        owner = _rest_owner(rest)
        if owner is not None and owner is not mesh:
            mesh[dyn.REST_MESH] = owner.name
        elif dyn.REST_MESH in mesh:
            del mesh[dyn.REST_MESH]


def _rest_owner(shape):
    ob = _shape_owner(shape) if shape else None
    return ob if ob is not None and ob.type == 'MESH' else None


def nClothRestToInputStart(*args, **kwargs):
    """nCloth > Rest Shape > Set Rest To Start Shape: no rest shape mesh connected (the start shape is the rest)."""
    _runtime("nClothRestToInputStart", args, kwargs)
    _set_rest("nClothRestToInputStart", lambda cloth, mesh: None)
    return None


def nClothRestToInput(*args, **kwargs):
    """nCloth > Rest Shape > Connect Input Mesh to Rest Shape: the input shape drives restShapeMesh."""
    _runtime("nClothRestToInput", args, kwargs)
    _set_rest("nClothRestToInput", lambda cloth, mesh: _input_shape_of(cloth))
    return None


def nClothRestToMesh(*args, **kwargs):
    """nCloth > Rest Shape > Connect Selected Mesh to Rest Shape: the first selected mesh (not a cloth) drives the
    selected cloth's restShapeMesh; its history becomes part of the cloth's."""
    _runtime("nClothRestToMesh", args, kwargs)
    cloth_meshes = {m.name for _c, m in _cloths("nClothRestToMesh")}
    rest = next((o for o in _shim._selection() if o.type == 'MESH' and o.name not in cloth_meshes), None)
    if rest is None:
        raise RuntimeError("nClothRestToMesh: select a mesh, then the nCloth")
    _set_rest("nClothRestToMesh", lambda cloth, mesh: _shim.shape_of(rest))
    return None


def nClothLocalToWorld(*args, **kwargs):
    """nCloth > Convert nCloth Output Space > Local Space -> World Space: the simulated mesh moves to a new
    ``polySurfaceN`` at the world origin (its points in world space, the output shape selected); the cloth transform
    stays where it was with the input shape."""
    _runtime("nClothLocalToWorld", args, kwargs)
    ops = _ops()
    made = []
    for cloth, mesh in _cloths("nClothLocalToWorld"):
        if mesh.get(LOCAL_OF):
            made.append(mesh)
            continue
        if mesh.get(dyn.SHOW_INPUT):
            nClothDisplayCurrentMesh()
        name, parent, mat = mesh.name, mesh.parent, mesh.matrix_world.copy()
        shape = mesh.data.name
        mesh.name = ops._next("polySurface")
        holder = ops._empty(name, display='PLAIN_AXES')
        holder.empty_display_size = 0.0
        holder.parent = parent
        holder.matrix_world = mat
        holder[INPUT_SHAPE] = str(mesh.get("allset_dyn_shape", shape))
        holder[WORLD_OUTPUT] = mesh.name
        for kid in list(mesh.children):
            km = kid.matrix_world.copy()
            kid.parent = holder
            kid.matrix_world = km
        mesh.parent = None
        _transform_mesh(mesh, mat)
        mesh.matrix_world.identity()
        mesh.data.name = shape
        mesh[LOCAL_OF] = holder.name
        cloth[dyn.DYN_INPUT] = mesh.name
        _set(cloth, localSpaceOutput=False)
        made.append(mesh)
    _shim._view_layer()
    ops._select(made, shapes=True)
    return None


def nClothWorldToLocal(*args, **kwargs):
    """nCloth > Convert nCloth Output Space > World Space -> Local Space: the output shape goes back under the cloth
    transform (local space); the ``polySurfaceN`` goes."""
    _runtime("nClothWorldToLocal", args, kwargs)
    back = []
    for cloth, mesh in _cloths("nClothWorldToLocal"):
        holder = bpy.data.objects.get(str(mesh.get(LOCAL_OF, "")))
        _set(cloth, localSpaceOutput=True)
        if holder is None:
            back.append(mesh)
            continue
        name, parent, mat = holder.name, holder.parent, holder.matrix_world.copy()
        shape = mesh.data.name
        for kid in list(holder.children):
            km = kid.matrix_world.copy()
            kid.parent = mesh
            kid.matrix_world = km
        bpy.data.objects.remove(holder)
        del mesh[LOCAL_OF]
        _transform_mesh(mesh, mat.inverted())
        mesh.name = name
        cloth[dyn.DYN_INPUT] = mesh.name
        mesh.parent = parent
        mesh.matrix_world = mat
        mesh.data.name = shape
        back.append(mesh)
    _shim._view_layer()
    _ops()._select(back, shapes=True)
    return None


# --- nConstraint ----------------------------------------------------------------------------------------------------

def _selected_vertices():
    """{mesh object: [vertex ids]} of the selected vertices (in selection order of the objects)."""
    out = {}
    for item in _shim.ls(selection=True, flatten=True) or ():
        text = str(item)
        if ".vtx[" not in text:
            continue
        name, rest = text.split(".vtx[", 1)
        ob = bpy.data.objects.get(name.rsplit("|", 1)[-1])
        if ob is None or ob.type != 'MESH':
            continue
        out.setdefault(ob, []).append(int(rest.rstrip("]")))
    return out


def _edge_vertices(mesh, ids):
    """Maya's vertex selection taken to its edges, back to vertices: the vertices and their edge neighbours."""
    chosen = set(ids)
    out = set(chosen)
    for e in mesh.data.edges:
        a, b = e.vertices
        if a in chosen or b in chosen:
            out.update((a, b))
    return sorted(out)


def _cloth_of_mesh(mesh):
    return next((c for c in _by_kind("nCloth") if _cloth_mesh(c) is mesh), None)


def _nucleus_of_mesh(mesh):
    return next((c for c in _by_kind("nCloth") + _by_kind("nRigid") if _cloth_mesh(c) is mesh), None)


def _member_group(mesh, name):
    vg = mesh.vertex_groups.get(name)
    return vg if vg is not None else mesh.vertex_groups.new(name=name)


def _members(con):
    """[(mesh, sorted vertex ids)] of a dynamicConstraint's members (its vertex groups)."""
    out = []
    for mname in con.get(MEMBER_MESHES, ()):
        mesh = bpy.data.objects.get(mname)
        vg = mesh.vertex_groups.get(con.name) if mesh is not None and mesh.type == 'MESH' else None
        if vg is None:
            continue
        ids = [v.index for v in mesh.data.vertices if any(g.group == vg.index for g in v.groups)]
        out.append((mesh, ids))
    return out


def _centre(verts):
    from mathutils import Vector
    pts = [mesh.matrix_world @ mesh.data.vertices[i].co for mesh, ids in verts.items() for i in ids]
    if not pts:
        return None
    return sum(pts, Vector()) / len(pts)


def _make_constraint(cmd):
    method, connection, centred, rigids, to_edges = CONSTRAINTS[cmd]
    ops = _ops()
    verts = _selected_vertices()
    picked = _picked()
    _object_mode()
    objs = [o for o in picked if o.type == 'MESH']
    for mesh in verts:
        if mesh not in objs:
            objs.append(mesh)
    if not objs:
        raise RuntimeError(f"{cmd}: select nCloth vertices or objects")
    if rigids:
        passive = [o for o in objs if _nucleus_of_mesh(o) is None]
        if passive:
            keep = _shim._selection()
            _shim._select_only(passive)
            ops.makeCollideNCloth()
            _shim._select_only(keep)
    targets = [n for n in (_nucleus_of_mesh(o) for o in objs) if n is not None]
    con = ops._empty(ops._next("dynamicConstraint"), shape_type="dynamicConstraint")
    con.empty_display_type = 'SPHERE'
    con.empty_display_size = 0.0 if not centred else _shim._to_bu(0.1)
    _set(con, constraintMethod=method, connectionMethod=connection)
    con[TARGETS] = [t.name for t in targets]
    members = []
    for mesh in objs:
        if _cloth_of_mesh(mesh) is None:
            continue
        ids = verts.get(mesh)
        if ids is None:
            ids = list(range(len(mesh.data.vertices)))
        elif to_edges:
            ids = _edge_vertices(mesh, ids)
        vg = _member_group(mesh, con.name)
        vg.add(ids, 1.0, 'REPLACE')
        members.append(mesh.name)
        md = _cloth_mod(mesh)
        if md is not None and cmd == "nConstraintTransform":
            md.settings.vertex_group_mass = con.name           # Blender: the members are pinned
        elif md is not None and cmd == "nConstraintDisableCollision":
            md.collision_settings.vertex_group_object_collisions = con.name
            md.collision_settings.vertex_group_self_collisions = con.name
    con[MEMBER_MESHES] = members
    if centred:
        c = _centre({m: ids for m, ids in verts.items()})
        if c is not None:
            con.location = c
    _shim._view_layer()
    ops._select([con], shapes=True)
    return None


def _constraint_cmd(cmd):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        return _make_constraint(cmd)
    fn.__name__ = cmd
    fn.__doc__ = f"nConstraint > {cmd[len('nConstraint'):]} (default options): ``dynamicConstraintN`` on the " \
                 "selected nCloth vertices / objects, its shape selected."
    return fn


(nConstraintComponent, nConstraintTransform, nConstraintComponentToComponent, nConstraintForceField,
 nConstraintPointToSurface, nConstraintSlideOnSurface, nConstraintTearableSurface, nConstraintDisableCollision,
 nConstraintAttractToMatch, nConstraintWeldBorders, nConstraintCollisionExclusion) = (
    _constraint_cmd(c) for c in CONSTRAINTS)


def _selected_constraints(cmd, picked=None):
    cons = [o for o in (_picked() if picked is None else picked) if _kind(o) == "dynamicConstraint"]
    if not cons:
        raise RuntimeError(f"{cmd}: select a dynamicConstraint")
    return cons


def _edit_members(cmd, add):
    cons = _selected_constraints(cmd)
    verts = _selected_vertices()
    _object_mode()
    for con in cons:
        have = list(con.get(MEMBER_MESHES, ()))
        for mesh, ids in verts.items():
            vg = mesh.vertex_groups.get(con.name)
            if add:
                vg = vg or _member_group(mesh, con.name)
                vg.add(ids, 1.0, 'REPLACE')
                if mesh.name not in have:
                    have.append(mesh.name)
            elif vg is not None:
                vg.remove(ids)
        con[MEMBER_MESHES] = have


def nConstraintAddMembers(*args, **kwargs):
    """nConstraint > Add Members: the selected vertices join the selected dynamicConstraint."""
    _runtime("nConstraintAddMembers", args, kwargs)
    _edit_members("nConstraintAddMembers", True)
    return None


def nConstraintRemoveMembers(*args, **kwargs):
    """nConstraint > Remove Members: the selected vertices leave the selected dynamicConstraint."""
    _runtime("nConstraintRemoveMembers", args, kwargs)
    _edit_members("nConstraintRemoveMembers", False)
    return None


def nConstraintSelectMembers(*args, **kwargs):
    """nConstraint > Select Members: the selected dynamicConstraints' member vertices are selected."""
    _runtime("nConstraintSelectMembers", args, kwargs)
    picks = [f"{mesh.name}.vtx[{i}]" for con in _selected_constraints("nConstraintSelectMembers")
             for mesh, ids in _members(con) for i in ids]
    if picks:
        _shim.select(picks, replace=True)
    else:
        _shim.select(clear=True)
    return None


def _drop_constraint(con):
    for mname in con.get(MEMBER_MESHES, ()):
        mesh = bpy.data.objects.get(mname)
        if mesh is None or mesh.type != 'MESH':
            continue
        md = _cloth_mod(mesh)
        if md is not None:
            if md.settings.vertex_group_mass == con.name:
                md.settings.vertex_group_mass = ""
            cs = md.collision_settings
            if cs.vertex_group_object_collisions == con.name:
                cs.vertex_group_object_collisions = ""
            if cs.vertex_group_self_collisions == con.name:
                cs.vertex_group_self_collisions = ""
        vg = mesh.vertex_groups.get(con.name)
        if vg is not None:
            mesh.vertex_groups.remove(vg)
    bpy.data.objects.remove(con)


def dynamicConstraintRemove(*args, **kwargs):
    """nConstraint > Remove Dynamic Constraint: the selected dynamicConstraints go (their members with them)."""
    _runtime("dynamicConstraintRemove", args, kwargs)
    for con in _selected_constraints("dynamicConstraintRemove"):
        _drop_constraint(con)
    _shim._view_layer()
    _shim.select(clear=True)
    return None


def DeleteAllDynamicConstraints(*args, **kwargs):
    """Edit > Delete All by Type > Dynamic Constraints."""
    _runtime("DeleteAllDynamicConstraints", args, kwargs)
    for con in _by_kind("dynamicConstraint"):
        _drop_constraint(con)
    _shim._view_layer()
    _shim.select(clear=True)
    return None


def SelectAllDynamicConstraints(*args, **kwargs):
    """Select > All by Type > Dynamic Constraints: the dynamicConstraint transforms."""
    _runtime("SelectAllDynamicConstraints", args, kwargs)
    _ops()._select(_by_kind("dynamicConstraint"))
    return None


# --- Evaluate Nodes / Hide / Show -----------------------------------------------------------------------------------

def _sync_state(ob):
    """A Nucleus node's evaluation -> its Blender modifier (Cloth / Collision on the mesh) display."""
    a = _attrs(ob)
    on = bool(a.get("isDynamic", True)) and bool(a.get("enable", True)) and int(a.get("nodeState", 0)) == 0
    mesh = _cloth_mesh(ob) if _kind(ob) in ("nCloth", "nRigid") else None
    if mesh is None or mesh.get(dyn.SHOW_INPUT):
        return
    md = mesh.modifiers.get(_shim.shape_of(ob))
    if md is not None:
        md.show_viewport = md.show_render = on


def doEnableNodeItems(state, node_type, *args, **kwargs):
    """Modify > Evaluate Nodes > <type> (``doEnableNodeItems true|false <type>``): every node of that type gets
    nodeState Normal / Has No Effect (Maya leaves isDynamic / enable as they are)."""
    _Flags("doEnableNodeItems", kwargs).done()
    if args:
        raise TypeError("doEnableNodeItems: state and node type only")
    on = str(state).strip().lower() in ("true", "1", "on", "yes")
    kind = str(node_type).strip()
    if kind not in DEFAULTS:
        raise RuntimeError(f"doEnableNodeItems: unknown node type {kind}")
    for ob in _by_kind(kind):
        _set(ob, nodeState=0 if on else 1)
        _sync_state(ob)
    return None


def _show(cmd, kind, visible):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        for ob in _by_kind(kind):
            _shim.setAttr(ob.name + ".visibility", visible)
            if not visible:
                ob.select_set(False)
        _shim._view_layer()
        if not visible:
            _shim.select(clear=True)
        return None
    fn.__name__ = cmd
    fn.__doc__ = f"Display > {'Show' if visible else 'Hide'} > {cmd[4:]}: the {kind} transforms' visibility."
    return fn


HideNCloths, HideNParticles, HideNRigids, HideDynamicConstraints = (
    _show("Hide" + k, v, False) for k, v in _HIDE.items())
ShowNCloths, ShowNParticles, ShowNRigids, ShowDynamicConstraints = (
    _show("Show" + k, v, True) for k, v in _HIDE.items())


# --- Fields/Solvers -------------------------------------------------------------------------------------------------

def CreateCurveField(*args, **kwargs):
    """Fields/Solvers > Volume Curve: a ``volumeAxisFieldN`` whose volume shape is the selected curve (Maya
    volumeShape 7, curve); selected."""
    _runtime("CreateCurveField", args, kwargs)
    ops = _ops()
    curves = [o for o in _shim._selection() if o.type == 'CURVE']
    if not curves:
        raise RuntimeError("CreateCurveField: select a curve")
    made = []
    for curve in curves:
        f = ops._make_field("volumeAxisField", attrs={"volumeShape": 7.0})
        f["allset_r14a_volume_curve"] = curve.name
        made.append(f)
    _shim._view_layer()
    _shim._select_only(made)
    return None


def ConnectToTime(*args, **kwargs):
    """Fields/Solvers > Connect to Time: the selected particle objects' currentTime is driven by time1 again."""
    _runtime("ConnectToTime", args, kwargs)
    for ob in _shim._selection():
        if _particle_like(ob) and TIME_OFF in ob:
            del ob[TIME_OFF]
    return None


def SaveInitialStateAll(*args, **kwargs):
    """Fields/Solvers > Initial State > Set for All Dynamic: the particles' current state is their start state
    (the kit's particles keep their positions: nothing changes)."""
    _runtime("SaveInitialStateAll", args, kwargs)
    return None


def CreateBarrierConstraint(*args, **kwargs):
    """Fields/Solvers > Create Barrier Constraint on the selected rigid body (Maya constraintType 5; Blender: a
    Generic constraint keeping the body above the barrier plane)."""
    _runtime("CreateBarrierConstraint", args, kwargs)
    return _shim.constrain(barrier=True)


# --- nParticles -----------------------------------------------------------------------------------------------------

def _pos_list(ob):
    data = ob.data
    if data is None or "position" not in data.attributes:
        return []
    n = len(data.points)
    flat = [0.0] * (3 * n)
    data.attributes["position"].data.foreach_get("vector", flat)
    return [flat[i:i + 3] for i in range(0, len(flat), 3)]


def particle(*args, **kwargs):
    """``particle``; also ``-e -order N -attribute position -vectorValue x y z`` and ``-q -order N -attribute
    position`` (one particle's position, Maya numbers)."""
    keys = set(kwargs)
    if keys & {"attribute", "at"} and keys & {"order", "o"}:
        f = _Flags("particle", kwargs)
        query = f.get("query", "q", False)
        edit = f.get("edit", "e", False)
        order = int(f.get("order", "o"))
        at = f.get("attribute", "at")
        vec = f.get("vectorValue", "vv")
        f.done()
        names = list(_flatten(args))
        ob = _node(names[0]) if names else next((o for o in _shim._selection() if _particle_like(o)), None)
        if ob is None or not _particle_like(ob):
            raise RuntimeError("particle: name the particle object")
        if at != "position":
            raise RuntimeError(f"particle: attribute {at} is not kept")
        pts = _pos_list(ob)
        if not 0 <= order < len(pts):
            raise RuntimeError(f"particle: no particle {order}")
        if query:
            return [_shim._from_bu(v) for v in _shim.to_maya(pts[order])]
        if edit and vec is not None:
            maya = []
            for p in pts:
                maya.append([_shim._from_bu(v) for v in _shim.to_maya(p)])
            maya[order] = [float(v) for v in vec]
            _ops()._set_points(ob, maya)
            return None
        raise RuntimeError("particle: -q or -e with -vectorValue")
    return _BASE["particle"](*args, **kwargs)


def goal(*args, **kwargs):
    """``goal particle -g obj [-w weight]`` = nParticles > Goal: the object becomes a goal of the particles
    (``goalWeight[N]``); ``-q -g`` lists the goal shapes."""
    f = _Flags("goal", kwargs)
    query = f.get("query", "q", False)
    target = f.get("goal", "g")
    weight = f.get("weight", "w")
    f.get("useTransformAsGoal", "utr", False)
    f.get("index", "i")
    f.done()
    names = list(_flatten(args))
    parts = [_node(n) for n in names] if names else [o for o in _shim._selection() if _particle_like(o)]
    parts = [o for o in parts if o is not None and _particle_like(o)]
    if not parts:
        raise RuntimeError("goal: name the particle object")
    if query:
        goals = [bpy.data.objects.get(n) for n in parts[0].get(GOALS, ())]
        return [_shim.shape_of(g) or g.name for g in goals if g is not None] or None
    targets = [_shim._object(n) for n in _flatten([target or []])]
    if not targets:
        raise RuntimeError("goal: -goal object")
    w = 0.5 if weight is None else float(weight)
    for ob in parts:
        have = list(ob.get(GOALS, ()))
        for t in targets:
            if t.name not in have:
                _set(ob, **{f"goalWeight[{len(have)}]": w})
                have.append(t.name)
        ob[GOALS] = have
    return [ob.name for ob in parts]


def Goal(*args, **kwargs):
    """nParticles > Goal (default weight 0.5): the last selected object becomes the selected particles' goal."""
    _runtime("Goal", args, kwargs)
    sel = _shim._selection()
    parts = [o for o in sel if _particle_like(o)]
    targets = [o for o in sel if not _particle_like(o)]
    if not parts or not targets:
        raise RuntimeError("Goal: select particles, then the goal object")
    goal(*[p.name for p in parts], goal=targets[-1].name, weight=0.5)
    return None


def CreateSpring(*args, **kwargs):
    """nParticles > Create Springs (default options: wireframe, walk length 1): ``springN`` between the selected
    particle object's particles; selected."""
    _runtime("CreateSpring", args, kwargs)
    ops = _ops()
    parts = [o for o in _shim._selection() if _particle_like(o)]
    if not parts:
        raise RuntimeError("CreateSpring: select a particle object")
    ob = ops._empty(ops._next("spring"), shape_type="spring")
    ob.empty_display_size = 0.0
    ob["allset_dyn_target"] = parts[0].name
    _shim._view_layer()
    _shim._select_only([ob])
    return None


def _emitter(name=None, pos=(0.0, 0.0, 0.0), attrs=None, parent=None):
    ops = _ops()
    em = ops._empty(ops._unique(name) if name else ops._next("emitter"), "pointEmitter", parent=parent)
    vals = {"emitterType": 0.0, "rate": 100.0, "speed": 1.0, "speedRandom": 0.0, "minDistance": 0.0,
            "maxDistance": 0.0}
    vals.update(attrs or {})
    ops._set_attrs(em, vals)
    em.location = ops._maya_pos(pos)
    return em


_EMITTER_TYPES = {"omni": 0.0, "direction": 1.0, "dir": 1.0, "surface": 2.0, "surf": 2.0, "curve": 3.0,
                  "volume": 4.0, "vol": 4.0}


def emitter(*args, **kwargs):
    """``emitter [-n name] [-pos x y z] [-type omni|direction|...] [-rate r] [-speed s]`` = nParticles > Create
    Emitter without particles: a ``pointEmitter`` (``emitterN``); returns its name."""
    f = _Flags("emitter", kwargs)
    name = f.get("name", "n")
    pos = f.get("position", "pos")
    typ = f.get("type", "typ")
    rate = f.get("rate", "r")
    speed = f.get("speed", "spd")
    for long, short in (("directionX", "dx"), ("directionY", "dy"), ("directionZ", "dz"), ("spread", "sp"),
                        ("minDistance", "mnd"), ("maxDistance", "mxd"), ("speedRandom", "srn")):
        f.get(long, short)
    f.done()
    if list(_flatten(args)):
        raise RuntimeError("emitter: emitting from objects is not supported here (use Emit from Object)")
    attrs = {}
    if typ is not None:
        attrs["emitterType"] = _EMITTER_TYPES.get(str(typ), 0.0)
    if rate is not None:
        attrs["rate"] = float(rate)
    if speed is not None:
        attrs["speed"] = float(speed)
    em = _emitter(name, pos or (0.0, 0.0, 0.0), attrs)
    _shim._view_layer()
    _shim._select_only([em])
    return [em.name]


def NCreateEmitter(*args, **kwargs):
    """nParticles > Create Emitter (default options): an omni ``emitterN`` at the origin emitting into a new
    ``nParticleN`` (and ``nucleus1``); the emitter is selected."""
    _runtime("NCreateEmitter", args, kwargs)
    em = _emitter()
    part = _ops()._particle_object("nParticle", None, [])
    em["allset_dyn_target"] = part.name
    part[EMITTERS] = [em.name]
    _shim._view_layer()
    _shim._select_only([em])
    return None


def UseSelectedEmitter(*args, **kwargs):
    """nParticles > Use Selected Emitter: the selected emitter emits into the selected particle objects."""
    _runtime("UseSelectedEmitter", args, kwargs)
    sel = _shim._selection()
    parts = [o for o in sel if _particle_like(o)]
    ems = [o for o in sel if o.get("allset_node_type") == "pointEmitter"]
    if not parts or not ems:
        raise RuntimeError("UseSelectedEmitter: select particles and an emitter")
    for part in parts:
        have = list(part.get(EMITTERS, ()))
        for em in ems:
            if em.name not in have:
                have.append(em.name)
            em["allset_dyn_target"] = part.name
        part[EMITTERS] = have
    return None
