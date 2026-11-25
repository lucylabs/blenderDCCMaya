# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 11b (parity scenarios 1932-1956; values from Maya 2027.3):

- Maya node types without a Blender counterpart, kept so scripts can make, list and select them:
  ``createNode follicle`` (``follicleN`` / ``follicleShapeN``: an Empty; returns the shape like Maya),
  ``createNode brush`` (a Paint Effects ``brushN``: a data node, no object), ``container -n asset1 -addNode ...``
  (an asset: a data node holding its members' names; ``container -q -nodeList``), the MEL procedure
  ``create3DFluid xres yres zres xsize ysize zsize`` (``fluidN`` / ``fluidShapeN``: a cube Empty the container's
  size; Blender's fluid domain needs a mesh and a bake, so none is set up). ``nodeType`` / ``objExists`` /
  ``ls -type`` / ``delete`` know the data nodes; Select > All by Type > Fluids / Assets / Follicles / Brushes and
  Edit > Delete All by Type > Fluids.
- Create > Construction Plane (``planeN`` / ``planeShapeN``: a sketchPlane Empty, Maya's rotate 0 0 90 and scale
  12 12 1; ``ls -type plane`` lists it), Create > Volume Primitives > Sphere / Cube / Cone (``createImplicitVolume``:
  ``sphere1`` / ``box1`` / ``cone1`` with a renderSphere / renderBox / renderCone shape, an Empty of that shape,
  and its volumeFog material ``sphereFog`` / ``cubeFog`` / ``coneFog``; the shape is selected like Maya's),
  Create > Lights > Volume Light (``volumeLightN``: a Blender point light typed volumeLight).
- Deform > Add Tweak (``tweakN`` in the shape's history; Blender keeps moved points in the mesh itself),
  Edit Mesh > Assign Invisible Faces (``polyHole -assignHole 1``: the faces carry the ``allset_poly_hole`` face
  attribute, ``polyHoleFaceN`` in the history; Blender has no invisible faces, they still draw),
  Deform > Blend Shape > Bake Topology To Targets (each target named by a base's shape key gets the base's current
  topology with its key's points, as a new shape; the base's history before the blendShape is baked).
- Visualize > Create Animated Sweep (defaults: a NURBS curve copy per frame 1 to 10 in ``snapshotNGroup``, lofted
  into ``loftedSurfaceN``, which is selected).
- Mesh > Smooth Proxy > Toggle Proxy Display / Both Proxy and Subdiv Display on the selection (the kit's proxy is
  its Subsurf modifier, operators/global_keys4.py: no second mesh).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bmesh
import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["createNode", "nodeType", "objExists", "ls", "delete"]
_RUNTIME = ["SelectAllFluids", "DeleteAllFluids", "SelectAllAssets", "SelectAllFollicles", "SelectAllBrushes",
            "CreateConstructionPlane", "CreateVolumeSphere", "CreateVolumeCube", "CreateVolumeCone",
            "CreateVolumeLight", "AddTweak", "PolyAssignSubdivHole", "BakeTopologyToTargets", "AnimationSweep",
            "ToggleProxyDisplay", "BothProxySubdivDisplay"]
__all__ = _WRAPPED + _RUNTIME + ["container", "create3DFluid", "polyHole"]
MEL_PROCS = ("create3DFluid",)

_BASE = {}
NODES_PROP = "allset_r11b_nodes"     # scene: {node name: {"type": Maya type, "members": [names]}} (brush, container)
FLUID_PROP = "allset_fluid"          # fluid Empty: {"resolution": [x, y, z], "dimensions": [x, y, z]}
FOG_PROP = "allset_volume_fog"       # volume primitive Empty: its volumeFog material's name
HOLE_ATTR = "allset_poly_hole"       # mesh face attribute (INT): 1 = an invisible face (polyHole -assignHole 1)
DATA_TYPES = ("brush", "container")
# Maya's base type of a shape type (ls -type plane lists sketchPlane shapes)
_SHAPE_BASES = {"plane": ("sketchPlane",)}
# history nodes the kit notes in a shape's chain (operators/prim_history.py) that ls -type lists
_CHAIN_TYPES = ("tweak", "polyHoleFace")


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


# --- names / objects -------------------------------------------------------------------------------------------------

def _nodes(create=False):
    scene = bpy.context.scene
    if NODES_PROP not in scene:
        if not create:
            return {}
        scene[NODES_PROP] = {}
    return scene[NODES_PROP]


def _node(name):
    d = _nodes().get(str(name).rsplit("|", 1)[-1])
    return d.to_dict() if hasattr(d, "to_dict") else d


def _taken():
    from . import cmds_nodes
    names = cmds_nodes._all_names()
    names |= {s for s in (_shim.shape_of(o) for o in bpy.data.objects) if s}
    names |= set(_nodes().keys())
    return names


def _next(base, taken=None):
    from ..operators import naming
    taken = _taken() if taken is None else taken
    return f"{base}{naming.next_number(base, taken)}"


def _unique(name):
    from ..operators import naming
    taken = _taken()
    return name if name not in taken else _next(naming.base_name(name), taken)


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _empty(base, shape_type, name=None, display='PLAIN_AXES', size=1.0, shape_base=None):
    """A new Empty standing for a Maya ``shape_type`` shape: ``<base>N`` with ``<shape_base>ShapeN`` (Maya's numbering:
    one number past both names taken)."""
    from ..operators import naming
    _object_mode()
    taken = _taken()
    shape_base = shape_base or base
    if name:
        tname = _unique(str(name))
        sname = _shim.shape_name_for(tname)
    else:
        n = naming.next_number(base, taken, taken, shape_base + "Shape")
        tname, sname = f"{base}{n}", f"{shape_base}Shape{n}"
    ob = bpy.data.objects.new(tname, None)
    ob.empty_display_type = display
    ob.empty_display_size = size
    ob["allset_shape_type"] = shape_type
    ob["allset_shape_name"] = sname
    (bpy.context.collection or bpy.context.scene.collection).objects.link(ob)
    _shim.new_rotation_mode(ob)
    _shim._view_layer()
    return ob


def _by_shape(*kinds):
    return sorted((o for o in bpy.context.scene.objects if o.get("allset_shape_type") in kinds and o.data is None),
                  key=lambda o: o.name)


def _select_objects(obs):
    if obs:
        _shim.select([o.name for o in obs], replace=True)
    else:
        _shim.select(clear=True)


def _select_data(kind):
    from . import cmds_nodes
    names = sorted(n for n, d in _nodes().items() if d.get("type") == kind)
    if names:
        cmds_nodes.select_nodes(names)
    else:
        _shim.select(clear=True)


# --- data nodes: brush, container ------------------------------------------------------------------------------------

def _new_data_node(kind, name=None, members=()):
    node = _unique(str(name)) if name else _next(kind)
    _nodes(create=True)[node] = {"type": kind, "members": list(members)}
    return node


def container(*args, **kwargs):
    """``container [-n name] [-addNode nodes]``: a Maya asset (a data node holding its members' names); ``-e
    -addNode / -removeNode``; ``-q -nodeList``. Returns the container's name."""
    f = _Flags("container", kwargs)
    name = f.get("name", "n")
    add = f.get("addNode", "an")
    remove = f.get("removeNode", "rn")
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    node_list = f.get("nodeList", "nl", False)
    f.get("force", "f", False)
    f.get("includeHierarchyBelow", "ihb", False)
    typ = f.get("type", "typ", "container")
    f.done()
    if typ != "container":
        raise RuntimeError(f"container: the kit can make only Maya's 'container' assets, not '{typ}'")
    names = [str(n) for n in _flatten(args)]
    add = [str(n) for n in _flatten([add])] if add is not None else []
    remove = [str(n) for n in _flatten([remove])] if remove is not None else []
    for n in add:
        if not _shim.objExists(n):
            raise RuntimeError(f"container: No object matches name: {n}")
    if query or edit:
        if len(names) != 1 or (_node(names[0]) or {}).get("type") != "container":
            raise RuntimeError("container: give one container")
        rec = _nodes()[names[0]]
        if query:
            if node_list:
                return list(rec.get("members", ())) or None
            raise RuntimeError("container: -query works with -nodeList")
        members = [m for m in rec.get("members", ()) if m not in remove]
        rec["members"] = members + [m for m in add if m not in members]
        return None
    return _new_data_node("container", name, dict.fromkeys(add))


def _brush(name=None):
    return _new_data_node("brush", name)


# --- follicle / fluid ------------------------------------------------------------------------------------------------

def _follicle(name=None):
    ob = _empty("follicle", "follicle", name, display='SPHERE', size=0.1)
    _shim._select_only([ob])
    return _shim.shape_of(ob)


def create3DFluid(*args):
    """MEL ``create3DFluid xres yres zres xsize ysize zsize``: ``fluidN`` / ``fluidShapeN``, a cube Empty of the
    container's size (Maya units). Returns the fluid shape's name."""
    vals = [float(a) for a in args]
    if len(vals) != 6:
        raise RuntimeError("create3DFluid: give x / y / z resolution and x / y / z size")
    res, dims = [int(v) for v in vals[:3]], vals[3:]
    ob = _empty("fluid", "fluidShape", display='CUBE', size=_shim._to_bu(max(dims)) / 2.0)
    ob[FLUID_PROP] = {"resolution": res, "dimensions": dims}
    _shim._select_only([ob])
    return _shim.shape_of(ob)


def SelectAllFluids(*args, **kwargs):
    """Select > All by Type > Fluids: every fluid container's transform."""
    _runtime("SelectAllFluids", args, kwargs)
    _select_objects(_by_shape("fluidShape"))


def DeleteAllFluids(*args, **kwargs):
    """Edit > Delete All by Type > Fluids: every fluid container, its transform too."""
    _runtime("DeleteAllFluids", args, kwargs)
    obs = _by_shape("fluidShape")
    for ob in obs:
        bpy.data.objects.remove(ob)
    _shim._view_layer()
    return None


def SelectAllAssets(*args, **kwargs):
    """Select > All by Type > Assets: every container node."""
    _runtime("SelectAllAssets", args, kwargs)
    _select_data("container")


def SelectAllFollicles(*args, **kwargs):
    """Select > All by Type > Follicles: every follicle's transform."""
    _runtime("SelectAllFollicles", args, kwargs)
    _select_objects(_by_shape("follicle"))


def SelectAllBrushes(*args, **kwargs):
    """Select > All by Type > Brushes: every Paint Effects brush node."""
    _runtime("SelectAllBrushes", args, kwargs)
    _select_data("brush")


# --- Create menu -----------------------------------------------------------------------------------------------------

# Create > Construction Plane: Maya's sketch plane stands in the YZ plane turned to XY, 12 units wide
PLANE_ROTATE = (0.0, 0.0, 90.0)
PLANE_SCALE = (12.0, 12.0, 1.0)


def CreateConstructionPlane(*args, **kwargs):
    """Create > Construction Plane (defaults): ``planeN`` with a sketchPlane shape, selected."""
    _runtime("CreateConstructionPlane", args, kwargs)
    ob = _empty("plane", "sketchPlane", display='PLAIN_AXES', size=0.5)
    for axis, r, s in zip("XYZ", PLANE_ROTATE, PLANE_SCALE):
        _shim.setAttr(f"{ob.name}.rotate{axis}", r)
        _shim.setAttr(f"{ob.name}.scale{axis}", s)
    _shim.select(ob.name, replace=True)
    return None


# kind -> (transform / shape base, Maya shape type, Empty display, fog material name)
_VOLUMES = {"sphere": ("sphere", "renderSphere", 'SPHERE', "sphereFog"),
            "cube": ("box", "renderBox", 'CUBE', "cubeFog"),
            "cone": ("cone", "renderCone", 'CONE', "coneFog")}
# Maya's cone stands on the grid, tip up: its transform (the sphere and cube keep the identity)
_VOLUME_PLACE = {"cone": {"translate": (0.0, 2.0, 0.0), "rotate": (-90.0, 0.0, 0.0), "scale": (2.5, 2.5, 2.0)}}


def _volume(kind):
    """``createImplicitVolume <kind>``: the render shape (an Empty of its form) and its volumeFog material; the shape
    is selected like Maya's."""
    from ..operators import material, render_more
    from .cmds_nodes import unique_node_name
    base, shape_type, display, fog = _VOLUMES[kind]
    ob = _empty(base, shape_type, display=display, size=1.0 if kind == "sphere" else 0.5)
    if material.maya_materials():
        material.ensure_defaults()
    mat = render_more.extra_material('VOLUME_FOG')
    mat.name = unique_node_name(fog, _taken() - {mat.name})
    mat.use_fake_user = True           # no Blender user (an Empty holds no material)
    ob[FOG_PROP] = mat.name
    for attr, values in _VOLUME_PLACE.get(kind, {}).items():
        for axis, v in zip("XYZ", values):
            _shim.setAttr(f"{ob.name}.{attr}{axis}", v)
    _shim.select(_shim.shape_of(ob), replace=True)
    return ob


def CreateVolumeSphere(*args, **kwargs):
    """Create > Volume Primitives > Sphere (createImplicitVolume sphere)."""
    _runtime("CreateVolumeSphere", args, kwargs)
    _volume("sphere")


def CreateVolumeCube(*args, **kwargs):
    """Create > Volume Primitives > Cube (createImplicitVolume cube)."""
    _runtime("CreateVolumeCube", args, kwargs)
    _volume("cube")


def CreateVolumeCone(*args, **kwargs):
    """Create > Volume Primitives > Cone (createImplicitVolume cone)."""
    _runtime("CreateVolumeCone", args, kwargs)
    _volume("cone")


def CreateVolumeLight(*args, **kwargs):
    """Create > Lights > Volume Light (defaults): ``volumeLightN``, a Blender point light typed volumeLight,
    intensity 1."""
    from ..operators import naming
    from . import cmds_edit_ops
    _runtime("CreateVolumeLight", args, kwargs)
    ob = cmds_edit_ops.make_light("pointLight")
    ob[cmds_edit_ops.LIGHT_TYPE_PROP] = "volumeLight"
    ob.data[cmds_edit_ops.LIGHT_TYPE_PROP] = "volumeLight"
    naming.apply_maya_name(ob, "volumeLight")
    _shim._select_only([ob])
    return None


# --- Deform / Edit Mesh ----------------------------------------------------------------------------------------------

def _meshes(args):
    names = [str(n).split(".")[0] for n in _flatten(args)] or [o.name for o in _shim._selection()]
    out = []
    for n in names:
        ob = _shim._object(n)
        if ob.type == 'MESH' and ob not in out:
            out.append(ob)
    return out


def _note(ob, node_type):
    from ..operators import prim_history
    name = prim_history.next_node_name(node_type)
    prim_history.note_node(ob, name, node_type)
    return name


def AddTweak(*args, **kwargs):
    """Deform > Add Tweak (deformableShape -createTweakNode) on the selected meshes: ``tweakN`` in each shape's
    history (one per shape; Blender keeps moved points in the mesh itself)."""
    from ..operators import prim_history
    _runtime("AddTweak", args, kwargs)
    out = []
    for ob in _meshes(()):
        if any(t == "tweak" for _n, t in prim_history.chain(ob)):
            continue
        out.append(_note(ob, "tweak"))
    return out or None


def polyHole(*args, **kwargs):
    """``polyHole -assignHole 1 mesh.f[...]``: Edit Mesh > Assign Invisible Faces (0 = make them visible again).
    The faces carry the ``allset_poly_hole`` face attribute; ``polyHoleFaceN`` goes in the history. Returns
    [node]."""
    from .cmds_components import components, is_component, _Mesh
    f = _Flags("polyHole", kwargs)
    assign = bool(f.get("assignHole", "ah", True))
    f.get("constructionHistory", "ch", True)
    f.done()
    names = [str(n) for n in _flatten(args)] or [s for s in (_shim.ls(sl=True, flatten=True) or ())
                                                  if is_component(s)]
    faces = {ob: kinds.get("f") for ob, kinds in components([n for n in names if is_component(n)]).items()
             if "f" in kinds}
    if not faces:
        raise RuntimeError("polyHole: select faces to make invisible")
    out = []
    for ob, ids in faces.items():
        with _Mesh(ob) as bm:
            layer = bm.faces.layers.int.get(HOLE_ATTR) or bm.faces.layers.int.new(HOLE_ATTR)
            for i in (range(len(bm.faces)) if ids is None else ids):
                bm.faces[i][layer] = int(assign)
        out.append(_note(ob, "polyHoleFace"))
    return out


def PolyAssignSubdivHole(*args, **kwargs):
    """Edit Mesh > Assign Invisible Faces (polyHole -assignHole 1 on the selected faces)."""
    _runtime("PolyAssignSubdivHole", args, kwargs)
    return polyHole(assignHole=True)


def _new_shape_name(old):
    """Maya's bake makes a new shape: ``t1Shape`` -> ``t1Shape1``."""
    return old if old[-1:].isdigit() else old + "1"


def _bake_from_key(base, key, target):
    """``target`` becomes ``base``'s current topology with shape key ``key``'s points (base's object space, the
    target's own transform kept)."""
    old = target.data
    bm = bmesh.new()
    bm.from_mesh(base.data)
    bm.verts.ensure_lookup_table()
    for v, p in zip(bm.verts, key.data):
        v.co = p.co
    me = bpy.data.meshes.new(_new_shape_name(old.name))
    bm.to_mesh(me)
    bm.free()
    for m in old.materials:
        me.materials.append(m)
    target.data = me
    if old.users == 0:
        bpy.data.meshes.remove(old)
    me.name = _new_shape_name(old.name)


def _bake_by_replay(rec, target):
    """Maya runs the base's history before the blendShape on the target: the kit's last Smooth (its record's
    values) on the target's own points, then the target's history is baked. False when it can't."""
    if rec is None or rec.spec.node_type != "polySmoothFace" or rec.pre is None:
        return False
    rec.pre.verts.ensure_lookup_table()
    if len(rec.pre.verts) != len(target.data.vertices):
        return False
    p = rec.params
    method = int(p.get("method", 0))
    flags = {"subdivisionLevels": int(p.get("divisions", 1))} if method == 1 else \
        {"divisions": int(p.get("divisions", 1))}
    _shim.polySmooth(target.name, method=method, continuity=float(p.get("continuity", 1.0)),
                     keepHardEdge=bool(p.get("keep_hard", False)), **flags)
    _shim.delete(target.name, constructionHistory=True)
    target.data.name = _new_shape_name(target.data.name)
    return True


def BakeTopologyToTargets(*args, **kwargs):
    """Deform > Blend Shape > Bake Topology To Targets (bakePartialHistory -prePostDeformers) on the selected bases:
    every target mesh named by a base's shape key takes the base's topology now (a smoothed base: the target is
    smoothed the same way, else it takes the key's points), as a new shape; the base's history before its
    blendShape is baked into the shape."""
    from ..operators import extrude_record, prim_history
    _runtime("BakeTopologyToTargets", args, kwargs)
    _object_mode()
    sel = list(_shim._selection())
    for ob in [o for o in sel if o.type == 'MESH']:
        keys = ob.data.shape_keys
        if keys is None:
            continue
        rec = extrude_record.RECORDS.get(ob.name)
        targets = [(kb, bpy.data.objects.get(kb.name)) for kb in keys.key_blocks if kb != keys.reference_key]
        for kb, target in targets:
            if target is None or target is ob or target.type != 'MESH':
                continue
            if not _bake_by_replay(rec, target):
                _bake_from_key(ob, kb, target)
        extrude_record.park(ob.name)
        prim_history.drop(ob)
    _shim._select_only(sel)
    _shim._view_layer()
    return None


# --- Visualize > Create Animated Sweep -----------------------------------------------------------------------------

SWEEP_START, SWEEP_END, SWEEP_BY = 1, 10, 1     # Maya's option-box defaults


def AnimationSweep(*args, **kwargs):
    """Visualize > Create Animated Sweep (performAnimSweep, defaults) on the selected curve: a copy of the curve per
    frame 1 to 10 (``transformN_k`` in ``snapshotNGroup``), lofted into ``loftedSurfaceN``, which is selected. The
    current time stays."""
    from ..operators import anim_snapshot, curves_maya
    _runtime("AnimationSweep", args, kwargs)
    _object_mode()
    curves = [o for o in _shim._selection() if o.type == 'CURVE']
    if not curves:
        raise RuntimeError("AnimationSweep: select an animated curve")
    context = bpy.context
    scene = context.scene
    keep = (scene.frame_current, scene.frame_subframe)
    out = None
    for src in curves:
        n = anim_snapshot.next_number({o.name for o in bpy.data.objects})
        coll = src.users_collection[0] if src.users_collection else context.collection
        grp = bpy.data.objects.new(f"snapshot{n}Group", None)
        grp.empty_display_size = 0.0
        grp["allset_node_type"] = anim_snapshot.GROUP_TYPE   # Maya's snapshot group type (no Update Snapshot record)
        coll.objects.link(grp)
        _shim.new_rotation_mode(grp)
        copies = []
        for k, frame in enumerate(range(SWEEP_START, SWEEP_END + 1, SWEEP_BY), 1):
            scene.frame_set(frame)
            c = curves_maya.maya_curve(src, world=True)
            ob = curves_maya._new_curve_object(context, f"transform{n}_{k}", [], select=False)
            ob.data.name = f"transform{n}_Shape{k}"
            curves_maya.set_maya_curve(ob, c, world=True)
            ob.parent = grp
            copies.append(ob)
        scene.frame_set(keep[0], subframe=keep[1])
        _shim._view_layer()
        out = _shim.loft(*[o.name for o in copies], uniform=True)   # Maya: uniform parameterisation
    return out


# --- Mesh > Smooth Proxy -------------------------------------------------------------------------------------------

def _proxy(cmd, action, args, kwargs):
    from ..operators import global_keys4
    _runtime(cmd, args, kwargs)
    _object_mode()
    for ob in _shim._selection():
        if ob.type == 'MESH':
            global_keys4.proxy_action(ob, action)
    return None


def ToggleProxyDisplay(*args, **kwargs):
    """Mesh > Smooth Proxy > Toggle Proxy Display (smoothingDisplayToggle 1): the selection's cage <-> smooth side
    (the kit's proxy is its Subsurf modifier, no second mesh)."""
    return _proxy("ToggleProxyDisplay", 'TOGGLE', args, kwargs)


def BothProxySubdivDisplay(*args, **kwargs):
    """Mesh > Smooth Proxy > Both Proxy and Subdiv Display: cage wire and smooth surface on the selection."""
    return _proxy("BothProxySubdivDisplay", 'BOTH', args, kwargs)


# --- wrapped commands ----------------------------------------------------------------------------------------------

def createNode(*args, **kwargs):
    """``createNode``; also ``follicle`` (returns the follicle shape) and ``brush``."""
    types = [str(t) for t in _flatten(args)]
    if len(types) == 1 and types[0] in ("follicle", "brush"):
        f = _Flags("createNode", kwargs)
        name = f.get("name", "n")
        f.get("skipSelect", "ss", False)
        f.get("shared", "s", False)
        f.done()
        return _follicle(name) if types[0] == "follicle" else _brush(name)
    return _BASE["createNode"](*args, **kwargs)


def nodeType(*args, **kwargs):
    """``nodeType``; also the brush / container data nodes."""
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs:
        d = _node(str(names[0]).split(".")[0])
        if d is not None:
            return d.get("type")
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    """``objExists``; also the brush / container data nodes."""
    if not kwargs and _node(str(name).split(".")[0]) is not None:
        return True
    return _BASE["objExists"](name, **kwargs)


def _chain_nodes(typ):
    from ..operators import prim_history
    out = []
    for ob in bpy.context.scene.objects:
        if ob.type == 'MESH':
            out += [n for n, t in prim_history.chain(ob) if t == typ and n not in out]
    return sorted(out)


def ls(*args, **kwargs):
    """``ls``; also ``-type brush / container / plane / tweak / polyHoleFace`` (no names given)."""
    typ = kwargs.get("type", kwargs.get("typ"))
    if isinstance(typ, str) and not list(_flatten(args)) and set(kwargs) <= {"type", "typ"}:
        if typ in DATA_TYPES:
            return sorted(n for n, d in _nodes().items() if d.get("type") == typ)
        if typ in _SHAPE_BASES:
            return [_shim.shape_of(o) for o in _by_shape(*_SHAPE_BASES[typ])]
        if typ in _CHAIN_TYPES:
            out = _BASE["ls"](*args, **kwargs) or []
            return out + [n for n in _chain_nodes(typ) if n not in out]
    return _BASE["ls"](*args, **kwargs)


def delete(*args, **kwargs):
    """``delete``; also the brush / container data nodes (a container's members stay, like Maya's)."""
    names = [str(n) for n in _flatten(args)]
    mine = [n for n in names if _node(n) is not None]
    if mine and not kwargs:
        nodes = _nodes()
        for n in mine:
            del nodes[n.rsplit("|", 1)[-1]]
        rest = [n for n in names if n not in mine]
        return _BASE["delete"](rest) if rest else None
    return _BASE["delete"](*args, **kwargs)
