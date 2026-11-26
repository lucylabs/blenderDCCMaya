"""Switching between Maya mode and Blender mode never changes the scene's time settings (artist feedback, tag alayer):
frame range (Maya's animation range), preview range and its toggle (Maya's playback range), fps, frame step and the
current frame stay as they are, switching both ways, many times, after save / open, and with a file saved in one mode
and opened in the other. Only the time slider's presentation may differ (switch_time.py guards the values)."""

import os
import tempfile
from importlib import import_module

import bpy

import kit

sw = import_module(kit.MODULE + ".switch")
st = import_module(kit.MODULE + ".switch_time")


def _set(scene, preview=True):
    scene.render.fps, scene.render.fps_base = 25, 1.0
    scene.frame_end = 1100
    scene.frame_start = 1001
    scene.use_preview_range = True      # Blender fills an unset preview range when it is turned on: on first
    for _ in range(2):                  # each preview end is clamped against the other: twice settles it
        scene.frame_preview_end = 1050
        scene.frame_preview_start = 1010
    scene.use_preview_range = preview
    scene.frame_step = 2
    scene.frame_set(1020)


def _values(scene):
    return (scene.frame_start, scene.frame_end, scene.frame_preview_start, scene.frame_preview_end,
            scene.use_preview_range, scene.render.fps, scene.render.fps_base, scene.frame_current, scene.frame_step)


EXPECT_ON = (1001, 1100, 1010, 1050, True, 25, 1.0, 1020, 2)
EXPECT_OFF = (1001, 1100, 1010, 1050, False, 25, 1.0, 1020, 2)


def _toggle(times=3):
    for _ in range(times):
        sw.set_mode(True)
        assert sw.is_on()
        assert _values(bpy.context.scene) == _expect[0], (_values(bpy.context.scene), "to Maya")
        sw.set_mode(False)
        assert not sw.is_on()
        assert _values(bpy.context.scene) == _expect[0], (_values(bpy.context.scene), "to Blender")


_expect = [EXPECT_ON]


def test_toggle_keeps_range_preview_on():
    _set(bpy.context.scene, True)
    _expect[0] = EXPECT_ON
    assert _values(bpy.context.scene) == EXPECT_ON
    _toggle(4)


def test_toggle_keeps_range_preview_off():
    _set(bpy.context.scene, False)
    _expect[0] = EXPECT_OFF
    _toggle(4)


def test_switch_operator_keeps_range():
    """The top bar / Ctrl+Alt+Shift+M switch (operator -> timer -> set_mode)."""
    _set(bpy.context.scene, True)
    for mode in ("MAYA", "BLENDER", "MAYA", "BLENDER"):
        bpy.ops.allset.switch_mode(mode=mode)
        sw._apply_pending()             # the timer the operator registers (no event loop in -b)
        assert sw.is_on() == (mode == "MAYA")
        assert _values(bpy.context.scene) == EXPECT_ON, (mode, _values(bpy.context.scene))


def test_default_and_other_scenes_kept():
    """Every scene of the file, Blender's default range too."""
    other = bpy.data.scenes.new("shot_020")
    other.frame_start, other.frame_end = 1, 240
    other.render.fps = 30
    _set(bpy.context.scene, True)
    before = _values(other)
    for on in (True, False, True, False):
        sw.set_mode(on)
        assert _values(other) == before and _values(bpy.context.scene) == EXPECT_ON
    bpy.data.scenes.remove(other)


def _save(name):
    path = os.path.join(tempfile.mkdtemp(prefix="alayer_time_"), name + ".blend")
    bpy.ops.wm.save_as_mainfile(filepath=path)
    return path


def test_save_open_across_modes():
    _set(bpy.context.scene, True)
    _expect[0] = EXPECT_ON
    sw.set_mode(True)
    in_maya = _save("maya")
    sw.set_mode(False)
    in_blender = _save("blender")
    # a file saved in Maya mode opened in Blender mode, and the other way round, then switched
    bpy.ops.wm.open_mainfile(filepath=in_maya)
    assert _values(bpy.context.scene) == EXPECT_ON, _values(bpy.context.scene)
    sw.set_mode(True)
    assert _values(bpy.context.scene) == EXPECT_ON
    bpy.ops.wm.open_mainfile(filepath=in_blender)
    assert _values(bpy.context.scene) == EXPECT_ON
    sw.set_mode(False)
    assert _values(bpy.context.scene) == EXPECT_ON
    bpy.ops.wm.open_mainfile(filepath=in_maya)
    _toggle(2)


def test_guard_restores_a_change_made_during_the_switch():
    """switch_time puts back a value something wrote while the mode changed (the layout timers in the UI)."""
    scene = bpy.context.scene
    _set(scene, True)
    snap = st.snapshot()
    scene.frame_end = 120
    scene.frame_start = 1
    scene.use_preview_range = False
    scene.render.fps = 24
    scene.frame_set(1)
    assert st.changed(snap)
    assert st.restore(snap) >= 5
    assert _values(scene) == EXPECT_ON and not st.changed(snap)


def test_guard_leaves_a_new_file_alone():
    """A snapshot of another file (the welcome flow's new Maya scene replaced the untouched one) writes nothing."""
    _set(bpy.context.scene, True)
    snap = st.snapshot()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    kit.enable(maya=False)
    assert not st.changed(snap)
    assert st.restore(snap) == 0
