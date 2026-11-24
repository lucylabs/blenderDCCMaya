# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: light linking (``lightlink``) and legacy render layers (``createRenderLayer``,
``editRenderLayerMembers``, ``editRenderLayerGlobals``).

- lightlink = Blender light linking with Maya's rules (``operators/light_links.py``): -make / -break of -light and
  -object (-shadow for shadow links), -query -light (objects it lights) or -object (lights on it); queries list
  transforms (-transforms, default on) and shapes (-shapes); light-linking sets aren't listed.
- A legacy render layer = a Blender View Layer of the same name; ``defaultRenderLayer`` = the scene's first View
  Layer (Maya's master layer: every object). Members are kept in the scene (``LAYERS``, object names); objects that
  aren't members are hidden in that View Layer's viewport (Blender has no per-View-Layer object render switch).
- editRenderLayerGlobals -currentRenderLayer: Maya 2027 runs in Render Setup mode by default, where a legacy layer
  can't be made current (Maya warns and stays on defaultRenderLayer); the kit does the same unless Maya's legacy
  mode is on (``LEGACY`` scene property, Preferences > Rendering > Preferred Render Setup system).
Registered into cmds_shim by ``_extend_shim``.
"""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

DEFAULT = "defaultRenderLayer"
LAYERS = "allset_render_layers"         # Scene: {layer name: [member object names]}
LEGACY = "allset_legacy_render_layers"  # Scene: True = Maya's legacy render layer mode (layers can be current)
NODE_TYPE = "renderLayer"


def _scene():
    return bpy.context.scene


def _ll():
    from ..operators import light_links
    return light_links


# --- lightlink -------------------------------------------------------------------------------------------------------

def _names(obs, transforms, shapes):
    out = []
    for o in obs:
        if transforms:
            out.append(o.name)
        if shapes:
            sh = _shim.shape_of(o)
            if sh:
                out.append(sh)
    return out


def lightlink(*args, **kwargs):
    f = _Flags("lightlink", kwargs)
    query = f.get("query", "q", False)
    make = f.get("make", "m", False)
    brk = f.get("b", "break", False)
    light = f.get("light", "l")
    obj = f.get("object", "o")
    shadow = bool(f.get("shadow", "sh", False))
    shapes = f.get("shapes", "shp", True)
    transforms = f.get("transforms", "t", True)
    sets = f.get("sets", "set", True)
    f.get("hierarchy", "h", True)
    f.get("useActiveLights", "ual", False)
    f.get("useActiveObjects", "uao", False)
    f.done()
    ll = _ll()
    ctx = bpy.context
    if query:
        if light is not None:
            L = _shim._object(light)
            out = _names([o for o in ll.geometry(ctx) if ll.is_linked(L, o, shadow)], transforms, shapes)
            if sets:      # Maya links every light to the default shading sets (Maya 2027.3, parity 1678)
                out += ["initialParticleSE", "initialShadingGroup"]
            return out or None
        if obj is None:
            raise RuntimeError("lightlink -query needs -light or -object")
        ob = _shim._object(obj)
        return _names([L for L in ll.lights(ctx) if ll.is_linked(L, ob, shadow)], transforms, shapes) or None
    if make == brk:
        raise RuntimeError("lightlink: use -make or -break")
    lights = [_shim._object(n) for n in _flatten([light])] if light is not None else \
        [o for o in _shim._selection() if o.type == 'LIGHT']
    objs = [_shim._object(n) for n in _flatten([obj])] if obj is not None else \
        [o for o in _shim._selection() if o.type != 'LIGHT']
    lights = [L.parent if L.type != 'LIGHT' and L.parent is not None else L for L in lights]
    for L in lights:
        if L.type != 'LIGHT':
            raise RuntimeError(f"lightlink: {L.name} is not a light")
        for o in objs:
            if o.type == 'LIGHT':
                continue
            ll.link(L, o, make=bool(make), shadow=shadow)
    return None


# --- legacy render layers --------------------------------------------------------------------------------------------

def _layers(scene=None):
    scene = scene or _scene()
    return {k: list(v) for k, v in (scene.get(LAYERS) or {}).items()}


def _store(layers, scene=None):
    (scene or _scene())[LAYERS] = layers


def _view_layer(name):
    scene = _scene()
    if name == DEFAULT:
        return scene.view_layers[0]
    return scene.view_layers.get(name)


def layer_names():
    return [DEFAULT] + [n for n in _layers() if _view_layer(n) is not None]


def is_layer(name):
    name = str(name).rsplit("|", 1)[-1]
    return name == DEFAULT or (name in _layers() and _view_layer(name) is not None)


def _members(name):
    if name == DEFAULT:
        return [o.name for o in _scene().objects if o.parent is None and not _shim.internal(o)]
    return [n for n in _layers().get(name, []) if bpy.data.objects.get(n) is not None]


def _sync(name):
    """Hide the non-members in the layer's View Layer viewport."""
    vl = _view_layer(name)
    if vl is None or name == DEFAULT:
        return
    keep = set()
    for n in _members(name):
        ob = bpy.data.objects.get(n)
        keep.add(ob)
        keep.update(ob.children_recursive)
    for ob in _scene().objects:
        try:
            ob.hide_set(ob not in keep, view_layer=vl)
        except RuntimeError:
            pass


def _member_objects(args, recurse):
    obs = [_shim._object(n) for n in _flatten(args)]
    out = []
    for ob in obs:
        out.append(ob)
        if recurse:
            out += list(ob.children_recursive)
    return out


def createRenderLayer(*args, **kwargs):
    """A legacy render layer (a View Layer) holding the named (or selected) objects; returns its name."""
    f = _Flags("createRenderLayer", kwargs)
    name = f.get("name", "n")
    nr = f.get("noRecurse", "nr", False)
    empty = f.get("empty", "e", False)
    current = f.get("makeCurrent", "mc", False)
    g = f.get("g", "global", False)
    f.get("number", "num")
    f.done()
    from .cmds_nodes import unique_node_name, _all_names
    scene = _scene()
    taken = _all_names() | set(layer_names()) | {v.name for v in scene.view_layers}
    node = unique_node_name(str(name) if name else "layer1", taken)
    vl = scene.view_layers.new(node)
    node = vl.name
    if g:
        obs = [o for o in scene.objects if o.parent is None]
    elif empty:
        obs = []
    else:
        obs = _member_objects(args, not nr) if args else list(_shim._selection())
    layers = _layers()
    layers[node] = [o.name for o in obs]
    _store(layers)
    _sync(node)
    if current:
        editRenderLayerGlobals(currentRenderLayer=node)
    return node


def editRenderLayerMembers(layer, *args, **kwargs):
    f = _Flags("editRenderLayerMembers", kwargs)
    query = f.get("query", "q", False)
    remove = f.get("remove", "r", False)
    nr = f.get("noRecurse", "nr", False)
    full = f.get("fullNames", "fn", False)
    f.done()
    name = str(layer)
    if not is_layer(name):
        raise ValueError(f"No render layer named '{name}'")
    if query:
        names = _members(name)
        if full:
            names = [_shim._long_name(bpy.data.objects[n]) for n in names]
        return names or None
    if name == DEFAULT:
        raise RuntimeError("editRenderLayerMembers: defaultRenderLayer holds every object")
    layers = _layers()
    cur = layers.get(name, [])
    obs = _member_objects(args, not nr) if args else list(_shim._selection())
    for ob in obs:
        if remove:
            if ob.name in cur:
                cur.remove(ob.name)
        elif ob.name not in cur:
            cur.append(ob.name)
    layers[name] = cur
    _store(layers)
    _sync(name)
    return len(obs)


def _current_name():
    win = bpy.context.window
    vl = win.view_layer if win is not None else bpy.context.view_layer
    if vl == _scene().view_layers[0]:
        return DEFAULT
    return vl.name if vl.name in _layers() else DEFAULT


def editRenderLayerGlobals(*args, **kwargs):
    f = _Flags("editRenderLayerGlobals", kwargs)
    query = f.get("query", "q", False)
    crl = f.get("currentRenderLayer", "crl")
    f.get("enableAutoAdjustments", "eaa")
    f.get("useCurrent", "uc")
    f.done()
    if query:
        if crl:
            return _current_name()
        raise TypeError("editRenderLayerGlobals -query needs -currentRenderLayer")
    if crl is not None:
        name = str(crl)
        if not is_layer(name):
            raise ValueError(f"No render layer named '{name}'")
        if name != DEFAULT and not _scene().get(LEGACY, False):
            print("# Warning: Legacy render layers can't be made current in Render Setup mode "
                  f"('{name}'); the current layer stays {DEFAULT}.")
            return None
        win = bpy.context.window
        if win is not None:
            win.view_layer = _view_layer(name)
    return None


def _delete_layer(name):
    vl = _view_layer(name)
    scene = _scene()
    if vl is not None and len(scene.view_layers) > 1:
        win = bpy.context.window
        if win is not None and win.view_layer == vl:
            win.view_layer = scene.view_layers[0]
        scene.view_layers.remove(vl)
    layers = _layers()
    layers.pop(name, None)
    _store(layers)


# --- wrappers on the shim's commands ---------------------------------------------------------------------------------

def _types(kwargs):
    typ = kwargs.get("type", kwargs.get("typ"))
    return [typ] if isinstance(typ, str) else list(typ or [])


def _is_node(text):
    text = str(text)
    return "." not in text and bpy.data.objects.get(text.rsplit("|", 1)[-1]) is None and is_layer(text)


def _wrap_ls(old):
    def ls(*args, **kwargs):
        types = _types(kwargs)
        names = [str(n) for n in _flatten(args)]
        if NODE_TYPE in types:
            if kwargs.get("selection", kwargs.get("sl")):
                return []
            out = [n for n in layer_names() if not names or n in names]
            others = [t for t in types if t != NODE_TYPE]
            if others:
                kw = {k: v for k, v in kwargs.items() if k not in ("type", "typ")}
                kw["type"] = others
                out += [n for n in (old(*args, **kw) or []) if n not in out]
            return out
        return old(*args, **kwargs)
    return ls


def _wrap_type(old):
    def fn(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        if len(names) == 1 and _is_node(names[0]):
            isa = kwargs.get("isAType", kwargs.get("isa"))
            if isa is not None:
                return isa in (NODE_TYPE, "dependNode")
            i = kwargs.get("isType", kwargs.get("i"))
            if i is not None:
                return i == NODE_TYPE
            return NODE_TYPE
        return old(*args, **kwargs)
    return fn


def _wrap_exists(old):
    def objExists(name, **kwargs):
        if _is_node(name):
            return True
        return old(name, **kwargs)
    return objExists


def _wrap_delete(old):
    def delete(*args, **kwargs):
        names = list(_flatten(args))
        lays = [n for n in names if isinstance(n, str) and _is_node(n) and n != DEFAULT]
        for n in lays:
            _delete_layer(n)
        rest = [n for n in names if n not in lays]
        if lays and not rest:
            return None
        return old(*rest, **kwargs)
    return delete


def _extend_shim():
    for name, wrap in (("ls", _wrap_ls), ("nodeType", _wrap_type), ("objectType", _wrap_type),
                       ("objExists", _wrap_exists), ("delete", _wrap_delete)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = ["lightlink", "createRenderLayer", "editRenderLayerMembers", "editRenderLayerGlobals"]
