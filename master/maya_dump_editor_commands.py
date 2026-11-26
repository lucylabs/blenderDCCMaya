"""Run inside GUI Maya (public maya.cmds / MEL only): open the main editors, then record the command string of every
item in their menu bars (menuItem -q -command). Writes master/maya2027_editor_commands.json
({"<Editor>/<Menu>/<Item>": {"command", "source_type", "ui_path"}}), then quits. Launch:
  maya -command 'python("exec(open(\"/DATA/lucylabs/experiments/BlenderDCC/master/maya_dump_editor_commands.py\").read())")'
"""
import json
import traceback

import maya.cmds as cmds
import maya.mel as mel

OUT = "/DATA/lucylabs/experiments/BlenderDCC/master/maya2027_editor_commands.json"
# master-list editor name -> (runtime command that opens it, substrings of its UI paths)
EDITORS = {
    "Graph Editor": ("GraphEditor", ("graphEditor",)),
    "Dope Sheet": ("DopeSheetEditor", ("dopeSheet",)),
    "UV Editor": ("TextureViewWindow", ("polyTexturePlacement", "textureEditor", "uvEditor")),
    "Shape Editor": ("ShapeEditor", ("shapeEditor", "blendShapeEditor")),
    "Trax Editor": ("CharacterAnimationEditor", ("clipEditor", "traxEditor")),
}


def _post(cmd):
    if not cmd:
        return
    try:
        cmd() if callable(cmd) else mel.eval(cmd)
    except Exception:
        pass


def _text(cmd):
    if cmd is None:
        return ""
    if callable(cmd):
        return "python:%s.%s" % (getattr(cmd, "__module__", "?"), getattr(cmd, "__qualname__", repr(cmd)))
    return str(cmd)


def walk(menu, prefix, out, depth=0):
    if depth > 6:
        return
    if depth == 0:
        _post(cmds.menu(menu, q=True, postMenuCommand=True))
    for it in cmds.menu(menu, q=True, itemArray=True) or []:
        full = menu + "|" + it
        try:
            if cmds.menuItem(full, q=True, divider=True) or cmds.menuItem(full, q=True, optionBox=True):
                continue
            label = cmds.menuItem(full, q=True, label=True) or it
            path = "%s/%s" % (prefix, label)
            if cmds.menuItem(full, q=True, subMenu=True):
                _post(cmds.menuItem(full, q=True, postMenuCommand=True))
                walk(full, path, out, depth + 1)
                continue
            out.setdefault(path, {"command": _text(cmds.menuItem(full, q=True, command=True)),
                                  "source_type": cmds.menuItem(full, q=True, sourceType=True) or "",
                                  "ui_path": full})
        except Exception:
            continue


def dump():
    out, debug = {}, []
    for editor, (opener, keys) in EDITORS.items():
        before = set(cmds.lsUI(menus=True, long=True) or [])
        try:
            mel.eval(opener)
        except Exception as ex:
            debug.append("open %s: %s" % (editor, ex))
        import maya.utils
        for _ in range(20):                 # workspace-control editors build their UI on idle
            cmds.refresh()
            maya.utils.processIdleEvents()
        after = cmds.lsUI(menus=True, long=True) or []
        debug.append("%s: %d new menus after opening" % (editor, len([m for m in after if m not in before])))
        # the editor's menus: those whose path names the editor, else every menu that appeared when it opened
        menus = [m for m in after if any(k in m for k in keys)] or [m for m in after if m not in before]
        debug.append("%s: %d menus" % (editor, len(menus)))
        for m in menus:
            try:
                label = (cmds.menu(m, q=True, label=True) or "").strip()
            except Exception:
                continue
            if label:
                walk(m, "%s/%s" % (editor, label), out)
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
