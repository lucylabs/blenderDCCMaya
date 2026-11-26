# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: MASH networks (operators/mash_nodes.py; values from Maya 2027.3, parity 3900-3969).

- ``getAttr`` / ``setAttr`` / ``setKeyframe`` / ``connectAttr`` / ``listConnections`` of MASH node plugs
  (``MASH1_Distribute.pointCount``, ``MASH1_Offset.positionOffset``, a falloff's ``falloffShape`` set through its
  transform, ``<locator>.worldMatrix[0]`` -> ``MASH1_Distribute.initialStateMatrix[0]``, ...).
- ``ls -type MASH_*`` / ``instancer``, ``nodeType``, ``objExists``, ``select``, ``delete``, ``listRelatives`` (a
  falloff shape's transform) know the MASH nodes.
- ``createMeshFromPoints -waiter`` (Utilities > Create Mesh from MASH Points) and the MASH menu's runtime commands:
  ``CreateMashNetwork``, ``SwitchMashGeometryType``, ``CreateMeshFromMashPoints``, ``OpenMashEditor``.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten

_WRAPPED = ["getAttr", "setAttr", "setKeyframe", "connectAttr", "listConnections", "ls", "nodeType", "objExists",
            "select", "delete", "listRelatives"]
_COMMANDS = ["createMeshFromPoints"]
_RUNTIME = ["CreateMashNetwork", "SwitchMashGeometryType", "CreateMeshFromMashPoints", "OpenMashEditor"]
__all__ = _WRAPPED + _COMMANDS + _RUNTIME
MEL_PROCS = ()

_BASE = {}
MASH_TYPES = ("MASH_Waiter", "MASH_Distribute", "MASH_Repro", "MASH_Falloff", "instancer")
MSG_NO_WAITER = "Select a MASH Waiter node."


def _extend_shim():
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name, None))


def _mn():
    from ..operators import mash_nodes
    return mash_nodes


def _split(plug):
    node, _, attr = str(plug).partition(".")
    return node.rsplit("|", 1)[-1], attr


def _mash_plug(plug):
    """(node name, attr, owner info) when ``plug`` is a MASH node attribute, else None."""
    if not isinstance(plug, str) or "." not in plug:
        return None
    node, attr = _split(plug)
    f = _mn().find(node)
    if f is None:
        fo = bpy.data.objects.get(node)
        if fo is not None and fo.get(_mn().FALLOFF_PROP) and _mn().has_attr("MASH_Falloff", attr) and \
                attr not in ("visibility",):
            return node + "Shape", attr, _mn().find(node + "Shape")
        return None
    return node, attr, f


def _maya_value(v):
    if isinstance(v, list):
        return [tuple(v)]
    return v


# --- attributes -----------------------------------------------------------------------------------------------------

def getAttr(*args, **kwargs):
    plug = args[0] if args else None
    hit = _mash_plug(plug)
    if hit is None:
        return _BASE["getAttr"](*args, **kwargs)
    node, attr, (ob, kind, nd) = hit
    mn = _mn()
    t = kwargs.get("time", kwargs.get("t"))
    if kind == "waiter" and attr == "positions":
        return [tuple(p) for p in mn.points(node)["position"]] or None
    if kind == "falloff":
        return _maya_value(mn._falloff_attr(ob, node, attr, t))
    if kind == "output" and bpy.data.objects.get(node) is not None:
        return _BASE["getAttr"](*args, **kwargs)       # the Instancer transform
    if not mn.has_attr(nd["type"], attr):
        raise ValueError("No object matches name: %s" % plug)
    return _maya_value(mn.get(node, attr, t))


def setAttr(*args, **kwargs):
    plug = args[0] if args else None
    hit = _mash_plug(plug)
    if hit is None:
        return _BASE["setAttr"](*args, **kwargs)
    node, attr, (ob, kind, nd) = hit
    if kind == "output" and bpy.data.objects.get(node) is not None:
        return _BASE["setAttr"](*args, **kwargs)
    vals = list(_flatten(args[1:]))
    mn = _mn()
    if kind == "falloff":
        ob[mn._key(node, attr)] = vals[0] if len(vals) == 1 else vals
        if attr == "falloffShape":
            fob = bpy.data.objects.get(nd["object"])
            if fob is not None:
                fob.empty_display_type = 'CUBE' if int(vals[0]) == 2 else 'SPHERE'
        mn.update(ob)
        return None
    if not mn.has_attr(nd["type"], attr):
        raise RuntimeError("setAttr: No object matches name: %s" % plug)
    mn.set_value(node, attr, vals if len(vals) > 1 else vals[0])
    return None


def setKeyframe(*args, **kwargs):
    targets = [str(a) for a in _flatten(args)]
    mash = [t for t in targets if _mn().find(t.partition(".")[0]) is not None]
    if not mash:
        return _BASE["setKeyframe"](*args, **kwargs)
    at = kwargs.get("attribute", kwargs.get("at"))
    ats = [at] if isinstance(at, str) else list(at or [])
    t = kwargs.get("time", kwargs.get("t"))
    v = kwargs.get("value", kwargs.get("v"))
    if isinstance(t, (list, tuple)):
        t = t[0]
    if t is None:
        t = bpy.context.scene.frame_current
    n = 0
    for target in mash:
        node, _, attr = target.partition(".")
        for a in ([attr] if attr else ats):
            _mn().key_value(node, a, float(t), v)
            n += 1
    return n


def connectAttr(*args, **kwargs):
    src, dst = (str(a) for a in args[:2])
    hit = _mash_plug(dst)
    if hit is None:
        return _BASE["connectAttr"](*args, **kwargs)
    node, attr, (ob, kind, nd) = hit
    owner = src.partition(".")[0].rsplit("|", 1)[-1]
    sob = bpy.data.objects.get(owner)
    if sob is None:       # a shape (curveShape.worldSpace): its transform
        for o in bpy.data.objects:
            if _shim.shape_of(o) == owner:
                sob = o
                break
    plug = "%s.%s" % (node, attr)
    net = _mn().network(ob)
    if plug in net.get("links", {}) and not kwargs.get("force", kwargs.get("f")):
        raise RuntimeError("'%s' already has an incoming connection from '%s'." % (plug, net["links"][plug]))
    _mn().connect(sob.name if sob is not None else owner, plug)
    return None


def listConnections(*args, **kwargs):
    plug = args[0] if args else None
    if isinstance(plug, str) and "." in plug:
        hit = _mash_plug(plug)
        if hit is not None:
            node, attr, (ob, kind, nd) = hit
            src = _mn().links(_mn().network(ob), node, attr)
            return [src] if src else None
    elif isinstance(plug, str) and _mn().find(plug) is not None:
        ob = _mn().find(plug)[0]
        net = _mn().network(ob)
        out = sorted(set(_mn().links(net, plug).values()))
        return out or None
    return _BASE["listConnections"](*args, **kwargs)


# --- nodes ----------------------------------------------------------------------------------------------------------

def _mash_of_type(types):
    mn = _mn()
    out = []
    for ob in mn.waiter_objects():
        net = mn.network(ob)
        cand = [(ob.name, "MASH_Waiter")] + [(n["name"], n["type"]) for n in net["nodes"]]
        cand.append((net["output"], "MASH_Repro" if net["geometry"] == "Repro" else "instancer"))
        for fos in net.get("falloffs", {}).values():
            cand += [(fo + "Shape", "MASH_Falloff") for fo in fos]
        out += [n for n, t in cand if t in types]
    return out


def ls(*args, **kwargs):
    typ = kwargs.get("type", kwargs.get("typ"))
    if typ is not None:
        types = [typ] if isinstance(typ, str) else list(typ)
        mash_types = [t for t in types if t in MASH_TYPES or str(t).startswith("MASH_")]
        if mash_types:
            # "instancer" is also Maya's particle instancer (nParticles > Instancer): the base ls lists those
            rest = [t for t in types if t not in mash_types or t == "instancer"]
            out = _mash_of_type(mash_types)
            if rest:
                kw = dict(kwargs)
                kw.pop("typ", None)
                kw["type"] = rest
                out += [n for n in (_BASE["ls"](*args, **kw) or []) if n not in out]
            if args:
                names = {str(a) for a in _flatten(args)}
                out = [n for n in out if n in names]
            return out
    res = _BASE["ls"](*args, **kwargs)
    if (kwargs.get("selection") or kwargs.get("sl")) and res is not None:
        return res
    return res


def nodeType(*args, **kwargs):
    name = args[0] if args else None
    if isinstance(name, str) and not kwargs:
        t = _mn().node_type(name)
        if t is not None:
            return t
    return _BASE["nodeType"](*args, **kwargs)


def objExists(*args, **kwargs):
    name = args[0] if args else None
    if isinstance(name, str):
        node, _, attr = name.partition(".")
        f = _mn().find(node)
        if f is not None:
            return not attr or _mn().has_attr(f[2]["type"], attr)
    return _BASE["objExists"](*args, **kwargs)


def select(*args, **kwargs):
    names = [str(n) for n in _flatten(args)]
    mash = [n for n in names if _mn().find(n) is not None and
            (bpy.data.objects.get(n) is None or _mn().waiter_object(n) is not None)]
    if not mash or any(k in kwargs for k in ("deselect", "d", "toggle", "tgl", "clear", "cl")):
        return _BASE["select"](*args, **kwargs)
    add = bool(kwargs.get("add") or kwargs.get("af") or kwargs.get("addFirst"))
    others = [n for n in names if n not in mash]
    if others:
        _BASE["select"](*others, **kwargs)
        add = True
    _mn().select_mash(mash, add=add)
    return None


def delete(*args, **kwargs):
    names = [str(n) for n in _flatten(args)] or ([] if kwargs else list(_selected_mash()))
    mn = _mn()
    waiters = [n for n in names if mn.waiter_object(n) is not None]
    chain = [n for n in names if n not in waiters and (mn.find(n) or (None, None))[1] == "node"]
    if not waiters and not chain:
        return _BASE["delete"](*args, **kwargs)
    for n in chain:
        if mn.find(n) is not None and mn.find(n)[2]["type"] != "MASH_Distribute":
            mn.remove_node(n)
    for w in waiters:
        mn.delete_network(w)
    rest = [n for n in names if n not in waiters and n not in chain and bpy.data.objects.get(n) is not None]
    if rest:
        _BASE["delete"](*rest)
    return None


def listRelatives(*args, **kwargs):
    name = str(args[0]) if args else ""
    f = _mn().find(name)
    if f is not None and f[1] == "falloff":
        if kwargs.get("parent") or kwargs.get("p"):
            return [f[2]["object"]]
        if name == f[2]["object"] and (kwargs.get("shapes") or kwargs.get("s")):
            return [f[2]["name"]]
    return _BASE["listRelatives"](*args, **kwargs)


def _selected_mash():
    from . import cmds_nodes
    return [n for n in cmds_nodes.extra_selection() if _mn().find(n) is not None]


def _selected_waiter():
    mn = _mn()
    for n in _selected_mash():
        f = mn.find(n)
        if f is not None:
            return f[0].name
    for ob in _shim._selection():
        w = ob.get(mn.OUTPUT_PROP)
        if w and mn.waiter_object(w) is not None:
            return w
    return None


# --- commands -------------------------------------------------------------------------------------------------------

def createMeshFromPoints(*args, **kwargs):
    """``createMeshFromPoints -waiter MASH1``: a mesh with one vertex per visible point (Maya returns nothing)."""
    w = kwargs.get("waiter", kwargs.get("w")) or _selected_waiter()
    if not w or _mn().waiter_object(w) is None:
        raise RuntimeError(MSG_NO_WAITER)
    name = _mn().mesh_from_points(w)
    _shim._select_only([bpy.data.objects[name]])
    return None


def CreateMashNetwork(*args, **kwargs):
    """MASH > Create MASH Network (``MASH.api.Network().createNetwork()``) on the selection."""
    from . import mash_api
    mash_api.Network().createNetwork()
    return None


def SwitchMashGeometryType(*args, **kwargs):
    """MASH > Utilities > Switch MASH Geometry Type (the selected network: Repro <-> Instancer)."""
    w = _selected_waiter()
    if w is None:
        raise RuntimeError(MSG_NO_WAITER)
    _mn().switch_geometry(w)
    _BASE["select"](clear=True)
    return None


def CreateMeshFromMashPoints(*args, **kwargs):
    return createMeshFromPoints()


def OpenMashEditor(*args, **kwargs):
    """MASH > MASH Editor: the kit's MASH Editor window (no-op without a window, as in batch mode)."""
    if bpy.app.background:
        return None
    try:
        bpy.ops.allset.mash_editor('INVOKE_DEFAULT')
    except (AttributeError, RuntimeError):
        pass
    return None
