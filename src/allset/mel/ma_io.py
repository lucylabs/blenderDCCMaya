# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya ASCII in and out: File > Open / Import of a .ma (``ma_file`` + ``ma_build``), File > Save / Export of a .ma
(``ma_writer``). A .mb (Maya Binary) is a closed format: open it in Maya and save it as .ma (``file -type
"mayaAscii"``) first."""

import os

from . import ma_file, ma_build

MB_MESSAGE = ("Maya Binary (.mb) is a closed format the kit can't read: open it in Maya and save it as Maya ASCII "
              "(File > Save Scene As, type mayaAscii), then open the .ma")


def import_ma(path, cmds=None, report=None):
    """Read ``path`` into the current scene; returns the builder (``made``: Maya node -> kit object, ``skipped``)."""
    if path.lower().endswith(".mb"):
        raise RuntimeError(MB_MESSAGE)
    if not os.path.isfile(path):
        raise RuntimeError(f"File not found: {path}")
    scene = ma_file.read(path)
    return ma_build.build(scene, cmds, report)


def open_ma(path, cmds=None, report=None):
    """File > Open of a .ma: a new scene, then the file's contents."""
    if cmds is None:
        from ..command_line import cmds_shim as cmds
    if path.lower().endswith(".mb"):
        raise RuntimeError(MB_MESSAGE)
    if not os.path.isfile(path):
        raise RuntimeError(f"File not found: {path}")
    cmds.file(new=True, force=True)
    return import_ma(path, cmds, report)


def export_ma(path, selection=False, cmds=None):
    """Write the scene (or the selected objects with their children) as Maya ASCII."""
    from . import ma_writer
    if path.lower().endswith(".mb"):
        raise RuntimeError("The kit writes Maya ASCII only: save as .ma (Maya opens it and can save it as .mb)")
    return ma_writer.write(path, selection=selection, cmds=cmds)
