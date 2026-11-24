# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 7 (algorithm probes): the Sweep Mesh node.

- ``nodeType`` / ``objExists`` know a live Sweep Mesh node (``sweepMeshCreator1``, a Geometry Nodes modifier made by
  operators/sweep_mesh.py): Create > Sweep Mesh leaves it as the selection, like Maya.
- ``ls -type sweepMeshCreator`` lists them.

Loaded by cmds_shim.py (``__all__`` are the commands it wraps, ``_extend_shim`` keeps them as registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten

__all__ = ["nodeType", "objExists", "ls"]

_BASE = {}
NODE_TYPE = "sweepMeshCreator"


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in __all__:
        _BASE.setdefault(name, getattr(_shim, name))


def _sweeps():
    from ..operators import sweep_mesh
    return [md.name for ob in bpy.context.scene.objects for md in sweep_mesh.sweeps(ob)]


def _is_sweep(name):
    return isinstance(name, str) and name.rsplit("|", 1)[-1] in _sweeps()


def nodeType(*args, **kwargs):
    """``nodeType``; also a Sweep Mesh node (sweepMeshCreator)."""
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs and _is_sweep(names[0]):
        return NODE_TYPE
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    """``objExists``; also a Sweep Mesh node."""
    if not kwargs and _is_sweep(name):
        return True
    return _BASE["objExists"](name, **kwargs)


def ls(*args, **kwargs):
    """``ls``; ``-type sweepMeshCreator`` (no names) lists the Sweep Mesh nodes."""
    typ = kwargs.get("type", kwargs.get("typ"))
    if typ == NODE_TYPE and not list(_flatten(args)) and set(kwargs) <= {"type", "typ"}:
        return _sweeps()
    return _BASE["ls"](*args, **kwargs)
