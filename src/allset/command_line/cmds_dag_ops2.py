# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, DAG / set / node additions on top of the earlier modules (wrappers, outermost):

- ``xform -q -os -t``: the translate in the object's own (rotated) axes (Maya's object space).
- ``parent -add`` (Edit > Parent with Add Instance in the Outliner): Maya gives one transform a second DAG path. The
  kit adds a hidden-from-Maya stand-in under the new parent (``INSTANCE_PATH``: same shape, its translate / rotate /
  scale driven by the original's), reached by the path ``g2|box``; ``listRelatives -ap`` lists both parents.
- ``parent -s`` of a mesh (or any non-curve) shape: the shape moves under the target transform, which takes its type
  (a Blender object can't change type: the transform is rebuilt with its name, place, parent and children); the old
  transform is left without a shape (a kit group).
- ``sets`` with components (``pCube1.f[0:2]``, ``-add`` / ``-remove`` of components) and ``-union`` /
  ``-intersection`` / ``-subtract`` / ``-isIntersecting``; ``partition`` (sets with exclusive membership).
- ``getAttr`` / ``listAttr -k / -cb`` on the kit's recorded history nodes polyPlanarProj, polyAutoProj and
  polyBevel(3): Maya's keyable attributes in Maya's order, the recorded values over Maya's defaults.
- ``listHistory``: a cluster's handle (transform + clusterHandle shape) and the display layer a shape is a member of
  (``cmds_layers_ops``), like Maya.
- ``setKeyframe`` on a joint's translate / rotate / scale channel (the pose bone's F-curve).
"""

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

INSTANCE_PATH = "allset_instance_path"   # a parent -add stand-in: the name of the transform it is a path of


# --- xform -q -os -t ----------------------------------------------------------------------------------------------------

def _wrap_xform(old):
    def xform(*args, **kwargs):
        q = kwargs.get("query", kwargs.get("q", False))
        os_ = kwargs.get("objectSpace", kwargs.get("os", False))
        t = kwargs.get("translation", kwargs.get("t", False))
        ws = kwargs.get("worldSpace", kwargs.get("ws", False))
        if not (q and os_ and t is True and not ws):
            return old(*args, **kwargs)
        obs = _shim._objects(args)
        if not obs or _is_joint_name(args):
            return old(*args, **kwargs)
        ob = obs[0]
        bpy.context.view_layer.update()
        rot = _shim.maya_local(ob).to_3x3().normalized()
        loc = rot.transposed() @ Vector(ob.location)
        return [_shim._from_bu(x) for x in _shim.to_maya(loc)]
    return xform


def _is_joint_name(args):
    names = [n for n in _flatten(args) if isinstance(n, str)]
    if not names:
        return False
    from .cmds_rig import _is_joint
    return _is_joint(names[0])


# --- parent -add: a second DAG path -------------------------------------------------------------------------------------

def instances_of(ob):
    """The parent -add stand-ins of ``ob``."""
    return [o for o in bpy.data.objects if o.get(INSTANCE_PATH) == ob.name]


def _drive(alias, src):
    """``alias``'s local channels follow ``src``'s (Maya: one transform node, so one set of values)."""
    alias.rotation_mode = src.rotation_mode
    for prop, n in (("location", 3), ("rotation_euler", 3), ("scale", 3), ("delta_location", 3)):
        for i in range(n):
            fc = alias.driver_add(prop, i)
            drv = fc.driver
            drv.type = 'AVERAGE'
            var = drv.variables.new()
            var.type = 'SINGLE_PROP'
            var.targets[0].id = src
            var.targets[0].data_path = f"{prop}[{i}]"


def _parent_add(names, relative):
    from ..operators.freeze import frame_inverse
    from ..operators import naming
    obs = [_resolve(n) for n in names]
    if len(obs) < 2:
        raise RuntimeError("parent: Not enough objects or values.")
    children, target = obs[:-1], obs[-1]
    out = []
    taken = {o.name for o in bpy.data.objects}
    for ob in children:
        src = bpy.data.objects.get(ob.get(INSTANCE_PATH, "")) or ob
        base = f"{src.name}Instance"
        alias = bpy.data.objects.new(f"{base}{naming.next_number(base, taken)}", src.data)
        taken.add(alias.name)
        for coll in src.users_collection:
            coll.objects.link(alias)
        alias[INSTANCE_PATH] = src.name
        alias.parent = target
        alias.matrix_parent_inverse = frame_inverse(target)
        _drive(alias, src)
        out.append(f"{target.name}|{src.name}")
    _shim._view_layer()
    _shim._select_only(children)           # Maya selects the new path: the same node
    del relative
    return out


def _resolve(name):
    """An object by Maya name or path; ``g2|box`` = the parent -add stand-in of box under g2."""
    if isinstance(name, bpy.types.Object):
        return name
    text = str(name)
    parts = [p for p in text.split("|") if p]
    if len(parts) >= 2:
        leaf, up = parts[-1], parts[-2]
        ob = bpy.data.objects.get(leaf)
        if ob is not None and (ob.parent is None or ob.parent.name != up):
            for alias in instances_of(ob):
                if alias.parent is not None and alias.parent.name == up:
                    return alias
    return _OLD["_object"](name)


_OLD = {}


def _wrap_list_relatives(old):
    def listRelatives(*args, **kwargs):
        ap = kwargs.get("allParents", kwargs.get("ap", False))
        names = [n for n in _flatten(args)]
        if not ap or len(names) != 1 or not isinstance(names[0], str) or _shim._is_shape_name(names[0]):
            return old(*args, **kwargs)
        try:
            ob = _resolve(names[0])
        except (ValueError, RuntimeError):
            return old(*args, **kwargs)
        src = bpy.data.objects.get(ob.get(INSTANCE_PATH, "")) or ob
        aliases = instances_of(src)
        if not aliases:
            return old(*args, **kwargs)
        full = kwargs.get("fullPath", kwargs.get("f", False))
        out = []
        for o in [src] + aliases:
            if o.parent is not None:
                n = _shim._long_name(o.parent) if full else o.parent.name
                if n not in out:
                    out.append(n)
        return out or None
    return listRelatives


# --- parent -shape of a mesh ----------------------------------------------------------------------------------------------

def _copy_object_state(src, dst):
    """Give ``dst`` ``src``'s place in the scene: collections, parent, local values, children, custom properties."""
    for coll in src.users_collection:
        if dst.name not in coll.objects:
            coll.objects.link(dst)
    dst.parent = src.parent
    dst.matrix_parent_inverse = src.matrix_parent_inverse.copy()
    dst.rotation_mode = src.rotation_mode
    for prop in ("location", "rotation_euler", "rotation_quaternion", "scale", "delta_location",
                 "delta_rotation_euler", "delta_scale"):
        setattr(dst, prop, getattr(src, prop))
    for k in src.keys():
        if k not in dst.keys():
            try:
                dst[k] = src[k]
            except (TypeError, ValueError):
                pass
    for c in list(src.children):
        mpi = c.matrix_parent_inverse.copy()
        c.parent = dst
        c.matrix_parent_inverse = mpi
    dst.hide_viewport, dst.hide_render = src.hide_viewport, src.hide_render


def _replace(old_ob, new_ob):
    name = old_ob.name
    _copy_object_state(old_ob, new_ob)
    bpy.data.objects.remove(old_ob)
    new_ob.name = name
    return new_ob


def _parent_shape_mesh(names, relative):
    """``parent -s [-r] meshShape transform``: the shape moves under the transform. Returns the shape names."""
    from .cmds_dag import _empty
    obs = [_shim._object(n) for n in names] if names else list(_shim._selection())
    if len(obs) < 2:
        raise RuntimeError("parent: Not enough objects or values.")
    sources, target = obs[:-1], obs[-1]
    out = []
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for src in sources:
        if src.data is None or target.data is not None:
            raise RuntimeError(f"parent: {target.name} already has a shape; the kit keeps one shape per transform")
        data = src.data
        context.view_layer.update()
        if not relative:            # the shape keeps its place in the world
            data.transform(target.matrix_world.inverted_safe() @ src.matrix_world)
        holder = bpy.data.objects.new(f"{target.name}_shape", data)
        for md in list(src.modifiers):
            nm = holder.modifiers.new(md.name, md.type)
            for p in md.bl_rna.properties:
                if not p.is_readonly and p.identifier not in ("name", "type"):
                    try:
                        setattr(nm, p.identifier, getattr(md, p.identifier))
                    except (AttributeError, TypeError):
                        pass
        holder = _replace(target, holder)
        group = _empty(context, 'EMPTY_GROUP', None)
        for c in list(group.users_collection):
            c.objects.unlink(group)
        _replace(src, group)
        target = holder
        out.append(data.name)
    _shim._view_layer()
    from . import cmds_select_ops
    _shim._select_only([target])
    cmds_select_ops._remember([target], shapes=[target])
    return out


def _wrap_parent(old):
    def parent(*args, **kwargs):
        kw = dict(kwargs)
        add = kw.pop("addObject", kw.pop("add", False))
        shape = kw.get("shape", kw.get("s", False))
        names = list(_flatten(args))
        if add:
            f = _Flags("parent", kw)
            rel = f.get("relative", "r", False)
            f.get("absolute", "a", False)
            f.get("noConnections", "nc", False)
            f.done()
            return _parent_add(names, rel)
        if shape:
            obs = [_shim._object(n) for n in names] if names else list(_shim._selection())
            if obs and any(o.type != 'CURVE' for o in obs[:-1]) and obs[-1].data is None and \
                    obs[-1].type == 'EMPTY':
                f = _Flags("parent", kw)
                rel = f.get("relative", "r", False)
                f.get("absolute", "a", False)
                f.get("shape", "s", False)
                f.done()
                return _parent_shape_mesh(names, rel)
        return old(*args, **kwargs)
    return parent


# --- sets: components, union / intersection / subtract; partition ------------------------------------------------------

_DOMAIN = {"vtx": 'POINT', "e": 'EDGE', "f": 'FACE'}


def _component_parts(names):
    """{mesh object: {domain: [ids]}} of component names."""
    from .cmds_select_ops import parse
    parts = {}
    for ob, kind, ids in parse(names):
        domain = _DOMAIN.get(kind)
        if domain is None or ob.type != 'MESH':
            raise RuntimeError(f"sets: the kit's sets hold vertices, edges and faces of meshes ({ob.name}.{kind})")
        if ids is None:
            n = {'POINT': len(ob.data.vertices), 'EDGE': len(ob.data.edges), 'FACE': len(ob.data.polygons)}[domain]
            ids = range(n)
        parts.setdefault(ob, {}).setdefault(domain, [])
        parts[ob][domain] += [i for i in ids if i not in parts[ob][domain]]
    return parts


def _members(old, name):
    return list(old(name, q=True) or [])


def _wrap_sets(old):
    def sets(*args, **kwargs):
        from .cmds_select_ops import is_component
        from ..operators import sets as kit_sets
        kw = dict(kwargs)
        names = [n for n in _flatten(args)]
        for flag, short in (("union", "un"), ("intersection", "int"), ("subtract", "sub"),
                            ("isIntersecting", "ii")):
            other = kw.pop(flag, kw.pop(short, None))
            if other is None:
                continue
            if kw or len(names) != 1:
                raise TypeError(f"sets: Invalid flag '{next(iter(kw))}'" if kw else f"sets -{flag} needs one set")
            a = _members(old, names[0])
            b = _members(old, other)
            if flag == "union":
                return a + [m for m in b if m not in a]
            if flag == "intersection":
                return [m for m in a if m in b] or None
            if flag == "subtract":          # Maya: the flag's set minus the command's set
                return [m for m in b if m not in a] or None
            return any(m in b for m in a)
        comps = [n for n in names if is_component(str(n))]
        shading = any(k in kw for k in ("forceElement", "fe", "renderable", "r", "noSurfaceShader", "nss"))
        if not comps or shading or kw.get("query") or kw.get("q"):
            return old(*args, **kwargs)
        f = _Flags("sets", kw)
        f.get("edit", "e", False)
        add = f.get("addElement", "add") or f.get("include", "in")
        remove = f.get("remove", "rm")
        name = f.get("name", "n")
        text = f.get("text", "t")
        f.done()
        if bpy.context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        parts = _component_parts(comps)
        whole = [_shim._object(n) for n in names if n not in comps]
        target = add if add is not None else remove
        if target is not None:
            coll = kit_sets.get(str(target))
            if coll is None:
                raise RuntimeError(f"sets: No object set matches name: {target}")
            (kit_sets.add if add is not None else kit_sets.remove)(coll, whole, parts)
            return coll.name
        from .cmds_nodes import unique_node_name
        new_name = unique_node_name(str(name)) if name else kit_sets.next_name()
        coll = kit_sets.create(new_name, list(reversed(whole)), text=str(text or ""), parts=parts)
        return coll.name
    return sets


PARTITIONS = "allset_partitions"     # scene: {partition name: [set names]}


def _partitions():
    scene = bpy.context.scene
    data = scene.get(PARTITIONS)
    return {k: list(v) for k, v in data.items()} if data else {}


def _store_partitions(data):
    bpy.context.scene[PARTITIONS] = data


def partition(*args, **kwargs):
    """Maya ``partition set... -n name``: a partition of sets whose members may not overlap; ``-q`` lists its sets,
    ``-add`` / ``-rm`` a set. Returns the partition's name."""
    from .cmds_nodes import unique_node_name, _all_names
    f = _Flags("partition", kwargs)
    query = f.get("query", "q", False)
    name = f.get("name", "n")
    add = f.get("addSet", "add")
    remove = f.get("removeSet", "rm")
    f.get("render", "re", False)
    f.done()
    names = [str(n) for n in _flatten(args)]
    data = _partitions()
    if query:
        if len(names) != 1 or names[0] not in data:
            raise RuntimeError(f"partition: No partition matches name: {names[0] if names else ''}")
        return list(data[names[0]]) or None
    for target in (add, remove):
        if target is not None and str(target) not in data:
            raise RuntimeError(f"partition: No partition matches name: {target}")
    if add is not None:
        _check_exclusive(data[str(add)] + names)
        data[str(add)] += [n for n in names if n not in data[str(add)]]
        _store_partitions(data)
        return str(add)
    if remove is not None:
        data[str(remove)] = [n for n in data[str(remove)] if n not in names]
        _store_partitions(data)
        return str(remove)
    _check_exclusive(names)
    new = unique_node_name(str(name), _all_names() | set(data)) if name else \
        unique_node_name("partition1", _all_names() | set(data))
    data[new] = names
    _store_partitions(data)
    return new


def _check_exclusive(set_names):
    from .cmds_sets_shading import _set_members, _set_node
    seen = {}
    for s in set_names:
        for m in _set_members(_set_node(s)):
            if m in seen and seen[m] != s:
                raise RuntimeError(f"partition: {m} is in both {seen[m]} and {s}; a partition's sets can't share "
                                   f"members")
            seen[m] = s


def _wrap_type_partition(old):
    def fn(*args, **kwargs):
        names = list(_flatten(args))
        if len(names) == 1 and str(names[0]) in _partitions() and bpy.data.objects.get(str(names[0])) is None:
            isa = kwargs.get("isAType", kwargs.get("isa"))
            if isa is not None:
                return isa in ("partition", "entity")
            return "partition"
        return old(*args, **kwargs)
    return fn


def _wrap_exists_partition(old):
    def objExists(name, **kwargs):
        return str(name) in _partitions() or old(name, **kwargs)
    return objExists


# --- history node attributes (polyPlanarProj / polyAutoProj / polyBevel) ---------------------------------------------

# Maya's keyable attributes in order: (name, children) - a compound lists its children right after it
_KEYABLE = {
    "polyPlanarProj": (("projectionCenter", ("projectionCenterX", "projectionCenterY", "projectionCenterZ")),
                       ("imageCenter", ("imageCenterX", "imageCenterY")),
                       ("rotate", ("rotateX", "rotateY", "rotateZ")),
                       ("projectionScale", ("projectionWidth", "projectionHeight")),
                       ("imageScale", ("imageScaleU", "imageScaleV")),
                       ("rotationAngle", ()), ("radius", ())),
    "polyAutoProj": (("translate", ("translateX", "translateY", "translateZ")),
                     ("rotate", ("rotateX", "rotateY", "rotateZ")),
                     ("scale", ("scaleX", "scaleY", "scaleZ")),
                     ("pivot", ("pivotX", "pivotY", "pivotZ")),
                     ("planes", ()), ("optimize", ()), ("layout", ()), ("percentageSpace", ()), ("scaleMode", ())),
    "polyBevel3": tuple((n, ()) for n in (
        "offsetAsFraction", "forceParallel", "offset", "fraction", "roundness", "segments", "depth", "mitering",
        "miterAlong", "chamfer", "autoFit", "angleTolerance", "subdivideNgons", "mergeVertices",
        "mergeVertexTolerance", "smoothingAngle", "miteringAngle", "filterAngle")),
}
_KEYABLE["polyBevel"] = _KEYABLE["polyBevel3"]
_CHANNEL_BOX = {"polyAutoProj": ("layoutMethod",)}
# Maya: polyPlanarProjection -md x / y / z turns the projection plane (rotate), the kit's axis code (PLANAR_AXES)
_PLANAR_ROTATE = {1: (0.0, 90.0, 0.0), 2: (-90.0, 0.0, 0.0), 3: (0.0, 0.0, 0.0)}


def _bbox(ob):
    """(centre, size) of ``ob``'s world bounding box in Maya axes and units."""
    if ob is None:
        return (0.0, 0.0, 0.0), (1.0, 1.0, 1.0)
    bpy.context.view_layer.update()
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]
    centre = _shim.to_maya([(a + b) / 2 for a, b in zip(lo, hi)])
    size = [abs(x) for x in _shim.to_maya([b - a for a, b in zip(lo, hi)])]
    return tuple(_shim._from_bu(x) for x in centre), tuple(_shim._from_bu(x) for x in size)


def _node_values(node):
    """{attr: value} of a recorded history node (Node of cmds_nodes._node)."""
    params = node.data if isinstance(node.data, dict) else {}
    owner = node.owner if isinstance(node.owner, bpy.types.Object) else None
    t = node.type
    if t == "polyPlanarProj":
        centre, _size = _bbox(owner)
        rot = _PLANAR_ROTATE.get(int(round(params.get("axis", 0))), (0.0, 0.0, 0.0))
        v = {"projectionCenter": centre, "imageCenter": (float(params.get("image_center_x", 0.5)),
                                                         float(params.get("image_center_y", 0.5))),
             "rotate": rot, "projectionScale": (float(params.get("projection_width", 1.0)),
                                                float(params.get("projection_height", 1.0))),
             "imageScale": (float(params.get("image_scale_u", 1.0)), float(params.get("image_scale_v", 1.0))),
             "rotationAngle": float(params.get("rotation_angle", 0.0)), "radius": 10.0}
    elif t == "polyAutoProj":
        centre, size = _bbox(owner)
        s = max(size) if max(size) > 0 else 1.0
        v = {"translate": centre, "rotate": (0.0, 0.0, 0.0), "scale": (s, s, s), "pivot": (0.0, 0.0, 0.0),
             "planes": int(round(params.get("planes", 6))), "optimize": int(round(params.get("optimize", 1))),
             "layout": 2, "percentageSpace": float(params.get("percentage_space", 0.0)), "scaleMode": 1,
             "layoutMethod": 0}
    elif t in ("polyBevel3", "polyBevel"):
        v = {"offsetAsFraction": bool(params.get("offset_as_fraction", True)), "forceParallel": False,
             "offset": float(params.get("offset", 0.2)), "fraction": float(params.get("fraction", 0.5)),
             "roundness": 0.5, "segments": int(params.get("segments", 1)), "depth": float(params.get("depth", 1.0)),
             "mitering": 0, "miterAlong": 0, "chamfer": bool(params.get("chamfer", True)), "autoFit": True,
             "angleTolerance": 180.0, "subdivideNgons": True, "mergeVertices": True, "mergeVertexTolerance": 1e-4,
             "smoothingAngle": float(params.get("smoothing_angle", 30.0)), "miteringAngle": 0.0,
             "filterAngle": 30.0}
    else:
        return None
    out = {}
    for parent, children in _KEYABLE[t]:
        val = v[parent]
        if children:
            out[parent] = [tuple(float(x) for x in val)]
            out.update({c: float(x) for c, x in zip(children, val)})
        else:
            out[parent] = val
    for n in _CHANNEL_BOX.get(t, ()):
        out[n] = v[n]
    return out


def _history_node(name):
    if not isinstance(name, str) or bpy.data.objects.get(name) is not None:
        return None
    from .cmds_nodes import _node
    try:
        node = _node(name)
    except Exception:
        return None
    return node if node is not None and node.type in _KEYABLE else None


def _wrap_get_attr(old):
    def getAttr(attr, *args, **kwargs):
        if isinstance(attr, str) and "." in attr and not args and not kwargs:
            node, name = attr.split(".", 1)
            found = _history_node(node)
            if found is not None:
                values = _node_values(found)
                if values is not None and name in values:
                    return values[name]
        return old(attr, *args, **kwargs)
    return getAttr


def _wrap_list_attr(old):
    def listAttr(*args, **kwargs):
        names = list(_flatten(args))
        found = _history_node(names[0]) if len(names) == 1 else None
        if found is None:
            return old(*args, **kwargs)
        f = _Flags("listAttr", kwargs)
        keyable = f.get("keyable", "k", False)
        cb = f.get("channelBox", "cb", False)
        user = f.get("userDefined", "ud", False)
        for flag in (("visible", "v"), ("scalar", "s"), ("read", "r"), ("write", "w"), ("settable", "se"),
                     ("connectable", "c"), ("shortNames", "sn"), ("multi", "m"), ("hasData", "hd")):
            f.get(*flag)
        locked = f.get("locked", "l", False)
        f.get("unlocked", "u", False)
        pattern = f.get("string", "st")
        f.done()
        if user or locked:
            return None
        keys = [n for p, children in _KEYABLE[found.type] for n in (p, *children)]
        chans = list(_CHANNEL_BOX.get(found.type, ()))
        out = keys if keyable and not cb else chans if cb and not keyable else keys + chans
        if pattern is not None:
            import fnmatch
            pats = pattern if isinstance(pattern, (list, tuple)) else [pattern]
            out = [n for n in out if any(fnmatch.fnmatchcase(n, p) for p in pats)]
        return list(out) or None
    return listAttr


# --- listHistory: cluster handles, display layers -------------------------------------------------------------------

def _wrap_list_history(old):
    def listHistory(*args, **kwargs):
        out = old(*args, **kwargs)
        pdo = kwargs.get("pruneDagObjects", kwargs.get("pdo", False))
        if kwargs.get("future", kwargs.get("f", False)):
            return out
        try:
            obs = _shim._objects(args)
        except (ValueError, RuntimeError):
            return out
        out = list(out or [])
        from ..marking import rmb_nodes
        from . import cmds_layers_ops
        for ob in obs:
            if not pdo:
                for name, ntype, _owner, _key, _cb, struct in rmb_nodes.input_nodes(ob):
                    handle = getattr(struct, "object", None) if ntype == "cluster" else None
                    if handle is None or name not in out:
                        continue
                    at = out.index(name) + 1
                    extra = [n for n in (handle.name, _shim.shape_of(handle)) if n and n not in out]
                    out[at:at] = extra
            # Maya walks a shape's geometry history; a shape without any lists its other inputs: the layer
            lay = cmds_layers_ops.shape_layer(ob)
            shape = _shim.shape_of(ob)
            if lay is not None and lay.name not in out and not [n for n in out if n != shape]:
                out.append(lay.name)
        return out or None
    return listHistory


# --- setKeyframe on joints ------------------------------------------------------------------------------------------

_JOINT_CHANNELS = {"translate": ("location", "move"), "rotate": ("rotation_euler", "rotate"),
                   "scale": ("scale", "scale")}
_SHORT_CHANNEL = {"tx": "translateX", "ty": "translateY", "tz": "translateZ", "rx": "rotateX", "ry": "rotateY",
                  "rz": "rotateZ", "sx": "scaleX", "sy": "scaleY", "sz": "scaleZ"}


def _joint_key(joint, attrs, times, value):
    """Key ``attrs`` (Maya channel names) of ``joint`` at ``times`` (None: now), to ``value`` when given. Returns the
    number of keys set."""
    from .cmds_rig_common import find_joint
    arm, bone = find_joint(joint)
    pb = arm.pose.bones[bone.name]
    scene = bpy.context.scene
    now = scene.frame_current
    count = 0
    chans = []
    for a in attrs:
        a = _SHORT_CHANNEL.get(a, a)
        base, axis = (a[:-1], a[-1]) if a[-1] in "XYZ" else (a, None)
        if base not in _JOINT_CHANNELS:
            raise RuntimeError(f"setKeyframe: the kit keys a joint's translate, rotate and scale ('{a}')")
        chans.append((base, axis))
    try:
        for t in times or [None]:
            if t is not None:
                scene.frame_set(int(t), subframe=float(t) - int(t))
            frame = scene.frame_current + scene.frame_subframe
            for base, axis in chans:
                prop, cmd = _JOINT_CHANNELS[base]
                if prop == "rotation_euler" and pb.rotation_mode in ('QUATERNION', 'AXIS_ANGLE'):
                    prop = "rotation_quaternion" if pb.rotation_mode == 'QUATERNION' else "rotation_axis_angle"
                indices = None
                if value is not None:
                    cur = list(_shim.getAttr(f"{joint}.{base}")[0])
                    before = list(getattr(pb, prop))
                    if axis is not None:
                        cur["XYZ".index(axis)] = float(value)
                    else:
                        cur = [float(value)] * 3
                    getattr(_shim, cmd)(*cur, joint, absolute=True)
                    after = list(getattr(pb, prop))
                    changed = [i for i, (x, y) in enumerate(zip(before, after)) if abs(x - y) > 1e-4]
                    if changed and axis is not None:
                        indices = changed
                if indices is None and axis is not None:
                    indices = _axis_indices(joint, pb, base, axis, prop, cmd)
                for i in indices if indices is not None else range(len(getattr(pb, prop))):
                    pb.keyframe_insert(prop, index=i, frame=frame)
                    count += 1
    finally:
        if times:
            scene.frame_set(now)
    return count


def _axis_indices(joint, pb, base, axis, prop, cmd):
    """The pose bone components a Maya channel moves: nudge it and see (Maya rotateZ = one bone euler component when
    the frames line up), else every component."""
    cur = list(_shim.getAttr(f"{joint}.{base}")[0])
    before = list(getattr(pb, prop))
    test = list(cur)
    test["XYZ".index(axis)] += 1.0
    getattr(_shim, cmd)(*test, joint, absolute=True)
    after = list(getattr(pb, prop))
    getattr(_shim, cmd)(*cur, joint, absolute=True)
    for i, x in enumerate(before):
        getattr(pb, prop)[i] = x
    changed = [i for i, (x, y) in enumerate(zip(before, after)) if abs(x - y) > 1e-4]
    return changed or None


def _wrap_set_keyframe(old):
    def setKeyframe(*args, **kwargs):
        names = [n for n in _flatten(args)]
        if len(names) != 1 or not isinstance(names[0], str):
            return old(*args, **kwargs)
        node, _dot, plug_attr = names[0].partition(".")
        from .cmds_rig import _is_joint
        if not _is_joint(node):
            return old(*args, **kwargs)
        kw = dict(kwargs)
        f = _Flags("setKeyframe", kw)
        at = f.get("attribute", "at")
        t = f.get("time", "t")
        v = f.get("value", "v")
        for flag in (("inTangentType", "itt"), ("outTangentType", "ott"), ("breakdown", "bd"),
                     ("hierarchy", "hi"), ("shape", "s"), ("controlPoints", "cp")):
            f.get(*flag)
        f.done()
        attrs = [plug_attr] if plug_attr else list(_flatten([at])) if at is not None else \
            ["translateX", "translateY", "translateZ", "rotateX", "rotateY", "rotateZ", "scaleX", "scaleY",
             "scaleZ"]
        times = None if t is None else [x for x in _flatten([t])]
        return _joint_key(node, attrs, times, v)
    return setKeyframe


# --- registration ---------------------------------------------------------------------------------------------------

def _extend_shim():
    _shim.INTERNAL_KEYS = tuple(_shim.INTERNAL_KEYS) + (INSTANCE_PATH,)     # one Maya node: ls lists it once
    _OLD["_object"] = _shim._object
    _shim._object = _resolve
    for name, wrap in (("xform", _wrap_xform), ("listRelatives", _wrap_list_relatives), ("parent", _wrap_parent),
                       ("sets", _wrap_sets), ("nodeType", _wrap_type_partition),
                       ("objectType", _wrap_type_partition), ("objExists", _wrap_exists_partition),
                       ("getAttr", _wrap_get_attr), ("listAttr", _wrap_list_attr),
                       ("listHistory", _wrap_list_history), ("setKeyframe", _wrap_set_keyframe)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = ["partition"]
