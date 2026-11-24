# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: ``namespace`` / ``namespaceInfo``, ``align`` (Modify > Snap Align Objects > Align Objects)
and ``curve`` (Create > Curve Tools > CV / EP Curve).

- Namespaces are name prefixes (``chr:body``), as Maya shows them. ``namespace -add`` / ``-set`` / ``-rm``
  (``-mnr`` merge with the root, ``-dnc`` delete the contents) / ``-ex`` / ``-ren`` / ``-q -cur``; while a namespace
  is current, every node a command makes is put in it (``chr:pCube1``, ``chr:pCubeShape1``, ``chr:polyCube1``),
  numbered within it like Maya. The list and the current namespace are scene properties.
- ``align -x/-y/-z min|mid|max|dist|stack [-atl]``: the objects' world bounding boxes (Maya axes) lined up at their
  average (``snap_align.align_objects``) or at the last object's (``-atl``); ``dist`` spaces the middles evenly
  between the outer two, ``stack`` puts them side by side in order.
- ``curve -d -p`` (the points are the CVs, clamped uniform knots) / ``-ep`` (the curve through the points, Maya's
  uniform EP solve ``curves_math.ep_curve``) / ``-k`` / ``-n``: a NURBS spline with Maya's CVs (``curveN`` /
  ``curveShapeN``)."""

import bpy
from mathutils import Matrix, Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

NS_LIST = "allset_namespaces"
NS_CURRENT = "allset_namespace"


# --- namespaces -----------------------------------------------------------------------------------------------------

def _scene():
    return bpy.context.scene


def namespaces():
    return list(_scene().get(NS_LIST, []))


def current():
    """The current namespace ('' = the root)."""
    return str(_scene().get(NS_CURRENT, ""))


def _abs(name):
    """An absolute namespace name without the leading colon ('' = the root); relative names are under the
    current one."""
    name = str(name)
    if name in (":", ""):
        return ""
    if name.startswith(":"):
        return name.strip(":")
    cur = current()
    return f"{cur}:{name}" if cur else name


def _members(ns):
    """Node names directly in namespace ``ns``: transforms, shapes and creation nodes."""
    from ..operators import prim_history
    out = []
    prefix = ns + ":"
    for o in bpy.data.objects:
        if not o.users:
            continue
        for n in (o.name, _shim.shape_of(o)):
            if n and n.startswith(prefix) and ":" not in n[len(prefix):] and n not in out:
                out.append(n)
        node = prim_history.node_dict(prim_history.owner_of(o))
        n = node.get("name") if node else None
        if n and n.startswith(prefix) and ":" not in n[len(prefix):] and n not in out:
            out.append(n)
    return sorted(out)


def namespace(*args, **kwargs):
    """Maya ``namespace``: -add (-p parent), -set, -rm (-mnr / -mnp / -dnc / -f), -ex, -ren, -q -cur / -an."""
    f = _Flags("namespace", kwargs)
    add = f.get("addNamespace", "add")
    set_ = f.get("setNamespace", "set")
    rm = f.get("removeNamespace", "rm")
    exists = f.get("exists", "ex")
    ren = f.get("rename", "ren")
    parent = f.get("parent", "p")
    query = f.get("query", "q", False)
    cur = f.get("currentNamespace", "cur", False)
    an = f.get("absoluteName", "an", False)
    mnr = f.get("mergeNamespaceWithRoot", "mnr", False)
    mnp = f.get("mergeNamespaceWithParent", "mnp", False)
    dnc = f.get("deleteNamespaceContent", "dnc", False)
    f.get("force", "f", False)
    f.get("relativeNames", "rel", None)
    f.get("recurse", "r", False)
    f.done()
    scene = _scene()
    if query:
        if cur or an or not (exists or add or set_ or rm):
            c = current()
            return (":" + c if c else ":") if an or not c else c
    if exists is not None:
        return _abs(exists) in namespaces() or _abs(exists) == ""
    if add is not None:
        base = _abs(parent) if parent is not None else current()
        name = f"{base}:{str(add).strip(':')}" if base and not str(add).startswith(":") else str(add).strip(":")
        if name in namespaces():
            raise RuntimeError(f"namespace: A namespace called '{name}' already exists")
        parts = name.split(":")
        lst = namespaces()
        for i in range(1, len(parts) + 1):
            n = ":".join(parts[:i])
            if n not in lst:
                lst.append(n)
        scene[NS_LIST] = lst
        return name
    if set_ is not None:
        name = _abs(set_)
        if name and name not in namespaces():
            raise RuntimeError(f"namespace: Namespace '{set_}' does not exist")
        scene[NS_CURRENT] = name
        return None
    if rm is not None:
        name = _abs(rm)
        if name not in namespaces():
            raise RuntimeError(f"namespace: Namespace '{rm}' does not exist")
        members = _members(name)
        objs = [o for o in bpy.data.objects if o.name.startswith(name + ":")]
        if objs and not (mnr or mnp or dnc):
            raise RuntimeError(f"namespace: Cannot remove namespace '{name}': it is not empty")
        if dnc:
            from ..operators import dag
            dag.delete_hierarchy(bpy.context, objs)
        elif mnr or mnp:
            target = name.rpartition(":")[0] if mnp else ""
            _move(objs, name, target)
        scene[NS_LIST] = [n for n in namespaces() if n != name and not n.startswith(name + ":")]
        if current() == name or current().startswith(name + ":"):
            scene[NS_CURRENT] = ""
        del members
        return None
    if ren is not None:
        old, new = (list(_flatten([ren])) + [None, None])[:2]
        old, new = _abs(old), str(new).strip(":")
        if old not in namespaces():
            raise RuntimeError(f"namespace: Namespace '{old}' does not exist")
        newabs = (old.rpartition(":")[0] + ":" + new).strip(":") if ":" not in new else new
        objs = [o for o in bpy.data.objects if o.name.startswith(old + ":")]
        _move(objs, old, newabs)
        scene[NS_LIST] = [newabs + n[len(old):] if n == old or n.startswith(old + ":") else n for n in namespaces()]
        if current() == old:
            scene[NS_CURRENT] = newabs
        return newabs
    raise TypeError("namespace: give -add, -set, -rm, -ex, -ren or -q")


def _move(objs, old, new):
    """Rename ``objs`` from namespace ``old`` into ``new`` ('' = the root), Maya numbering on a clash."""
    for o in objs:
        short = o.name[len(old) + 1:]
        target = f"{new}:{short}" if new else short
        _shim.set_name(o, target)
        _rename_node(o, old, new)


def _rename_node(ob, old, new):
    from ..operators import prim_history
    owner = prim_history.owner_of(ob)
    node = prim_history.node_dict(owner)
    if node and str(node.get("name", "")).startswith(old + ":"):
        short = node["name"][len(old) + 1:]
        owner[prim_history.KEY]["name"] = f"{new}:{short}" if new else short


def namespaceInfo(*args, **kwargs):
    """Maya ``namespaceInfo``: -lon (child namespaces; the root also has UI and shared), -ls (the nodes in it),
    -cur, -ir, -p, -fn."""
    f = _Flags("namespaceInfo", kwargs)
    lon = f.get("listOnlyNamespaces", "lon", False)
    ls_ = f.get("listNamespace", "ls", False)
    lod = f.get("listOnlyDependencyNodes", "lod", False)
    cur = f.get("currentNamespace", "cur", False)
    ir = f.get("isRootNamespace", "ir", False)
    par = f.get("parent", "p", False)
    fn = f.get("fullName", "fn", False)
    recurse = f.get("recurse", "r", False)
    f.get("absoluteName", "an", False)
    f.get("dagPath", "dp", False)
    f.get("shortName", "sn", False)
    f.done()
    names = list(_flatten(args))
    ns = _abs(names[0]) if names else current()
    if cur:
        return (":" + current()) if fn and current() else (current() or ":")
    if ir:
        return ns == ""
    if par:
        return ns.rpartition(":")[0] or ":"
    if fn:
        return ":" + ns if ns else ":"
    if ns:
        children = [n for n in namespaces() if n.rpartition(":")[0] == ns or (recurse and n.startswith(ns + ":"))]
    else:
        children = [n for n in namespaces() if ":" not in n or recurse]
    if lon:
        return (["UI", "shared"] if not ns else []) + sorted(children)
    if ls_ or lod:
        out = []
        for n in ([ns] + (children if recurse else [])):
            out += _members(n) if n else []
        return sorted(set(out)) + ([] if lod else sorted(children))
    raise TypeError("namespaceInfo: give -lon, -ls, -cur, -ir, -p or -fn")


def _in_namespace(fn):
    """Run creation command ``fn``; with a current namespace the nodes it made go into it (Maya: chr:pCube1)."""
    def command(*args, **kwargs):
        ns = current()
        if not ns:
            return fn(*args, **kwargs)
        before = {o.session_uid for o in bpy.data.objects}
        result = fn(*args, **kwargs)
        made = [o for o in bpy.data.objects if o.session_uid not in before]
        renames = {}
        for o in made:
            old_name, old_shape = o.name, _shim.shape_of(o)
            if ":" not in old_name:
                _into(o, ns)
                renames[old_name] = o.name
                if old_shape:
                    renames[old_shape] = _shim.shape_of(o)
            node = _node_rename(o, ns)
            if node:
                renames[node[0]] = node[1]
        return _map(result, renames) if renames else result
    command.__name__, command.__doc__, command.__wrapped__ = fn.__name__, fn.__doc__, fn
    return command


def _into(ob, ns):
    from ..operators import naming
    taken = {o.name for o in bpy.data.objects if o is not ob}
    base = f"{ns}:{naming.base_name(ob.name)}"
    has_number = naming.base_name(ob.name) != ob.name
    name = f"{base}{naming.next_number(base, taken)}" if has_number else \
        (base if base not in taken else f"{base}{naming.next_number(base, taken)}")
    _shim.set_name(ob, name)


def _node_rename(ob, ns):
    from ..operators import naming, prim_history
    owner = prim_history.owner_of(ob)
    node = prim_history.node_dict(owner)
    if not node or ":" in str(node.get("name", "")):
        return None
    old = str(node.get("name"))
    taken = set()
    for coll in (bpy.data.meshes, bpy.data.curves, bpy.data.objects):
        for idb in coll:
            if idb.users and prim_history.KEY in idb and idb is not owner:
                taken.add(str(idb[prim_history.KEY].get("name", "")))
    base = f"{ns}:{naming.base_name(old)}"
    new = f"{base}{naming.next_number(base, taken)}"
    owner[prim_history.KEY]["name"] = new
    return old, new


def _map(value, renames):
    if isinstance(value, str):
        return renames.get(value, value)
    if isinstance(value, list):
        return [_map(v, renames) for v in value]
    if isinstance(value, tuple):
        return tuple(_map(v, renames) for v in value)
    return value


# --- align ------------------------------------------------------------------------------------------------------------

def align(*args, **kwargs):
    """Maya ``align -x/-y/-z min|mid|max|dist|stack [-atl]`` on the named (else selected) objects, world bounding
    boxes in Maya's axes."""
    from .. import axis_display
    from ..operators import snap_align
    f = _Flags("align", kwargs)
    modes = {i: f.get(ax, None) for i, ax in enumerate("xyz")}
    to_lead = f.get("alignToLead", "atl", False)
    f.get("coordinateSystem", "cs")
    f.done()
    obs = _shim._objects(args)
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for shown, mode in modes.items():
        if mode is None:
            continue
        mode = str(mode).lower()
        if mode not in ("min", "mid", "max", "dist", "stack"):
            raise RuntimeError(f"align: '{mode}' is not min, mid, max, dist or stack")
        context.view_layer.update()
        i, sign = axis_display.channel_map("LOC", shown)
        flip = sign < 0
        if mode in ("min", "mid", "max") and not to_lead:
            with context.temp_override(selected_objects=obs):
                snap_align.align_objects(context, tuple(k == shown for k in range(3)), mode.upper())
            continue
        boxes = {ob: snap_align.bbox_world(ob) for ob in obs}

        def lo(ob):        # Maya-axis min / max of an object's box along the shown axis
            bb = boxes[ob]
            return -bb[1][i] if flip else bb[0][i]

        def hi(ob):
            bb = boxes[ob]
            return -bb[0][i] if flip else bb[1][i]

        def key(ob, m):
            return lo(ob) if m == "min" else hi(ob) if m == "max" else (lo(ob) + hi(ob)) / 2
        targets = {}
        if mode in ("min", "mid", "max"):
            t = key(obs[-1], mode)
            targets = {ob: t - key(ob, mode) for ob in obs[:-1]}
        elif mode == "dist" and len(obs) > 2:
            order = sorted(obs, key=lambda o: key(o, "mid"))
            a, b = key(order[0], "mid"), key(order[-1], "mid")
            step = (b - a) / (len(order) - 1)
            targets = {ob: a + k * step - key(ob, "mid") for k, ob in enumerate(order)}
        elif mode == "stack":
            order = sorted(obs, key=lambda o: key(o, "min"))
            edge = hi(order[0])
            for ob in order[1:]:
                targets[ob] = edge - lo(ob)
                edge += hi(ob) - lo(ob)
        for ob, d in targets.items():
            v = Vector((0.0, 0.0, 0.0))
            v[i] = -d if flip else d
            ob.matrix_world = Matrix.Translation(v) @ ob.matrix_world
    context.view_layer.update()
    return None


# --- curve ------------------------------------------------------------------------------------------------------------

def curve(*args, **kwargs):
    """Maya ``curve -d <degree> -p <points> [-k <knots>] [-n name]`` or ``-ep <points>``: a NURBS curve with Maya's
    CVs; returns its transform name (selected)."""
    from ..operators import curves_math as cm, naming
    f = _Flags("curve", kwargs)
    degree = int(f.get("degree", "d", 3))
    points = f.get("point", "p")
    ep = f.get("editPoint", "ep")
    knots = f.get("knot", "k")
    name = f.get("name", "n")
    periodic = f.get("periodic", "per", False)
    f.get("worldSpace", "ws", False)
    f.get("objectSpace", "os", False)
    f.get("bezier", "bez", False)
    f.done()
    if args:
        raise RuntimeError("curve: editing an existing curve (-a / -r) is not supported")
    pts = [_shim.from_maya([_shim._to_bu(float(c)) for c in p]) for p in (ep if ep is not None else points or [])]
    if len(pts) < 2:
        raise RuntimeError("curve: give at least two points (-p or -ep)")
    if ep is not None:
        cvs, kn, deg = cm.ep_curve([tuple(p) for p in pts], degree)
    else:
        cvs, kn, deg = cm.cv_curve([tuple(p) for p in pts], degree)
        if knots is not None and len(list(knots)) != len(cvs) + deg - 1:
            raise RuntimeError(f"curve: {len(cvs)} CVs of degree {deg} need {len(cvs) + deg - 1} knots")
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    data = bpy.data.curves.new("curveShape", 'CURVE')
    data.dimensions = '3D'
    sp = data.splines.new('POLY' if deg == 1 else 'NURBS')
    sp.points.add(len(cvs) - 1)
    for p, c in zip(sp.points, cvs):
        p.co = (c[0], c[1], c[2], 1.0)
    if deg > 1:
        sp.order_u = deg + 1
        sp.use_endpoint_u = not periodic
    sp.use_cyclic_u = bool(periodic)
    sp.resolution_u = 12
    ob = bpy.data.objects.new("curve", data)
    (context.collection or context.scene.collection).objects.link(ob)
    naming.apply_maya_name(ob, "curve")
    _shim.new_rotation_mode(ob)
    if name:
        _shim.set_name(ob, name, shape=False)      # Maya: curve -n path keeps curveShape1
    _shim._select_only([ob])
    return ob.name


# --- lights -----------------------------------------------------------------------------------------------------------

LIGHT_TYPE_PROP = "allset_maya_light"     # a Maya light type Blender has no light for (ambientLight: a point light)
_LIGHT_KINDS = {"pointLight": 'POINT_LIGHT', "spotLight": 'SPOT_LIGHT', "directionalLight": 'DIRECTIONAL_LIGHT',
                "areaLight": 'AREA_LIGHT', "ambientLight": 'POINT_LIGHT'}


def make_light(maya_type, name=None, intensity=None, rgb=None, attrs=None):
    """Create > Lights (``allset.create``: Maya's name, level like Maya's), Maya's intensity 1 unless given; returns
    the object."""
    from ..operators import naming
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    before = {o.session_uid for o in bpy.data.objects}
    r = bpy.ops.allset.create(kind=_LIGHT_KINDS[maya_type])
    if r != {'FINISHED'}:
        raise RuntimeError(f"{maya_type}: the kit's Create > Lights did not run ({r})")
    ob = next(o for o in bpy.data.objects if o.session_uid not in before)
    if maya_type == "ambientLight":
        ob[LIGHT_TYPE_PROP] = maya_type
        ob.data[LIGHT_TYPE_PROP] = maya_type
        naming.apply_maya_name(ob, maya_type)
        ob.data.shadow_soft_size = 0.0
    if name:
        _shim.set_name(ob, name)
    shape = _shim.shape_of(ob) or ob.name
    _shim.setAttr(shape + ".intensity", float(1.0 if intensity is None else intensity))
    if rgb is not None:
        ob.data.color = tuple(float(c) for c in rgb)
    for k, v in (attrs or {}).items():
        if v is not None:
            _shim.setAttr(f"{shape}.{k}", v)
    _shim._view_layer()
    _shim._select_only([ob])
    return ob


def _light_command(maya_type, extra=()):
    def command(*args, **kwargs):
        f = _Flags(maya_type, kwargs)
        name = f.get("name", "n")
        intensity = f.get("intensity", "i")
        rgb = f.get("rgb", None)
        f.get("discRadius", "drs")
        f.get("exclusive", "exc")
        f.get("position", "pos")
        f.get("rotation", "rot")
        f.get("shadowColor", "sc")
        f.get("useRayTraceShadows", "rs")
        f.get("ambientShade", "ss") if maya_type == "ambientLight" else None
        f.get("decayRate", "d")
        attrs = {attr: f.get(long, short) for long, short, attr in extra}
        f.done()
        if args:
            raise RuntimeError(f"{maya_type}: editing an existing light is not supported")
        ob = make_light(maya_type, name, intensity, rgb, attrs)
        return _shim.shape_of(ob) or ob.name
    command.__name__ = maya_type
    command.__doc__ = f"Maya ``{maya_type}``: Create > Lights; returns the light shape's name."
    return command


pointLight = _light_command("pointLight")
spotLight = _light_command("spotLight", (("coneAngle", "ca", "coneAngle"), ("penumbra", "p", "penumbraAngle"),
                                          ("dropOff", "dro", "dropoff")))
directionalLight = _light_command("directionalLight")
ambientLight = _light_command("ambientLight")


def _extend_light_nodes():
    """nodeType / objectType of an ambient light (a Blender point light) and shadingNode -asLight."""
    node0, obj0, shading0 = _shim.nodeType, _shim.objectType, _shim.shadingNode

    def ambient(name):
        n = str(name).rsplit("|", 1)[-1]
        ob = bpy.data.objects.get(n) or next((o for o in bpy.data.objects if _shim.shape_of(o) == n), None)
        if ob is not None and ob.get(LIGHT_TYPE_PROP) and ob.name != n:
            return ob[LIGHT_TYPE_PROP]
        return None

    def nodeType(*args, **kwargs):
        if args and not kwargs and ambient(args[0]):
            return ambient(args[0])
        return node0(*args, **kwargs)

    def objectType(*args, **kwargs):
        if args and not kwargs and ambient(args[0]):
            return ambient(args[0])
        return obj0(*args, **kwargs)

    def shadingNode(*args, **kwargs):
        light = kwargs.get("asLight", kwargs.get("al", False))
        names = list(_flatten(args))
        if light and names and str(names[0]) in _LIGHT_KINDS:
            kw = {k: v for k, v in kwargs.items() if k not in ("asLight", "al")}
            n = kw.pop("name", kw.pop("n", None))
            if kw:
                raise TypeError(f"shadingNode: Invalid flag '{next(iter(kw))}'")
            return make_light(str(names[0]), n).name
        return shading0(*args, **kwargs)

    for fn, old in ((nodeType, node0), (objectType, obj0), (shadingNode, shading0)):
        fn.__name__, fn.__doc__, fn.__wrapped__ = old.__name__, old.__doc__, old
        setattr(_shim, old.__name__, fn)


# --- registration ---------------------------------------------------------------------------------------------------

def _extend_shim():
    """Commands that make nodes put them in the current namespace."""
    _extend_light_nodes()
    for n in list(_shim.__all__):
        fn = getattr(_shim, n, None)
        if callable(fn) and n not in ("namespace", "namespaceInfo", "ls", "select", "getAttr", "setAttr",
                                      "objExists", "listRelatives", "nodeType", "objectType", "attributeQuery",
                                      "listAttr", "xform", "move", "rotate", "scale", "currentTime",
                                      "keyframe", "polyEvaluate", "listHistory", "listConnections", "rename",
                                      "delete", "connectionInfo", "isConnected", "currentUnit",
                                      "exactWorldBoundingBox", "polySelect", "polyListComponentConversion",
                                      "playbackOptions", "file"):
            setattr(_shim, n, _in_namespace(fn))


__all__ = ["namespace", "namespaceInfo", "align", "curve", "pointLight", "spotLight", "directionalLight",
           "ambientLight"]
