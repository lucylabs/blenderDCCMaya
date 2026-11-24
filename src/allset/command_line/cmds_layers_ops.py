# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: display layers on the kit's Layer Editor data (``ui/display_layers.py``).

- ``createDisplayLayer`` (Layer Editor > Create Layer / Create Layer from Selected): the objects given or selected,
  with everything below them unless ``-nr`` (Maya also connects their shapes: ``editDisplayLayerMembers -q`` and
  ``listHistory`` then list the layer for the shapes too). The selection stays. ``-e`` = empty, ``-mc`` = current.
- ``editDisplayLayerMembers layer obj...`` (``defaultLayer`` takes them out of their layer) and ``-q`` (members).
- The layer node: ``getAttr`` / ``setAttr`` ``visibility`` / ``displayType`` / ``hideOnPlayback`` (the Layer Editor's
  V / T-R / P) and the other drawInfo attributes, ``ls -type displayLayer``, ``nodeType`` / ``objectType``,
  ``objExists``, ``delete`` (the members stay), ``rename``, ``listConnections obj.drawOverride -type displayLayer``.
"""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

DEFAULT = "defaultLayer"
SHAPES = "allset_layer_shapes"     # collection: names of the members whose shapes are members too (Maya)
EXTRA = "allset_layer_attrs"       # collection: drawInfo values the kit doesn't draw (stored for getAttr)
NUMBER = "allset_layer_number"     # collection: Maya's identification number (-num)

# Maya displayLayer attributes the kit keeps as values only: (default, type)
_STORED = {"enabled": (True, bool), "shading": (1, int), "texturing": (1, int), "playback": (True, bool),
           "levelOfDetail": (0, int), "color": (0, int), "overrideRGBColors": (0, int)}
_SHORT = {"v": "visibility", "dt": "displayType", "hpb": "hideOnPlayback", "do": "displayOrder",
          "id": "identification", "e": "enabled", "s": "shading", "t": "texturing", "p": "playback",
          "lod": "levelOfDetail", "c": "color", "ovrgbf": "overrideRGBColors"}


def _dl():
    from ..ui import display_layers
    return display_layers


def _scene():
    return bpy.context.scene


def layer(name):
    """The display layer collection called ``name``, or None."""
    name = str(name).rsplit("|", 1)[-1]
    for coll in _dl().layers(_scene()):
        if coll.name == name:
            return coll
    return None


def is_layer_name(name):
    return isinstance(name, str) and (name == DEFAULT or layer(name) is not None) and \
        bpy.data.objects.get(name) is None


def _creation_order():
    return sorted(_dl().layers(_scene()), key=lambda c: c.allset_layer.order)


def _shape_names(coll):
    return [n for n in coll.get(SHAPES, ()) if n in coll.objects]


def _set_shapes(coll, names):
    coll[SHAPES] = sorted(set(names))


def shape_layer(ob):
    """The display layer ``ob``'s shape is a member of (Maya's listHistory of the shape lists it), else None."""
    coll = _dl().layer_of(ob, _scene())
    return coll if coll is not None and ob.name in _shape_names(coll) else None


def members(coll, full=False):
    """Maya's member list: transforms (and joints), then the shapes connected with them."""
    from ..ui import layer_joints
    obs = sorted(coll.objects, key=lambda o: o.name)
    out = [o.name for o in obs]
    out += [j for names in layer_joints.members(coll, _scene()).values() for j in names]
    shapes = set(_shape_names(coll))
    out += [_shim.shape_of(o) for o in obs if o.name in shapes and _shim.shape_of(o)]
    return out


def _below(ob):
    out = []
    for c in ob.children:
        out += [c] + _below(c)
    return out


def _nodes(names):
    """(objects, {skeleton: [joint names]}) of names given to a layer command."""
    from .cmds_rig_common import find_joint
    obs, joints = [], {}
    for n in names:
        if isinstance(n, bpy.types.Object):
            obs.append(n)
            continue
        short = str(n).rsplit("|", 1)[-1].split(".", 1)[0]
        if bpy.data.objects.get(short) is None:
            hit = find_joint(short)
            if hit is not None:
                joints.setdefault(hit[0], []).append(hit[1].name)
                continue
        obs.append(_shim._object(short))
    return obs, joints


def _expand(obs, recurse):
    out = []
    for ob in obs:
        for o in [ob] + (_below(ob) if recurse else []):
            if o not in out:
                out.append(o)
    return out


def _add(coll, obs, joints, recurse):
    dl = _dl()
    obs = _expand(obs, recurse)
    scene = _scene()
    for o in obs:                       # an object leaving another layer leaves its shape there too
        old = dl.layer_of(o, scene)
        if old is not None and old != coll and o.name in old.get(SHAPES, ()):
            _set_shapes(old, [n for n in old[SHAPES] if n != o.name])
    dl.add_nodes(scene, coll, obs, joints)
    shapes = [n for n in coll.get(SHAPES, ()) if n not in {o.name for o in obs}]
    if recurse:
        shapes += [o.name for o in obs if _shim.shape_of(o)]
    _set_shapes(coll, shapes)
    return len(obs) + sum(len(v) for v in joints.values())


def _remove(obs, joints):
    dl, scene = _dl(), _scene()
    from ..ui import layer_joints
    for o in obs:
        old = dl.layer_of(o, scene)
        if old is not None:
            dl.remove_nodes(scene, old, [o])
            if o.name in old.get(SHAPES, ()):
                _set_shapes(old, [n for n in old[SHAPES] if n != o.name])
    for arm, names in joints.items():
        for n in names:
            pb = arm.pose.bones.get(n)
            old = layer_joints.layer_of(pb) if pb is not None else None
            if old is not None:
                dl.remove_nodes(scene, old, joints={arm: [n]})
    return len(obs) + sum(len(v) for v in joints.values())


def _set_current(coll):
    _scene().allset_layer_index = _dl().layers(_scene()).index(coll)


def createDisplayLayer(*args, **kwargs):
    """Maya ``createDisplayLayer``: a new layer (``layerN``, or ``-n``) of the objects given or selected (with what
    is below them unless ``-nr``), ``-e`` empty; the selection stays. Returns the layer's name."""
    from .cmds_nodes import unique_node_name, _all_names
    f = _Flags("createDisplayLayer", kwargs)
    name = f.get("name", "n")
    number = f.get("number", "num")
    empty = f.get("empty", "e", False)
    no_recurse = f.get("noRecurse", "nr", False)
    current = f.get("makeCurrent", "mc", False)
    f.done()
    names = list(_flatten(args))
    if empty:
        obs, joints = [], {}
    elif names:
        obs, joints = _nodes(names)
    else:
        _o, joints, _w = _dl().selected_nodes(bpy.context)
        obs = list(_shim._selection())
        obs = [o for o in obs if o.type != 'ARMATURE' or o not in joints]
    dl = _dl()
    coll = dl.new_layer(_scene())
    taken = _all_names() | {c.name for c in bpy.data.collections if c is not coll} | {DEFAULT}
    coll.name = unique_node_name(str(name), taken) if name else dl.next_layer_name()
    if number is not None:
        coll[NUMBER] = int(number)
    if obs or joints:
        _add(coll, obs, joints, not no_recurse)
    if current:
        _set_current(coll)
    return coll.name


def editDisplayLayerMembers(*args, **kwargs):
    """Maya ``editDisplayLayerMembers layer obj...``: the objects (with what is below them unless ``-nr``) join
    ``layer`` (``defaultLayer``: they leave their layer); returns how many. ``-q``: the members (None when empty)."""
    f = _Flags("editDisplayLayerMembers", kwargs)
    query = f.get("query", "q", False)
    no_recurse = f.get("noRecurse", "nr", False)
    full = f.get("fullNames", "fn", False)
    f.done()
    names = list(_flatten(args))
    if not names:
        raise RuntimeError("editDisplayLayerMembers: a display layer is needed")
    lay, rest = str(names[0]), names[1:]
    if lay == DEFAULT:
        if query:
            scene = _scene()
            return [o.name for o in scene.objects if _dl().layer_of(o, scene) is None
                    and o.name not in _shim.DEFAULT_CAMERAS] or None
        obs, joints = _nodes(rest) if rest else (list(_shim._selection()), {})
        return _remove(_expand(obs, not no_recurse), joints)
    coll = layer(lay)
    if coll is None:
        raise RuntimeError(f"editDisplayLayerMembers: No display layer matches name: {lay}")
    if query:
        out = members(coll, full)
        if full:
            out = [_shim._long_name(bpy.data.objects[n]) if bpy.data.objects.get(n) is not None else n
                   for n in out]
        return out or None
    obs, joints = _nodes(rest) if rest else (list(_shim._selection()), {})
    return _add(coll, obs, joints, not no_recurse)


# --- the layer node ---------------------------------------------------------------------------------------------------

def _attr_value(coll, attr):
    attr = _SHORT.get(attr, attr)
    if coll is None:                    # defaultLayer
        return {"visibility": True, "displayType": 0, "hideOnPlayback": False, "displayOrder": 0,
                "identification": 0}.get(attr, _STORED.get(attr, (None,))[0])
    pg = coll.allset_layer
    if attr == "visibility":
        return bool(pg.visible)
    if attr == "displayType":
        return [t[0] for t in _dl().TYPES].index(pg.display_type)
    if attr == "hideOnPlayback":
        return not pg.playback
    if attr == "displayOrder":
        return int(pg.order)
    if attr == "identification":
        return int(coll.get(NUMBER, pg.order))
    if attr in _STORED:
        default, kind = _STORED[attr]
        return kind(coll.get(EXTRA, {}).get(attr, default))
    return None


def _set_attr_value(coll, attr, value):
    attr = _SHORT.get(attr, attr)
    pg = coll.allset_layer
    if attr == "visibility":
        pg.visible = bool(value)
    elif attr == "displayType":
        pg.display_type = _dl().TYPES[max(0, min(2, int(value)))][0]
    elif attr == "hideOnPlayback":
        pg.playback = not bool(value)
    elif attr == "displayOrder":
        pg.order = int(value)
    elif attr == "identification":
        coll[NUMBER] = int(value)
    elif attr in _STORED:
        extra = dict(coll.get(EXTRA, {}))
        extra[attr] = _STORED[attr][1](value)
        coll[EXTRA] = extra
    else:
        return False
    return True


def _plug(attr):
    """(layer collection or None for defaultLayer, attribute) of a ``layer.attr`` plug, else None."""
    if not isinstance(attr, str) or "." not in attr:
        return None
    node, name = attr.split(".", 1)
    if not is_layer_name(node):
        return None
    return layer(node), name


def _wrap_get(old):
    def getAttr(attr, *args, **kwargs):
        hit = _plug(attr)
        if hit is None:
            return old(attr, *args, **kwargs)
        value = _attr_value(*hit)
        if value is None:
            raise ValueError(f"getAttr: No attribute '{attr}'")
        return value
    return getAttr


def _wrap_set(old):
    def setAttr(attr, *values, **kwargs):
        hit = _plug(attr)
        if hit is None:
            return old(attr, *values, **kwargs)
        coll, name = hit
        vals = list(_flatten(values))
        if coll is None or not vals:
            raise RuntimeError(f"setAttr: '{attr}' can't be set")
        picked = _selected_members(coll)
        if not _set_attr_value(coll, name, vals[0]):
            raise RuntimeError(f"setAttr: '{attr}' can't be set")
        _keep_selected(picked)
        return None
    return setAttr


def _selected_members(coll):
    from . import cmds_nodes
    extra = cmds_nodes.extra_selection()
    out = []
    for o in coll.objects:
        try:
            if o.select_get() or o.name in extra:
                out.append(o)
        except RuntimeError:
            continue
    return out


def _keep_selected(obs):
    """Maya keeps hidden / templated layer members in the selection list; Blender drops an object it hides or makes
    unselectable, so the kit keeps its name beside the object selection (``cmds_nodes._EXTRA``) and selects it again
    once it can."""
    from . import cmds_nodes
    if not obs:
        return
    extra = cmds_nodes.extra_selection()
    for o in obs:
        try:
            if not o.hide_select and o.visible_get():
                o.select_set(True)
        except RuntimeError:
            pass
    kept = [n for n in extra if n not in {o.name for o in obs}]
    kept += [o.name for o in obs if not o.select_get()]
    cmds_nodes._EXTRA["items"] = kept
    cmds_nodes._EXTRA["sig"] = cmds_nodes._selection_signature()


def _wrap_ls(old):
    def ls(*args, **kwargs):
        typ = kwargs.get("type", kwargs.get("typ"))
        types = [typ] if isinstance(typ, str) else list(typ or [])
        if "displayLayer" not in types:
            names = [str(n) for n in _flatten(args)]
            lays = [n for n in names if is_layer_name(n)]
            if not lays or typ is not None or set(kwargs) - {"long", "l"}:
                return old(*args, **kwargs)
            rest = [n for n in names if n not in lays]
            return lays + (old(*rest, **kwargs) or [] if rest else [])
        kw = {k: v for k, v in kwargs.items() if k not in ("type", "typ")}
        others = [t for t in types if t != "displayLayer"]
        names = [str(n).rsplit("|", 1)[-1] for n in _flatten(args)]
        lays = [DEFAULT] + [c.name for c in _creation_order()]
        if kw.pop("selection", kw.pop("sl", False)):
            lays = []
        kw.pop("long", None), kw.pop("l", None)
        out = [n for n in lays if not names or n in names]
        if others:
            kw2 = dict(kwargs)
            kw2.pop("typ", None)
            kw2["type"] = others
            out += [n for n in (old(*args, **kw2) or []) if n not in out]
        return out
    return ls


def _wrap_type(old):
    def fn(*args, **kwargs):
        names = list(_flatten(args))
        if len(names) == 1 and is_layer_name(str(names[0]).split(".", 1)[0]) and "." not in str(names[0]):
            if kwargs.get("isAType", kwargs.get("isa")) is not None:
                return kwargs.get("isAType", kwargs.get("isa")) in ("displayLayer", "dependNode")
            if kwargs.get("isType", kwargs.get("i")) is not None:
                return kwargs.get("isType", kwargs.get("i")) == "displayLayer"
            return "displayLayer"
        return old(*args, **kwargs)
    return fn


def _wrap_exists(old):
    def objExists(name, **kwargs):
        text = str(name)
        if is_layer_name(text.split(".", 1)[0]):
            return "." not in text or _attr_value(layer(text.split(".", 1)[0]), text.split(".", 1)[1]) is not None
        return old(name, **kwargs)
    return objExists


def _wrap_delete(old):
    def delete(*args, **kwargs):
        names = list(_flatten(args))
        lays = [n for n in names if isinstance(n, str) and n != DEFAULT and layer(n) is not None
                and bpy.data.objects.get(n) is None]
        for n in lays:
            _dl().delete_layer(_scene(), layer(n))
        rest = [n for n in names if n not in lays]
        if lays and not rest:
            return None
        return old(*rest, **kwargs) if rest or not lays else None
    return delete


def _wrap_rename(old):
    def rename(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        if len(names) == 2 and layer(names[0]) is not None and bpy.data.objects.get(names[0]) is None:
            from .cmds_nodes import unique_node_name, _all_names
            coll = layer(names[0])
            coll.name = unique_node_name(names[1], _all_names() | {c.name for c in bpy.data.collections
                                                                   if c is not coll})
            return coll.name
        return old(*args, **kwargs)
    return rename


def _wrap_list_connections(old):
    def listConnections(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        typ = kwargs.get("type", kwargs.get("t"))
        if len(names) == 1:
            node, _dot, attr = names[0].partition(".")
            if attr in ("drawOverride", "do") and bpy.data.objects.get(node) is not None:
                coll = _dl().layer_of(bpy.data.objects[node], _scene())
                if coll is None or typ not in (None, "displayLayer"):
                    return None
                plugs = kwargs.get("plugs", kwargs.get("p", False))
                return [f"{coll.name}.drawInfo" if plugs else coll.name]
            if not attr and is_layer_name(node) and node != DEFAULT:
                if typ is not None and typ != "transform":
                    return None
                return [n for n in members(layer(node)) if bpy.data.objects.get(n) is not None] or None
        return old(*args, **kwargs)
    return listConnections


def _extend_shim():
    for name, wrap in (("getAttr", _wrap_get), ("setAttr", _wrap_set), ("ls", _wrap_ls),
                       ("nodeType", _wrap_type), ("objectType", _wrap_type), ("objExists", _wrap_exists),
                       ("delete", _wrap_delete), ("rename", _wrap_rename),
                       ("listConnections", _wrap_list_connections)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = ["createDisplayLayer", "editDisplayLayerMembers"]
