# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Mesh > Smooth Proxy as Maya builds it (operators/smooth_proxy.py; values from Maya 2027.3,
parity 1950, 1951, 2632).

- ``SmoothProxy`` (``performSmoothProxy 0``, Mesh > Smooth Proxy > Subdiv Proxy) on the first selected mesh (Maya
  makes one proxy even with several picked): the ``<obj>SmoothProxyGroup`` group, the smoothed ``<obj>N`` mesh
  (``polySmoothProxyN``) and the cage's transparent ``lambertN``; the cage and the smooth mesh end up selected.
- ``ToggleProxyDisplay`` / ``BothProxySubdivDisplay`` (``smoothingDisplayToggle 1|0``) on a proxy side: Maya's shape
  visibility; other meshes go on to the earlier commands (a Subsurf proxy of an older kit file).
- ``UnmirrorSmoothProxy`` (``performUnmirrorSmoothProxy 0``, Remove Subdiv Proxy Mirror).
- ``ls -type polySmoothProxy`` / ``nodeType`` know the smooth meshes' polySmoothProxyN nodes.
- ``getAttr`` / ``setAttr <meshShape>.visibility``: the shape's own visibility (the view-layer eye), not the
  transform's Visibility channel. Blender can't select an eye-hidden object: a picked proxy side whose shape is
  hidden stays selected as the kit's extra selection (``ls -sl`` lists it, like Maya's selected transform).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten

_WRAPPED = ["ToggleProxyDisplay", "BothProxySubdivDisplay", "getAttr", "setAttr", "select", "ls", "nodeType"]
_RUNTIME = ["SmoothProxy", "UnmirrorSmoothProxy"]
_PROCS = ["performSmoothProxy", "performUnmirrorSmoothProxy", "smoothingDisplayToggle"]
__all__ = _WRAPPED + _RUNTIME + _PROCS
MEL_PROCS = tuple(_PROCS)

_BASE = {}
MSG_NO_MESH = "Select a polygon object."


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name, None))


def _sp():
    from ..operators import smooth_proxy
    return smooth_proxy


def _no_args(cmd, args, kwargs):
    if kwargs or list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments")


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _hidden_picked():
    """Proxy sides with a hidden shape that the kit keeps as selected (Blender can't select them)."""
    from . import cmds_nodes
    out = []
    for n in cmds_nodes.extra_selection():
        ob = bpy.data.objects.get(n)
        if ob is not None and ob.type == 'MESH' and not _sp().shape_visible(ob):
            out.append(ob)
    return out


def _keep_picked(obs):
    """Keep ``obs`` (shape hidden) selected beside Blender's selection."""
    from . import cmds_nodes
    names = [o.name for o in obs]
    kept = [n for n in cmds_nodes.extra_selection() if n not in names]
    cmds_nodes._EXTRA["items"] = kept + names
    cmds_nodes._EXTRA["sig"] = cmds_nodes._selection_signature()
    cmds_nodes._EXTRA["order"] = None


def _meshes():
    obs = [o for o in _shim._selection() if o.type == 'MESH']
    return obs + [o for o in _hidden_picked() if o not in obs]


def select(*args, **kwargs):
    """``select``; a proxy side whose shape is hidden stays picked (see the module notes)."""
    res = _BASE["select"](*args, **kwargs)
    names = [str(n) for n in _flatten(args)]
    if not names or any(k in kwargs for k in ("deselect", "d", "toggle", "tgl", "clear", "cl")):
        return res
    hidden = []
    for n in names:
        ob = bpy.data.objects.get(n.rsplit("|", 1)[-1])
        if ob is not None and ob.type == 'MESH' and not _sp().shape_visible(ob) and not ob.select_get():
            hidden.append(ob)
    if hidden:
        _keep_picked(hidden)
    return res


def SmoothProxy(*args, **kwargs):
    """Mesh > Smooth Proxy > Subdiv Proxy (default options): see the module notes."""
    _no_args("SmoothProxy", args, kwargs)
    _object_mode()
    obs = _meshes()
    if not obs:
        raise RuntimeError(MSG_NO_MESH)
    _sp().create(bpy.context, obs[0])       # Maya: the first picked mesh only (parity 2929)
    bpy.context.view_layer.update()
    return None


def performSmoothProxy(*args):
    return SmoothProxy()


def UnmirrorSmoothProxy(*args, **kwargs):
    """Mesh > Smooth Proxy > Remove Subdiv Proxy Mirror on the selected proxy sides."""
    _no_args("UnmirrorSmoothProxy", args, kwargs)
    _object_mode()
    cages = [c for c in (_sp().unmirror(bpy.context, ob) for ob in _meshes()) if c is not None]
    if cages:
        _shim._select_only(cages)
    bpy.context.view_layer.update()
    return None


def performUnmirrorSmoothProxy(*args):
    return UnmirrorSmoothProxy()


def _display(cmd, both, args, kwargs):
    sp = _sp()
    obs = _meshes()
    mine = [o for o in obs if sp.pair(o) is not None]
    if not mine and _BASE.get(cmd) is not None:
        return _BASE[cmd](*args, **kwargs)
    _no_args(cmd, args, kwargs)
    _object_mode()
    for ob in mine:
        sp.show_both(ob) if both else sp.toggle(ob)
    bpy.context.view_layer.update()
    # Maya: the picked transforms stay selected, whether their shapes show or not
    shown = [o for o in mine if sp.shape_visible(o)]
    for o in shown:
        try:
            o.select_set(True)
        except RuntimeError:
            pass
    from . import cmds_nodes
    cmds_nodes._EXTRA["items"] = [n for n in cmds_nodes.extra_selection() if n not in {o.name for o in shown}]
    cmds_nodes._EXTRA["sig"] = cmds_nodes._selection_signature()
    hidden = [o for o in mine if not sp.shape_visible(o)]
    if hidden:
        _keep_picked(hidden)
    return None


def ToggleProxyDisplay(*args, **kwargs):
    """Mesh > Smooth Proxy > Toggle Proxy Display (smoothingDisplayToggle 1)."""
    return _display("ToggleProxyDisplay", False, args, kwargs)


def BothProxySubdivDisplay(*args, **kwargs):
    """Mesh > Smooth Proxy > Both Proxy and Subdiv Display (smoothingDisplayToggle 0)."""
    return _display("BothProxySubdivDisplay", True, args, kwargs)


def smoothingDisplayToggle(*args):
    flag = str(args[0]).strip() if args else "1"
    return ToggleProxyDisplay() if flag == "1" else BothProxySubdivDisplay()


# --- shape visibility ----------------------------------------------------------------------------------------------

def _shape_object(text):
    """The mesh object whose shape is named ``text`` (``boxShape``), when the name is the shape's, not the object's."""
    node = str(text).rsplit("|", 1)[-1]
    if bpy.data.objects.get(node) is not None:
        return None
    for ob in bpy.data.objects:
        if ob.type == 'MESH' and ob.data is not None and ob.data.name == node:
            return ob
    return None


def _shape_vis_plug(attr):
    text = str(attr)
    if "." not in text:
        return None
    node, name = text.rsplit(".", 1)
    if name not in ("visibility", "v"):
        return None
    return _shape_object(node)


def getAttr(attr, *args, **kwargs):
    ob = _shape_vis_plug(attr) if not args and "time" not in kwargs and "t" not in kwargs else None
    if ob is not None:
        return _sp().shape_visible(ob)
    return _BASE["getAttr"](attr, *args, **kwargs)


def setAttr(attr, *args, **kwargs):
    ob = _shape_vis_plug(attr)
    if ob is not None and len(args) == 1 and not kwargs:
        _sp().set_shape_visible(ob, bool(args[0]))
        return None
    return _BASE["setAttr"](attr, *args, **kwargs)


# --- polySmoothProxy nodes -------------------------------------------------------------------------------------------

NODE_TYPE = "polySmoothProxy"


def _proxy_nodes():
    sp = _sp()
    return sorted(str(o[sp.NODE]) for o in bpy.data.objects if sp.NODE in o and sp.cage_of(o) is not None)


def ls(*args, **kwargs):
    typ = kwargs.get("type", kwargs.get("typ"))
    types = [str(t) for t in _flatten([typ])] if typ is not None else []
    if NODE_TYPE not in types:
        return _BASE["ls"](*args, **kwargs)
    nodes = _proxy_nodes()
    names = [str(n) for n in _flatten(args)]
    if names:
        nodes = [n for n in nodes if n in names]
    others = [t for t in types if t != NODE_TYPE]
    res = []
    if others:
        kw = dict(kwargs)
        kw.pop("typ", None)
        kw["type"] = others
        res = list(_BASE["ls"](*args, **kw) or [])
    return res + [n for n in nodes if n not in res]


def nodeType(*args, **kwargs):
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and names[0].split(".")[0] in _proxy_nodes():
        return NODE_TYPE
    return _BASE["nodeType"](*args, **kwargs)
