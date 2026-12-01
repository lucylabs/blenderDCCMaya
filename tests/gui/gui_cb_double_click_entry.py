"""A double-click on a Channel Box value, a typed 45 and Enter writes 45; moving the mouse afterwards must not drag the
value (found while recording the LucyBridge video: with a real fast double-click the second press reached the row
watcher but its release went to the value editor, so the watcher later read a mouse move as a press-drag and started
a value drag that never saw a release; Rotate Y then followed the mouse until a right-click). Event simulation can't
send DOUBLE_CLICK or reproduce that event order, so this checks the simulated double-click; the real one was checked
with real X input (xdotool on Xvfb). The OS key state is made unknown, as on Linux / macOS."""

import math
import os
import sys
from importlib import import_module

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sim import MODULE, check, dock_area, dock_region, ev, find_button, run, setup, step, view3d, win  # noqa: E402

C = {}
GUI_TIMEOUT = 300


def redraw():
    for a in win().screen.areas:
        a.tag_redraw()


def dock():
    return dock_area(), dock_region()


def cb():
    return import_module(MODULE + ".ui.channel_box")


def cube():
    return bpy.data.objects["Cube"]


def ry():
    return round(math.degrees(cube().rotation_euler[2]), 3)    # Maya Rotate Y = Blender Z (Y-up display)


def reset():
    cube().rotation_euler = (0.0, 0.0, 0.0)
    for o in bpy.context.view_layer.objects:
        o.select_set(o == cube())
    bpy.context.view_layer.objects.active = cube()
    cb().set_selected_channels([])
    redraw()


@step
def s_setup():
    setup()
    reset()
    dock_area('CHANNEL_BOX')
    import_module(MODULE + ".operators.keystate").is_down = lambda _type: None
    redraw()


@step
def s_wait():
    redraw()


step(find_button(dock, lambda p, _c: p.endswith("allset_cb.ry_text"), C, "ry", x_frac=0.7, step_px=4))


@step
def s_found():
    check(f"Rotate Y field found ({C.get('ry')})", bool(C.get("ry")))
    if not C.get("ry"):
        raise RuntimeError("field not found")
    _area, r = view3d()
    C["view"] = (r.x + r.width // 2, r.y + r.height // 2)


def double_click_entry(tag, lost_release):
    def hover():
        x, y = C["ry"]
        ev('MOUSEMOVE', 'NOTHING', x=x, y=y)
    hover.__name__ = f"s_{tag}_hover"
    step(hover)

    def hover2():
        x, y = C["ry"]
        ev('MOUSEMOVE', 'NOTHING', x=x + 1, y=y)
    hover2.__name__ = f"s_{tag}_hover2"
    step(hover2)

    def press1():
        x, y = C["ry"]
        ev('LEFTMOUSE', 'PRESS', x=x + 1, y=y)
    press1.__name__ = f"s_{tag}_press1"
    step(press1)

    def release1():
        x, y = C["ry"]
        ev('LEFTMOUSE', 'RELEASE', x=x + 1, y=y)
    release1.__name__ = f"s_{tag}_release1"
    step(release1)

    def press2():
        x, y = C["ry"]
        ev('LEFTMOUSE', 'PRESS', x=x + 1, y=y)
    press2.__name__ = f"s_{tag}_press2"
    step(press2)

    def release2():
        x, y = C["ry"]
        ev('LEFTMOUSE', 'RELEASE', x=x + 1, y=y)
    release2.__name__ = f"s_{tag}_release2"
    if not lost_release:
        step(release2)

    def typed():
        ev('A', 'PRESS', ctrl=True)
        ev('A', 'RELEASE', ctrl=True)
        ev('TEXTINPUT', 'PRESS', unicode="4")
        ev('TEXTINPUT', 'PRESS', unicode="5")
    typed.__name__ = f"s_{tag}_type"
    step(typed)

    def enter():
        ev('RET', 'PRESS')
        ev('RET', 'RELEASE')
    enter.__name__ = f"s_{tag}_enter"
    step(enter)

    def entered():
        C[tag + "_entered"] = ry()
    entered.__name__ = f"s_{tag}_entered"
    step(entered)

    for i in range(1, 9):
        def move(i=i):
            x0, y0 = C["ry"]
            x1, y1 = C["view"]
            ev('MOUSEMOVE', 'NOTHING', x=round(x0 + (x1 - x0) * i / 8), y=round(y0 + (y1 - y0) * i / 8))
        move.__name__ = f"s_{tag}_away{i}"
        step(move)

    def checked():
        check(f"{tag}: double-click, 45, Enter writes 45 (Rotate Y {C[tag + '_entered']})",
              abs(C[tag + "_entered"] - 45.0) < 1e-3)
        check(f"{tag}: moving the mouse afterwards keeps 45 (Rotate Y {ry()})", abs(ry() - 45.0) < 1e-3)
        ev('ESC', 'PRESS')
        ev('ESC', 'RELEASE')
    checked.__name__ = f"s_{tag}_check"
    step(checked)

    def again():
        reset()
    again.__name__ = f"s_{tag}_reset"
    step(again)


double_click_entry("press", False)

run()
