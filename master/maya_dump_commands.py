"""Run inside GUI Maya (public maya.cmds / MEL only): record the command string of every main-menu item of every
menu set (menuItem -q -command), so scenarios can call menu items that have no runtime command. Writes
master/maya2027_menu_commands.json ({path: {"command": str, "source_type": "mel"|"python", "menu_set": ms}}),
then quits. Launch:
  maya -command 'python("exec(open(\"/DATA/lucylabs/experiments/BlenderDCC/master/maya_dump_commands.py\").read())")'
"""
import json
import traceback

import maya.cmds as cmds
import maya.mel as mel

OUT = "/DATA/lucylabs/experiments/BlenderDCC/master/maya2027_menu_commands.json"
MENU_SETS = ["modelingMenuSet", "riggingMenuSet", "animationMenuSet", "dynamicsMenuSet", "renderingMenuSet"]


def _post(cmd):
    if not cmd:
        return
    try:
        cmd() if callable(cmd) else mel.eval(cmd)
    except Exception:
        pass


def _text(cmd):
    """A menu item's command as text: MEL strings as they are, Python callables by their qualified name."""
    if cmd is None:
        return ""
    if callable(cmd):
        return "python:%s.%s" % (getattr(cmd, "__module__", "?"), getattr(cmd, "__qualname__", repr(cmd)))
    return str(cmd)


def walk(menu, prefix, out, ms, depth=0):
    if depth > 6:
        return
    _post(cmds.menu(menu, q=True, postMenuCommand=True) if depth == 0 else None)
    items = cmds.menu(menu, q=True, itemArray=True) or []
    for it in items:
        full = menu + "|" + it
        try:
            if cmds.menuItem(full, q=True, divider=True):
                continue
            label = cmds.menuItem(full, q=True, label=True) or it
            path = "%s/%s" % (prefix, label)
            if cmds.menuItem(full, q=True, optionBox=True):
                continue
            if cmds.menuItem(full, q=True, subMenu=True):
                _post(cmds.menuItem(full, q=True, postMenuCommand=True))
                walk(full, path, out, ms, depth + 1)
                continue
            if path in out:
                continue
            out[path] = {"command": _text(cmds.menuItem(full, q=True, command=True)),
                         "source_type": cmds.menuItem(full, q=True, sourceType=True) or "",
                         "menu_set": ms}
        except Exception:
            continue


def main_menus():
    win = mel.eval("$tmp = $gMainWindow")
    return [m for m in (cmds.window(win, q=True, menuArray=True) or []) if cmds.menu(m, q=True, exists=True)]


def dump():
    out = {}
    debug = []
    for ms in MENU_SETS:
        try:
            cmds.menuSet(currentMenuSet=ms)
            mel.eval('setMenuMode("%s")' % ms)
        except Exception as ex:
            debug.append("switch %s: %s" % (ms, ex))
        cmds.refresh()
        for m in main_menus():
            label = cmds.menu(m, q=True, label=True).strip()
            walk(m, label, out, ms)
    with open(OUT, "w") as f:
        json.dump({"maya": cmds.about(version=True), "items": out, "debug": debug}, f, indent=1, sort_keys=True)


def run():
    try:
        dump()
    except Exception:
        with open(OUT + ".error.txt", "w") as f:
            f.write(traceback.format_exc())
    cmds.quit(force=True)


cmds.evalDeferred(run, lowestPriority=True)
