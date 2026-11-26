# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, flags the Maya ASCII history replay (mel/ma_build) and scripts use (values from Maya 2027.3):

- ``polyExtrudeFacet -localScaleX / -lsx`` (and Y, Z) and ``-localTranslate / -lt`` (x y z): the single
  components of ``-localScale`` / ``-localTranslateX..Z``.
- ``move -localSpace / -ls`` on objects: the values are the object's own translate channels (its parent's space):
  ``-r`` adds them, absolute sets them (mayapy: a cube under a group turned 45 in Y, itself turned 30 in Z, moved
  ``-r -ls 1 0 0`` from the origin gets translate 1 0 0; ``-ls 2 3 4`` gets 2 3 4). Components keep the kit's own
  ``-ls`` handling.

Loaded by cmds_shim.py (``__all__`` are the commands it wraps; ``_extend_shim`` keeps the versions registered
before)."""

from . import cmds_shim as _shim

_WRAPPED = ["polyExtrudeFacet", "move"]
__all__ = list(_WRAPPED)
MEL_PROCS = ()
_BASE = {}


def _extend_shim():
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _pop(kw, *names):
    out = None
    for n in names:
        if n in kw:
            out = kw.pop(n)
    return out


def polyExtrudeFacet(*args, **kwargs):
    """``polyExtrudeFacet``; also -localScaleX / Y / Z (-lsx ...) and -localTranslate (-lt)."""
    kw = dict(kwargs)
    parts = [_pop(kw, "localScaleX", "lsx"), _pop(kw, "localScaleY", "lsy"), _pop(kw, "localScaleZ", "lsz")]
    if any(p is not None for p in parts):
        base = _pop(kw, "localScale", "ls") or (1.0, 1.0, 1.0)
        kw["localScale"] = tuple(float(p) if p is not None else float(b) for p, b in zip(parts, base))
    lt = _pop(kw, "localTranslate", "lt")
    if lt is not None:
        for v, name in zip(lt, ("localTranslateX", "localTranslateY", "localTranslateZ")):
            kw.setdefault(name, float(v))
    return _BASE["polyExtrudeFacet"](*args, **kw)


def move(*args, **kwargs):
    """``move``; also -localSpace (-ls) on objects: the translate channels themselves."""
    kw = dict(kwargs)
    ls = any(kw.get(k) for k in ("localSpace", "ls"))
    if not ls:
        return _BASE["move"](*args, **kwargs)
    try:
        values, names = _shim._split_values(args)
    except ValueError:
        return _BASE["move"](*args, **kwargs)
    names = [n for n in names if n is not None]
    if not names:
        names = [o.name for o in _shim._selection()]
    if any("." in str(n) for n in names):
        return _BASE["move"](*args, **kwargs)        # components: the kit's own -ls
    rel = any(kw.get(k) for k in ("relative", "r"))
    axes = [a for a, keys in (("x", ("x", "moveX")), ("y", ("y", "moveY")), ("z", ("z", "moveZ")))
            if any(kw.get(k) for k in keys)]
    vals = list(values) + [0.0] * (3 - len(values))
    for ob in _shim._objects(names):
        cur = list(_shim.getAttr(f"{ob.name}.translate")[0])
        for i, a in enumerate("xyz"):
            if axes and a not in axes:
                continue
            cur[i] = cur[i] + float(vals[i]) if rel else float(vals[i])
        _shim.setAttr(f"{ob.name}.translate", *cur)
    return None
