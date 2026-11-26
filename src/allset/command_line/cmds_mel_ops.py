# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, MEL / Maya ASCII lane (``mel/``): ``file`` reads and writes real Maya ASCII.

- ``file -open x.ma`` / ``file -import x.ma``: the kit's .ma reader (``mel/ma_io``) when there is no kit scene
  ``x.blend`` beside it (the kit keeps its own scenes as .blend under the Maya name, ``cmds_file.blend_path``; a
  reference still loads that .blend);
- ``file -save`` of a scene renamed to .ma, ``file -exportAll / -exportSelected x.ma``: the .blend as before, and
  the Maya ASCII file Maya opens (``mel/ma_writer``);
- a .mb (Maya Binary) is a closed format: reading one raises with how to convert it in Maya.

``MA_PATH_HOOK`` (None or a function path -> path) moves where the .ma is written (the parity harness keeps the
kit's files apart from Maya's).
"""

import os

from . import cmds_shim as _shim
from .cmds_shim import _flatten

_WRAPPED = ["file"]
__all__ = list(_WRAPPED)
MEL_PROCS = ()
_BASE = {}
_STATE = {"ma_name": ""}       # the .ma name of the last ``file -rename``
MA_PATH_HOOK = None


def _extend_shim():
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _kw(kw, *names):
    for n in names:
        if n in kw:
            return kw[n]
    return None


def _is_ma(path):
    return str(path).lower().endswith((".ma", ".mb"))


def _blend_twin(path):
    from .cmds_file import blend_path
    return blend_path(path)


def _ma_target(path):
    return MA_PATH_HOOK(path) if MA_PATH_HOOK is not None else path


def _write_ma(path, selection=False):
    from ..mel import ma_io
    target = _ma_target(str(path))
    if target.lower().endswith(".mb"):
        return
    ma_io.export_ma(target, selection=selection)


def file(*args, **kwargs):  # noqa: A001 - Maya's command name
    """``file``; Maya ASCII (.ma) open / import / save / export (see the module docstring)."""
    names = [str(a) for a in _flatten(args)]
    q = _kw(kwargs, "query", "q")
    if not q and names and _is_ma(names[0]):
        name = names[0]
        reading = _kw(kwargs, "open", "o") or _kw(kwargs, "import", "i")
        if reading and not _kw(kwargs, "reference", "r") and not os.path.isfile(_blend_twin(name)):
            from ..mel import ma_io
            if name.lower().endswith(".mb"):
                raise RuntimeError(ma_io.MB_MESSAGE)
            if not os.path.isfile(name):
                raise RuntimeError(f"File not found: {name}")
            if _kw(kwargs, "open", "o"):
                import bpy
                if bpy.data.is_dirty and not _kw(kwargs, "force", "f"):
                    raise RuntimeError("Unsaved changes. Save the scene first, or use force=True.")
                ma_io.open_ma(name)
                _shim.select(clear=True)
                _STATE["ma_name"] = name.replace("\\", "/")
                return name.replace("\\", "/")
            ma_io.import_ma(name)
            return name.replace("\\", "/")
    rename = _kw(kwargs, "rename", "rn")
    out = _BASE["file"](*args, **kwargs)
    if q:
        return out
    if rename is not None:
        _STATE["ma_name"] = str(rename) if _is_ma(rename) else ""
    elif _kw(kwargs, "save", "s") and _STATE["ma_name"].lower().endswith(".ma"):
        _write_ma(_STATE["ma_name"])
    elif names and names[0].lower().endswith(".ma") and (_kw(kwargs, "exportAll", "ea")
                                                          or _kw(kwargs, "exportSelected", "es")):
        _write_ma(names[0], selection=bool(_kw(kwargs, "exportSelected", "es")))
    elif _kw(kwargs, "new"):
        _STATE["ma_name"] = ""
    return out
