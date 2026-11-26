# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya option windows of the uirest lane d (parity/ui, GUI Maya 2027.3 recordings); same spec as
operators/option_windows_spec.py.

Visualize > Create Turntable ❒: Maya's "Animation Turntable Options" (Number of Frames 24, Direction Clockwise /
Counterclockwise; Clockwise, the default, keys the group's Rotate Y 0 -> +360, checked in GUI Maya 2027.3) run
``allset.create_turntable`` (operators/turntable.py) with the window's values; the plain menu click uses the saved
values like Maya's AnimationTurntable (option variables animTurntableFrames / animTurntableDirection).
"""

import bpy

from .option_windows_spec import F, Window

_DIRECTION = {"Clockwise": 'CLOCKWISE', "Counterclockwise": 'COUNTERCLOCKWISE'}


def _run_turntable(context, v):
    return bpy.ops.allset.create_turntable('EXEC_DEFAULT', frames=max(int(v["frames"]), 2),
                                           direction=_DIRECTION.get(v["direction"], 'CLOCKWISE'))


WINDOWS = [
    Window("turntable", "Animation Turntable Options", "Turntable", ("allset.create_turntable", {}), [
        F("frames", "Number of Frames", "int", 24, lo=2, hi=1000),
        F("direction", "Direction", "enum", "Clockwise", items=["Clockwise", "Counterclockwise"]),
    ], _run_turntable, paths=("Visualize/Create Turntable...",)),
]
