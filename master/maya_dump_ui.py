"""Run inside GUI Maya (public maya.cmds / MEL only): dump the main menus of every menu set and the current hotkey
set to master/maya2027_ui.json, then quit. Launch:
  maya -command 'python("exec(open(\"/DATA/lucylabs/experiments/BlenderDCC/master/maya_dump_ui.py\").read())")'
"""
import json
import traceback

import maya.cmds as cmds
import maya.mel as mel

OUT = "/DATA/lucylabs/experiments/BlenderDCC/master/maya2027_ui.json"
MENU_SETS = ["modelingMenuSet", "riggingMenuSet", "animationMenuSet", "dynamicsMenuSet", "renderingMenuSet"]


def build(menu):
    cmd = cmds.menu(menu, q=True, postMenuCommand=True)
    if cmd:
        try:
            if callable(cmd):
                cmd()
            else:
                mel.eval(cmd)
        except Exception:
            pass


def walk(menu, prefix, out, depth=0):
    if depth > 6:
        return
    build(menu)
    items = cmds.menu(menu, q=True, itemArray=True) or []
    section = ""
    for it in items:
        full = menu + "|" + it
        try:
            if cmds.menuItem(full, q=True, divider=True):
                section = cmds.menuItem(full, q=True, dividerLabel=True) or ""
                continue
            label = cmds.menuItem(full, q=True, label=True) or it
            if cmds.menuItem(full, q=True, optionBox=True):
                if out:
                    out[-1]["option_box"] = True
                continue
            entry = {"path": f"{prefix}/{label}", "section": section, "option_box": False,
                     "checkbox": cmds.menuItem(full, q=True, checkBox=True) is not None
                     if cmds.menuItem(full, q=True, isCheckBox=True) else False}
            if cmds.menuItem(full, q=True, subMenu=True):
                pmc = cmds.menuItem(full, q=True, postMenuCommand=True)
                if pmc:
                    try:
                        mel.eval(pmc) if not callable(pmc) else pmc()
                    except Exception:
                        pass
                walk(full, f"{prefix}/{label}", out, depth + 1)
            else:
                out.append(entry)
        except Exception:
            continue


def main_menus():
    win = mel.eval("$tmp = $gMainWindow")
    return [m for m in (cmds.window(win, q=True, menuArray=True) or []) if cmds.menu(m, q=True, exists=True)]


def dump():
    result = {"maya": cmds.about(version=True), "cut": cmds.about(cutIdentifier=True), "menu_sets": {}, "hotkeys": []}
    result["debug"] = []
    common_done = False
    for ms in MENU_SETS:
        try:
            cmds.menuSet(currentMenuSet=ms)
            mel.eval(f'setMenuMode("{ms}")')
        except Exception as ex:
            result["debug"].append(f"switch {ms}: {ex}")
        cmds.refresh()
        own = set(cmds.menuSet(ms, q=True, menuArray=True) or [])
        result["debug"].append(f"{ms}: {len(own)} own menus")
        items = []
        for m in main_menus():
            short = m.split("|")[-1]
            is_own = m in own or short in {o.split("|")[-1] for o in own}
            if not is_own and common_done:
                continue
            label = cmds.menu(m, q=True, label=True).strip()
            sub = []
            walk(m, label, sub)
            for it in sub:
                it["menu_set"] = ms if is_own else "common"
            items += sub
        common_done = True
        result["menu_sets"][ms] = items
    # hotkeys of the current set: every key x modifier combination
    keys = [chr(c) for c in range(ord("a"), ord("z") + 1)] + [str(d) for d in range(10)] + \
           [f"F{n}" for n in range(1, 13)] + list("`-=[]\\;',./") + ["Up", "Down", "Left", "Right", "Home", "End",
           "Page_Up", "Page_Down", "Insert", "Return", "Space", "Backspace", "Delete", "Escape", "Tab"]
    keys += [chr(c) for c in range(ord("A"), ord("Z") + 1)]      # Shift+letter = upper-case key in Maya
    combos = [dict(), dict(ctl=True), dict(alt=True), dict(ctl=True, alt=True)]
    errors = 0
    for k in keys:
        for mods in combos:
            try:
                name = cmds.hotkey(k, query=True, name=True, **mods)
                rel = cmds.hotkey(k, query=True, releaseName=True, **mods)
            except Exception as ex:
                errors += 1
                if errors < 5:
                    result["debug"].append(f"hotkey {k} {mods}: {ex}")
                continue
            if name or rel:
                result["hotkeys"].append({"key": k, "mods": sorted(mods), "name": name or "", "release": rel or ""})
    result["hotkey_set"] = cmds.hotkeySet(q=True, current=True)
    with open(OUT, "w") as f:
        json.dump(result, f, indent=1)


def run():
    try:
        dump()
    except Exception:
        with open(OUT + ".error.txt", "w") as f:
            f.write(traceback.format_exc())
    cmds.quit(force=True)


cmds.evalDeferred(run, lowestPriority=True)
