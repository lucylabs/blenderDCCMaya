"""Screenshots of the kit's option windows for the side-by-side gallery. Runs in GUI Blender under xvfb (software
GL; Blender's own screenshot is black there, so ffmpeg grabs the X display):

    run_blender_shots.sh  ->  out/shots/kit/<Maya path>_box.png

Reads out/kit_ui.json (blender_ui_record.py) for the option boxes whose kit window is an ``allset.opt_<key>`` dialog;
opens each through the kit's own option box operator (allset.menu_option_box) at the screen centre, grabs the screen
region around it, presses Escape.
"""

import json
import os
import re
import subprocess
import sys
from importlib import import_module

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
MODULE = "bl_ext.user_default.allset"
OUT = os.path.join(HERE, "out", "shots", "kit")
W, H = 1600, 1000
CROP = (1000, 760)


def setup():
    bpy.ops.preferences.addon_enable(module=MODULE)
    prefs = bpy.context.preferences.addons[MODULE].preferences
    prefs.display_up_axis = 'Y'
    import_module(MODULE + ".preferences").apply_up_axis(prefs)
    import_module(MODULE + ".switch").set_mode(True, layout=False)
    prefs.maya_units = True


def safe_name(s):
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")[:90]


def queue():
    recs = json.load(open(os.path.join(HERE, "out", "kit_ui.json")))
    only = os.environ.get("UISHOT_ONLY")
    out = [r["path"] for r in recs if r["kind"] == "option" and r.get("box") in ("window", "generic")]
    if only:
        out = [p for p in out if p in set(only.split("|"))]
    return out


STATE = {"queue": [], "i": 0, "phase": -1}


def _ctx():
    win = bpy.context.window_manager.windows[0]
    area = max((a for a in win.screen.areas if a.type == 'VIEW_3D'), key=lambda a: a.width * a.height, default=None)
    region = next((r for r in area.regions if r.type == 'WINDOW'), None) if area else None
    return win, area, region


def step():
    q = STATE["queue"]
    if STATE["i"] >= len(q):
        bpy.ops.wm.quit_blender()
        return None
    path = q[STATE["i"]]
    disp = os.environ["DISPLAY"]
    if STATE["phase"] == -1:          # close the splash screen first
        subprocess.run(["xdotool", "mousemove", "5", "5"], env=os.environ)
        subprocess.run(["xdotool", "click", "1"], env=os.environ)
        STATE["phase"] = 0
        return 0.5
    if STATE["phase"] == 0:
        subprocess.run(["xdotool", "mousemove", str(W // 2), str(H // 2 - 150)], env=os.environ)
        win, area, region = _ctx()
        try:
            with bpy.context.temp_override(window=win, area=area, region=region):
                bpy.ops.allset.menu_option_box('INVOKE_DEFAULT', item=path)
        except Exception as ex:
            print("shot error", path, ex)
        STATE["phase"] = 1
        return 0.8
    os.makedirs(OUT, exist_ok=True)
    x = max(0, W // 2 - 600)
    y = max(0, H // 2 - 150 - 140)
    fn = os.path.join(OUT, safe_name(path) + "_box.png")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "x11grab", "-video_size", "%dx%d" % (W, H), "-i", disp,
                    "-frames:v", "1", "-vf", "crop=%d:%d:%d:%d" % (CROP[0], min(CROP[1], H - y), x, y), fn])
    subprocess.run(["xdotool", "key", "Escape"], env=os.environ)
    STATE["phase"] = 0
    STATE["i"] += 1
    return 0.4


def main():
    setup()
    STATE["queue"] = queue()
    print("kit shots:", len(STATE["queue"]))
    bpy.app.timers.register(step, first_interval=3.0)


main()
