# SPDX-License-Identifier: GPL-3.0-or-later
"""Mode switching: Blender / Maya / Nuke. Each mode has enter() and leave()."""

import bpy
from bpy.app.handlers import persistent

_active = 'BLENDER'


def _mode_module(mode):
    if mode == 'MAYA':
        from . import maya
        return maya
    return None


def apply_mode(mode, context=None):
    """Leave the active mode and enter `mode`."""
    global _active
    context = context or bpy.context
    if mode != _active:
        old = _mode_module(_active)
        if old:
            old.leave(context)
    new = _mode_module(mode)
    if new:
        new.enter(context)  # also re-applies per-file settings when mode is unchanged
    _active = mode
    for win in context.window_manager.windows:
        for area in win.screen.areas:
            area.tag_redraw()


def active_mode():
    return _active


@persistent
def _on_load_post(_dummy):
    # Viewport settings live in each .blend's screens, so re-apply after a file loads.
    from .prefs import current_mode
    apply_mode(current_mode())


def _startup_apply():
    from .prefs import current_mode
    apply_mode(current_mode())
    return None


def _topbar_draw(self, context):
    from .prefs import get_prefs
    p = get_prefs(context)
    if p:
        self.layout.prop(p, "mode", text="")


def register():
    bpy.app.handlers.load_post.append(_on_load_post)
    bpy.types.TOPBAR_HT_upper_bar.append(_topbar_draw)
    bpy.app.timers.register(_startup_apply, first_interval=0.1)


def unregister():
    global _active
    if bpy.app.timers.is_registered(_startup_apply):
        bpy.app.timers.unregister(_startup_apply)
    bpy.types.TOPBAR_HT_upper_bar.remove(_topbar_draw)
    if _on_load_post in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.remove(_on_load_post)
    old = _mode_module(_active)
    if old:
        # Blender may be quitting and may already have saved preferences with the mode's
        # theme: restore colours in memory but keep backups so the next start is correct.
        old.leave(bpy.context, forget_theme_backup=False)
    _active = 'BLENDER'
