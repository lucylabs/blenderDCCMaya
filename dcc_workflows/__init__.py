# SPDX-License-Identifier: GPL-3.0-or-later
"""DCC Workflows: switch Blender between its own workflow and Maya-style / Nuke-style modes."""

from . import prefs, modes
from .maya import register as maya_register, unregister as maya_unregister


def register():
    prefs.register()
    maya_register()
    modes.register()


def unregister():
    modes.unregister()
    maya_unregister()
    prefs.unregister()
