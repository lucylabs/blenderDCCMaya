# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya mode: Y-up display (theme, triad / view cube, view names) and a Y-up Channel Box."""

import bpy

from . import channel_box, overlay, theme, workspace

_modules = (channel_box, overlay, workspace)
_saved_view = {}  # space pointer -> (show_gizmo_navigate, overlay.show_text)


def _view3d_spaces():
    for screen in bpy.data.screens:
        for area in screen.areas:
            for space in area.spaces:
                if space.type == 'VIEW_3D':
                    yield space


def enter(context):
    for space in _view3d_spaces():
        key = space.as_pointer()
        if key not in _saved_view:
            _saved_view[key] = (space.show_gizmo_navigate, space.overlay.show_text)
        space.show_gizmo_navigate = False  # replaced by our triad / view cube
        space.overlay.show_text = False    # replaced by Maya-style view name
    from ..prefs import get_prefs
    p = get_prefs(context)
    if p is None or p.maya_theme:
        theme.apply()


def leave(context, forget_theme_backup=True):
    for space in _view3d_spaces():
        nav, text = _saved_view.get(space.as_pointer(), (True, True))
        space.show_gizmo_navigate = nav
        space.overlay.show_text = text
    _saved_view.clear()
    theme.restore(forget=forget_theme_backup)


def register():
    for m in _modules:
        m.register()


def unregister():
    for m in reversed(_modules):
        m.unregister()
