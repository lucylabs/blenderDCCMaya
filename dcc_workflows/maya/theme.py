# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya-mode theme: vertical axis (Blender Z) green, depth axis (Blender Y) blue, and
neutral mid greys. Colour values are our own (axis colours are Blender's factory axis
colours, swapped).

The user's colours are backed up to a JSON file in the extension's user folder.
Rules that keep the backup honest even when Blender saves preferences while Maya mode is on:
- apply() writes absolute values (never "swap what is there"), so applying twice is harmless.
- The backup is created only if none exists, so it is never overwritten with Maya colours.
- restore(forget=False) puts the user's colours back in memory but keeps the backup file;
  only an explicit switch back to Blender mode (forget=True) deletes it."""

import json
import os

import bpy

BACKUP_NAME = "theme_backup.json"

# Mid-grey look with our own values.
GREYS = {
    "view_3d.space.gradients.background_type": 'LINEAR',
    "view_3d.space.gradients.high_gradient": (0.43, 0.45, 0.47),
    "view_3d.space.gradients.gradient": (0.22, 0.23, 0.24),
    "view_3d.grid": (0.30, 0.30, 0.30, 1.0),
    "view_3d.space.panelcolors.back": (0.27, 0.27, 0.27, 0.96),
    "properties.space.back": (0.27, 0.27, 0.27),
}
AXIS = {
    "user_interface.axis_y": (0.156863, 0.564706, 1.0),   # Blender Y = Maya Z (depth): blue
    "user_interface.axis_z": (0.545098, 0.862745, 0.0),   # Blender Z = Maya Y (up): green
}
MAYA_VALUES = {**GREYS, **AXIS}


def _resolve(theme, path):
    *parents, attr = path.split(".")
    obj = theme
    for p in parents:
        obj = getattr(obj, p)
    return obj, attr


def _read(theme, path):
    obj, attr = _resolve(theme, path)
    v = getattr(obj, attr)
    return v if isinstance(v, str) else tuple(v)


def _write(theme, path, value):
    obj, attr = _resolve(theme, path)
    setattr(obj, attr, value)


def _backup_path():
    d = bpy.utils.extension_path_user(__package__.rpartition(".")[0], create=True)
    return os.path.join(d, BACKUP_NAME)


def is_applied():
    return os.path.exists(_backup_path())


def apply():
    theme = bpy.context.preferences.themes[0]
    if not is_applied():
        backup = {p: _read(theme, p) for p in MAYA_VALUES}
        with open(_backup_path(), "w") as f:
            json.dump(backup, f, indent=1)
    for p, v in MAYA_VALUES.items():
        _write(theme, p, v)


def restore(forget=True):
    path = _backup_path()
    if not os.path.exists(path):
        return
    with open(path) as f:
        backup = json.load(f)
    theme = bpy.context.preferences.themes[0]
    for p, v in backup.items():
        try:
            _write(theme, p, v)
        except (AttributeError, TypeError, ValueError) as e:
            print(f"DCC Workflows: could not restore theme {p}: {e}")
    if forget:
        os.remove(path)
