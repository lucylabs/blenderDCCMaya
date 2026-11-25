# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity coverage batch 16 (parity scenarios 2600-2761; values from Maya 2027.3):

- ``ls -noIntermediate`` (``-ni``): the listed shapes without intermediate ones (``getAttr .intermediateObject``).
- Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Selection Transform (UnpublishRootTransform): the
  selected member is no longer the asset's selection transform, nor its rootParent / rootChild anchor.
- Modify > Asset > Lock Unpublished Attributes / Unlock Unpublished Attributes (LockContainer / UnlockContainer): the
  selected assets are locked (``lockNode -q -lock``) and their members' keyable attributes that aren't published
  are locked / unlocked, as Maya's lockContainer does; ``getAttr <asset>.blackBox`` (off: the kit's assets aren't
  black boxes).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["ls", "getAttr"]
_RUNTIME = ["UnpublishRootTransform", "LockContainer", "UnlockContainer"]
__all__ = _WRAPPED + _RUNTIME + ["lockNode"]
MEL_PROCS = ()

_BASE = {}
LOCK_PROP = "allset_cov16_locked_nodes"   # scene: [asset names locked by Lock Unpublished Attributes]


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _cov14():
    from . import cmds_cov14_ops
    return cmds_cov14_ops


def _cov15():
    from . import cmds_cov15_ops
    return cmds_cov15_ops


def _sel_names():
    return [str(n) for n in (_shim.ls(selection=True) or [])]


# --- ls -noIntermediate -----------------------------------------------------------------------------------------------

def _intermediate(name):
    try:
        return bool(_shim.getAttr(f"{name}.intermediateObject"))
    except (ValueError, RuntimeError, TypeError, AttributeError):
        return False


def ls(*args, **kwargs):
    """``ls``; also -noIntermediate (-ni): intermediate shapes left out."""
    kw = dict(kwargs)
    ni = bool(kw.pop("noIntermediate", False)) | bool(kw.pop("ni", False))
    result = _BASE["ls"](*args, **kw)
    if not ni or not result:
        return result
    return [n for n in result if not _intermediate(str(n).split(".", 1)[0])]


def getAttr(*args, **kwargs):
    """``getAttr <asset>.blackBox`` (``.bbx``): False; everything else as before."""
    if len(args) == 1 and isinstance(args[0], str) and "." in args[0] and not kwargs:
        node, attr = args[0].split(".", 1)
        if attr in ("blackBox", "bbx") and node in _cov14()._containers():
            return False
    return _BASE["getAttr"](*args, **kwargs)


# --- assets: Unpublish Selection Transform, Lock / Unlock Unpublished Attributes -------------------------------------

def UnpublishRootTransform(*args, **kwargs):
    """Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Selection Transform: the selected member is no
    longer its asset's selection transform (nor the rootParent / rootChild anchor)."""
    _runtime("UnpublishRootTransform", args, kwargs)
    cov15 = _cov15()
    for asset, node in cov15._selected_members("UnpublishRootTransform"):
        rec = cov15._publish_rec(asset)
        if rec.get("root") == node:
            cov15._set_publish(asset, "root", "")
        for key, label in (("parents", "rootParent"), ("children", "rootChild")):
            pairs = [list(p) for p in cov15._publish_rec(asset).get(key, ()) if not (p[0] == label and p[1] == node)]
            cov15._set_publish(asset, key, pairs)
    return None


def _locked():
    import bpy
    return list(bpy.context.scene.get(LOCK_PROP, ()))


def _set_locked(names):
    import bpy
    bpy.context.scene[LOCK_PROP] = sorted(set(names))


def _published_plugs(asset):
    try:
        bound = _shim.container(asset, query=True, bindAttr=True) or []
    except (ValueError, RuntimeError, TypeError):
        bound = []
    return {str(p) for p in bound[0::2]}


def _lock_assets(cmd, lock):
    _assets = _cov14()._containers()
    assets = [n for n in _sel_names() if n in _assets]
    if not assets:
        raise RuntimeError(f"{cmd}: No containers selected.")
    names = set(_locked())
    for asset in assets:
        published = _published_plugs(asset)
        for m in sorted(_cov14()._members(asset)):
            for attr in _shim.listAttr(m, keyable=True) or []:
                plug = f"{m}.{attr}"
                if plug in published:
                    continue
                try:
                    _shim.setAttr(plug, lock=lock)
                except (ValueError, RuntimeError, TypeError):
                    pass
        if lock:
            names.add(asset)
        else:
            names.discard(asset)
    _set_locked(names)
    return None


def LockContainer(*args, **kwargs):
    """Modify > Asset > Lock Unpublished Attributes: the selected assets locked, their members' unpublished keyable
    attributes locked."""
    _runtime("LockContainer", args, kwargs)
    return _lock_assets("LockContainer", True)


def UnlockContainer(*args, **kwargs):
    """Modify > Asset > Unlock Unpublished Attributes: the selected assets unlocked, their members' unpublished
    keyable attributes unlocked."""
    _runtime("UnlockContainer", args, kwargs)
    return _lock_assets("UnlockContainer", False)


def lockNode(*args, **kwargs):
    """``lockNode`` of assets: -q -lock ([bool] per node), -lock on / off (the default: on). Other nodes report
    unlocked; locking them is not supported."""
    f = _Flags("lockNode", kwargs)
    query = f.get("query", "q", False)
    lock = f.get("lock", "l", True)
    f.done()
    names = [str(a) for a in _flatten(args)] or _sel_names()
    locked = set(_locked())
    if query:
        return [n in locked for n in names]
    assets = _cov14()._containers()
    for n in names:
        if n not in assets:
            raise RuntimeError(f"lockNode: locking {n} is not supported (assets only)")
    _set_locked(locked | set(names) if lock else locked - set(names))
    return None
