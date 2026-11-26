# SPDX-License-Identifier: GPL-3.0-or-later
"""What ``import maya`` / ``import maya.cmds`` / ``from maya import cmds`` import in a Command Line, Script Editor or
shelf entry (``maya.mel`` too): ``runner.prepare`` rewrites those lines to import this module by its package path (no import hook)."""

from . import cmds_shim
from ..mel import maya_mel as mel     # noqa: F401 - maya.mel (the kit's MEL interpreter)

cmds = cmds_shim
