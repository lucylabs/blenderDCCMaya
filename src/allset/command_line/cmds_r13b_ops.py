# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 13b (parity scenarios 2260-2353; values from Maya 2027.3):

- ``move -objectSpace`` without ``-r`` on objects: the object goes to that offset from its parent's origin along the
  world axes (parity 2308: a locator at the world origin under a group at 1 0 0 turned 45 in Y, moved -os 2 1 0,
  ends at 3 1 0, translate 1.414 1 1.414). Components: ``-os`` moves along the object's axes
  (cmds_components.move_components).
- ``duplicate -renameChildren``: the copied children's shapes get new numbers like Maya's (boxShape -> boxShape1, not
  box1Shape), the copies are listed in Maya's child order (creation order), and a duplicate of objects that were not
  selected leaves the selection as it was (the copies don't take their originals' selection).
- ``addAttr`` on a shape name: the attribute is the shape's, so ``listAttr`` of the transform leaves it out (Blender
  keeps both on one object).
- ``editDisplayLayerMembers -q``: Maya lists the members newest first (parity 2319: box, then cone, made L1 -> cone,
  box).
- ``select particleCloud1`` (Maya's default volume material, listed by ``ls -materials``, ``nodeType``
  particleCloud): selected like the other default materials; ``select <shading group>`` selects its members (Maya
  expands a set unless ``-noExpand``; parity 2283: initialShadingGroup -> boxShape, an empty one -> nothing).
- ``cutKey -animation keys`` (the selected keys): the curves keep Maya's auto tangents afterwards.
- The kit's non-DAG selection (a shadingNode the last command selected) is dropped as soon as a command changes the
  object selection (parity 2279: a texture, then a camera made and deleted, leaves nothing selected).
- Shape Editor > File > Export Shapes / Import Shapes: ``blendShape -e -export file`` writes the node's targets
  (names, weights, per-vertex offsets) to the kit's own JSON file (Maya's .shp is a binary Maya format);
  ``blendShape -e -importTargets file`` adds them back as targets. ``blendShape base -n name`` with no target makes an
  empty blendShape node (a Basis shape key), ``delete <blendShape>`` removes it (the base gets its shape back).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import json
import os

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["move", "duplicate", "addAttr", "listAttr", "editDisplayLayerMembers", "select", "nodeType", "cutKey",
            "blendShape", "delete"]
__all__ = list(_WRAPPED)
MEL_PROCS = ()

_BASE = {}
SHAPE_ATTRS = "allset_shape_attrs"     # object: names of the attributes addAttr gave its shape
PARTICLE_CLOUD = "particleCloud1"
SHP_FORMAT = "allset-blendShape-targets"


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))
    if _drop_stale_nodes not in _shim.AFTER_COMMAND:
        _shim.AFTER_COMMAND.append(_drop_stale_nodes)


def _kw(kwargs, *names):
    for n in names:
        if n in kwargs:
            return kwargs.pop(n)
    return None


def _drop_stale_nodes(_name, _kwargs):
    """After each command: the non-DAG selection goes once the object selection changed (cmds_nodes.extra_selection
    checks lazily, so a later command that brought the old object selection back revived it)."""
    from . import cmds_nodes
    cmds_nodes.extra_selection()


# --- move -os ------------------------------------------------------------------------------------------------------

def move(*args, **kwargs):
    """``move``; also ``-objectSpace`` without ``-r`` on objects (the values from the object's own pivot)."""
    kw = dict(kwargs)
    os_ = any(kw.get(k) for k in ("objectSpace", "os"))
    rel = any(kw.get(k) for k in ("relative", "r"))
    if not os_ or rel:
        return _BASE["move"](*args, **kwargs)
    try:
        values, names = _shim._split_values(args)
    except ValueError:
        return _BASE["move"](*args, **kwargs)
    names = [n for n in names if n is not None]
    if any(not isinstance(n, (str, bpy.types.Object)) or "." in str(n) for n in names):
        return _BASE["move"](*args, **kwargs)
    for k in ("objectSpace", "os"):
        kw.pop(k, None)
    bpy.context.view_layer.update()
    for ob in _shim._objects(names):
        origin = _shim.to_maya(_shim._frame(ob).translation)
        target = [_shim._from_bu(o) + x for o, x in zip(origin, values)]
        _BASE["move"](*target, ob.name, **kw)
    return None


# --- duplicate -renameChildren ----------------------------------------------------------------------------------------

def _creation_order():
    from ..ui import outliner_order
    return {ob: n for ob, n in outliner_order.numbers(list(bpy.data.objects))}


def _by_name(ob):
    out = []
    for c in ob.children:
        out += [c] + _by_name(c)
    return out


def duplicate(*args, **kwargs):
    """``duplicate``; with ``-renameChildren`` the children's shapes numbered like Maya's, Maya's child order; the
    selection stays when the originals were not selected."""
    names = list(_flatten(args))
    try:
        obs = [_shim._object(n) for n in names]
    except (ValueError, RuntimeError):
        return _BASE["duplicate"](*args, **kwargs)
    rc = any(kwargs.get(k) for k in ("renameChildren", "rc"))
    picked = list(_shim._selection())
    sources = {ob: _by_name(ob) for ob in obs}
    out = _BASE["duplicate"](*args, **kwargs)
    if not obs or not isinstance(out, list):
        return out
    if rc:
        from .cmds_nodes import unique_node_name
        made = set(out)
        roots = [bpy.data.objects[n] for n in out if bpy.data.objects.get(n) is not None and (
            bpy.data.objects[n].parent is None or bpy.data.objects[n].parent.name not in made)]
        order = _creation_order()
        src_order = {}
        for src, new in zip(obs, roots):
            for s, c in zip(sources[src], _by_name(new)):
                src_order[c] = order.get(s, 0)
                sh = _shim.shape_of(s)
                if c.data is not None and sh and c.data.users == 1 and _shim.shape_of(c) == c.data.name:
                    taken = {_shim.shape_of(o) for o in bpy.data.objects} - {None}
                    taken |= {o.name for o in bpy.data.objects}
                    c.data.name = unique_node_name(sh, taken | _all_node_names())   # Maya: boxShape -> boxShape1
        listed = []
        for new in roots:
            listed += [new.name] + [c.name for c in _below_in(new, src_order) if c.name in made]
        out = listed + [n for n in out if n not in listed]
    if names and not any(o in picked for o in obs):
        for ob in bpy.context.view_layer.objects:
            if ob.select_get() and ob not in picked:
                ob.select_set(False)
    return out


def _all_node_names():
    from . import cmds_nodes
    return cmds_nodes._all_names()


def _below_in(ob, order):
    """``ob``'s descendants, depth first, children by ``order`` (their originals' creation order)."""
    out = []
    for c in sorted(ob.children, key=lambda o: (order.get(o, 0), o.name)):
        out += [c] + _below_in(c, order)
    return out


# --- shape attributes ---------------------------------------------------------------------------------------------

def addAttr(*args, **kwargs):
    """``addAttr``; an attribute added to a shape is noted as the shape's (listAttr of the transform leaves it out)."""
    out = _BASE["addAttr"](*args, **kwargs)
    if any(kwargs.get(k) for k in ("query", "q", "edit", "e")):
        return out
    long = kwargs.get("longName", kwargs.get("ln"))
    if not long:
        return out
    for n in _flatten(args):
        if isinstance(n, str) and _shim._is_shape_name(n):
            ob = _shim._object(n)
            have = list(ob.get(SHAPE_ATTRS, []))
            if long not in have:
                ob[SHAPE_ATTRS] = have + [str(long)]
    return out


def listAttr(*args, **kwargs):
    """``listAttr``; a transform's list leaves out its shape's attributes."""
    out = _BASE["listAttr"](*args, **kwargs)
    names = [n for n in _flatten(args) if isinstance(n, str)]
    if not out or len(names) != 1 or bpy.data.objects.get(names[0].rsplit("|", 1)[-1]) is None:
        return out
    shape_attrs = set(bpy.data.objects[names[0].rsplit("|", 1)[-1]].get(SHAPE_ATTRS, []))
    if not shape_attrs:
        return out
    return [a for a in out if a not in shape_attrs] or None


# --- display layer members ------------------------------------------------------------------------------------------

def editDisplayLayerMembers(*args, **kwargs):
    """``editDisplayLayerMembers``; ``-q``: the member transforms newest first, like Maya."""
    out = _BASE["editDisplayLayerMembers"](*args, **kwargs)
    if not out or not any(kwargs.get(k) for k in ("query", "q")):
        return out
    from . import cmds_layers_ops
    names = list(_flatten(args))
    coll = cmds_layers_ops.layer(str(names[0])) if names else None
    if coll is None:
        return out
    linked = [o.name for o in reversed(list(coll.objects))]
    short = {n: n.rsplit("|", 1)[-1] for n in out}
    rank = {n: i for i, n in enumerate(linked)}
    first = sorted((n for n in out if short[n] in rank), key=lambda n: rank[short[n]])
    return first + [n for n in out if short[n] not in rank]


# --- select particleCloud1, shading groups -------------------------------------------------------------------------------------------

def _expand_shading_groups(names, kwargs):
    """Maya ``select <shadingEngine>`` selects the set's members (an empty one: nothing), unless ``-noExpand``."""
    if any(kwargs.get(k) for k in ("noExpand", "ne")):
        return names
    out = []
    for n in names:
        kind = None
        if isinstance(n, str) and bpy.data.objects.get(n) is None:
            try:
                kind = _shim.nodeType(n)
            except (RuntimeError, ValueError, TypeError):
                kind = None
        if kind == "shadingEngine":
            out += [m for m in (_shim.sets(n, q=True) or []) if m not in out]
        elif n not in out:
            out.append(n)
    return out


def select(*args, **kwargs):
    """``select``; also Maya's default particleCloud1 material, and a shading group = its members."""
    names = list(_flatten(args))
    if not names:
        return _BASE["select"](*args, **kwargs)
    expanded = _expand_shading_groups(names, kwargs)
    if expanded != names:
        if not expanded and not any(kwargs.get(k) for k in ("add", "af", "addFirst", "tgl", "toggle", "deselect",
                                                             "d")):
            return _BASE["select"](clear=True)
        if not expanded:
            return None
        names = expanded
        args = (expanded,)
    if PARTICLE_CLOUD not in names or bpy.data.objects.get(PARTICLE_CLOUD) is not None or \
            bpy.data.materials.get(PARTICLE_CLOUD) is not None:
        return _BASE["select"](*args, **kwargs)
    from . import cmds_nodes
    rest = [n for n in names if n != PARTICLE_CLOUD]
    if any(kwargs.get(k) for k in ("deselect", "d")):
        result = _BASE["select"](*rest, **kwargs) if rest else None
        cmds_nodes.select_nodes([n for n in cmds_nodes.extra_selection() if n != PARTICLE_CLOUD], keep_objects=True)
        return result
    add = any(kwargs.get(k) for k in ("add", "af", "addFirst", "tgl", "toggle"))
    result = _BASE["select"](*rest, **kwargs) if rest else None if add else _BASE["select"](clear=True)
    now = cmds_nodes.extra_selection()
    given = [n for n in names if n == PARTICLE_CLOUD or n in now]
    # Maya's order: the nodes as given (after the ones an -add kept); the objects the sets brought come after
    cmds_nodes.select_nodes([n for n in now if n not in given] + given, keep_objects=True)
    return result


def _particle_cloud_listed():
    return PARTICLE_CLOUD in (_shim.ls(materials=True) or [])


def nodeType(*args, **kwargs):
    """``nodeType``; particleCloud1 (listed by ``ls -materials``) is a particleCloud."""
    names = list(_flatten(args))
    if names == [PARTICLE_CLOUD] and not kwargs and bpy.data.objects.get(PARTICLE_CLOUD) is None and \
            bpy.data.materials.get(PARTICLE_CLOUD) is None and _particle_cloud_listed():
        return "particleCloud"
    return _BASE["nodeType"](*args, **kwargs)


# --- cutKey: Maya's auto tangents after the cut ------------------------------------------------------------------------

def cutKey(*args, **kwargs):
    """``cutKey``; the curves the selected keys were cut from keep Maya's auto tangents."""
    anim = kwargs.get("animation", kwargs.get("an"))
    if anim is None or str(anim) != "keys" or list(_flatten(args)):
        return _BASE["cutKey"](*args, **kwargs)
    from .cmds_key_ops2 import scene_curves
    touched = [fc for _ob, _key, fc in scene_curves() if any(kp.select_control_point for kp in fc.keyframe_points)]
    out = _BASE["cutKey"](*args, **kwargs)
    from ..operators import maya_tangents
    for fc in touched:
        if len(fc.keyframe_points):
            maya_tangents.apply(fc)     # (no fc.update() after: Blender would place its own automatic handles)
    bpy.context.view_layer.update()
    return out


# --- blendShape: export / import targets, empty node, delete --------------------------------------------------------

def _blend_key(name):
    """(base object, Key) of the kit blendShape node ``name`` (a Key datablock owned by a mesh), else None."""
    if not isinstance(name, str) or bpy.data.objects.get(name) is not None:
        return None
    key = bpy.data.shape_keys.get(name)
    if key is None:
        return None
    from ..ui import shape_editor
    ob = shape_editor.owner(key)
    return (ob, key) if ob is not None else None


def _export(key, path):
    from ..operators import blend_shapes_227
    basis = key.key_blocks[0]
    targets = []
    for kb in blend_shapes_227.target_blocks(key):
        deltas = []
        for i, (p, b) in enumerate(zip(kb.data, basis.data)):
            d = p.co - b.co
            if d.length > 1e-9:
                deltas.append([i, d.x, d.y, d.z])
        targets.append({"name": kb.name, "weight": float(kb.value), "deltas": deltas})
    data = {"format": SHP_FORMAT, "version": 1, "node": key.name, "vertices": len(basis.data),
            "space": "object space, Blender axes and units", "targets": targets}
    folder = os.path.dirname(os.path.abspath(path))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1)


def _import(ob, key, path):
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as ex:
        raise RuntimeError(f"blendShape: cannot read the shapes file {path} ({ex})") from ex
    if not isinstance(data, dict) or data.get("format") != SHP_FORMAT:
        raise RuntimeError(f"blendShape: {path} is not a shapes file the kit exported (Maya's binary .shp files "
                           "can't be read)")
    if int(data.get("vertices", -1)) != len(ob.data.vertices):
        raise RuntimeError(f"blendShape: {path} was exported from a mesh with {data.get('vertices')} vertices, "
                           f"{ob.name} has {len(ob.data.vertices)}")
    from mathutils import Vector
    for t in data.get("targets", []):
        kb = ob.shape_key_add(name=str(t["name"]), from_mix=False)
        kb.value = float(t.get("weight", 0.0))
        basis = key.key_blocks[0]
        for i, dx, dy, dz in t.get("deltas", []):
            kb.data[int(i)].co = basis.data[int(i)].co + Vector((dx, dy, dz))
    ob.data.update()


def blendShape(*args, **kwargs):
    """``blendShape``; also ``-e -export file`` / ``-e -importTargets file`` and a node with no target."""
    kw = dict(kwargs)
    export = _kw(kw, "export", "ep")
    imp = _kw(kw, "importTargets", "ip")
    names = [n for n in _flatten(args)]
    edit = any(kw.get(k) for k in ("edit", "e"))
    if export is not None or imp is not None:
        if not edit or not names:
            raise RuntimeError("blendShape: -export / -importTargets need -edit and the blendShape node")
        for k in ("edit", "e"):
            kw.pop(k, None)
        _Flags("blendShape", kw).done()
        found = _blend_key(str(names[0]))
        if found is None:
            raise RuntimeError(f"No blendShape node named {names[0]}")
        ob, key = found
        if export is not None:
            _export(key, str(export))
        if imp is not None:
            _import(ob, key, str(imp))
        _shim._view_layer()
        return None
    query = any(kw.get(k) for k in ("query", "q"))
    if edit or query or len(names) != 1:
        return _BASE["blendShape"](*args, **kwargs)
    try:
        ob = _shim._object(names[0])
    except (ValueError, RuntimeError):
        return _BASE["blendShape"](*args, **kwargs)
    if ob.type != 'MESH' or ob.data.shape_keys is not None:
        return _BASE["blendShape"](*args, **kwargs)
    name = _kw(kw, "name", "n")
    for long, short in (("frontOfChain", "foc"), ("origin", "o"), ("topologyCheck", "tc")):
        _kw(kw, long, short)
    _Flags("blendShape", kw).done()
    ob.shape_key_add(name="Basis", from_mix=False)
    key = ob.data.shape_keys
    from ..operators import naming
    taken = {k.name for k in bpy.data.shape_keys if k != key}
    want = str(name) if name else ""
    if want and want in taken:
        raise RuntimeError(f"blendShape: {want} already exists")
    key.name = want or f"blendShape{naming.next_number('blendShape', taken)}"
    _shim._view_layer()
    return [key.name]


def delete(*args, **kwargs):
    """``delete``; also a blendShape node by name (its base gets its own shape back, the targets go)."""
    names = [n for n in _flatten(args)]
    found = [(n, _blend_key(n)) for n in names] if names and not kwargs else []
    mine = [(n, f) for n, f in found if f is not None]
    if not mine:
        return _BASE["delete"](*args, **kwargs)
    for _n, (ob, _key) in mine:
        if ob.data.shape_keys is not None:
            ob.shape_key_clear()
        ob.data.update()
    rest = [n for n in names if n not in {m for m, _f in mine}]
    _shim._view_layer()
    return _BASE["delete"](*rest) if rest else None
