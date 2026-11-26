"""Run inside GUI Maya with MtoA (run_maya_session.py --maya-env MAYA_MODULE_PATH=~/apps/mtoa2027 ...): load the mtoa
plug-in, dump the Arnold main menu like master/maya_dump_ui.py + maya_dump_commands.py (path, section, option box,
check box, command of every item and option box) to master/maya2027_arnold_ui.json, then record what every item and
option box opens (windows, modal dialogs the session cancels, tools; maya_ui_record.run_one) into
UIREC_OUT/maya_arnold.jsonl. Items that go online / to Autodesk accounts / the licence manager are never run.
Public maya.cmds / MEL / PySide only.
"""

import json
import os
import re
import time
import traceback

import maya.cmds as cmds
import maya.mel as mel

OUT = os.environ["UIREC_OUT"]
MASTER = "/DATA/lucylabs/experiments/BlenderDCC/master/maya2027_arnold_ui.json"
REC = os.path.join(os.environ.get("UIREC_DIR") or os.path.dirname(os.environ["UIREC_TARGETS"]), "maya_ui_record.py")
_src = open(REC).read().rsplit("cmds.evalDeferred(run", 1)[0]
_ns = {"__name__": "maya_ui_record_lib"}
exec(compile(_src, REC, "exec"), _ns)
_ns["SHOTS"] = os.path.join(OUT, "shots", "maya_arnold")
SKIP_RE = re.compile(r"(help|tutorial|learning|what's new|autodesk|online|web|community|forum|feedback|about|"
                     r"documentation|licen[cs]|account|sign in|log ?in|download|update|check for|answers)", re.I)
_S = {}


def _post(cmd):
    if not cmd:
        return
    try:
        cmd() if callable(cmd) else mel.eval(cmd)
    except Exception:
        pass


def walk(menu, prefix, out, depth=0):
    if depth > 6:
        return
    _post(cmds.menu(menu, q=True, postMenuCommand=True) if depth == 0 else None)
    section = ""
    for it in cmds.menu(menu, q=True, itemArray=True) or []:
        full = menu + "|" + it
        try:
            if cmds.menuItem(full, q=True, divider=True):
                section = cmds.menuItem(full, q=True, dividerLabel=True) or ""
                continue
            if cmds.menuItem(full, q=True, optionBox=True):
                if out:
                    out[-1]["option_box"] = True
                    out[-1]["box_command"] = _ns["_text"](cmds.menuItem(full, q=True, command=True))
                continue
            label = cmds.menuItem(full, q=True, label=True) or it
            path = "%s/%s" % (prefix, label)
            if cmds.menuItem(full, q=True, subMenu=True):
                _post(cmds.menuItem(full, q=True, postMenuCommand=True))
                walk(full, path, out, depth + 1)
                continue
            out.append({"path": path, "section": section, "option_box": False,
                        "checkbox": bool(cmds.menuItem(full, q=True, isCheckBox=True)),
                        "command": _ns["_text"](cmds.menuItem(full, q=True, command=True)),
                        "source_type": cmds.menuItem(full, q=True, sourceType=True) or ""})
        except Exception:
            continue


def prepare():
    try:
        if not cmds.pluginInfo("mtoa", q=True, loaded=True):
            cmds.loadPlugin("mtoa")
    except Exception as ex:
        raise RuntimeError("mtoa did not load: %s" % ex)
    _ns["_idle"](20)
    win = mel.eval("$tmp = $gMainWindow")
    menus = [m for m in (cmds.window(win, q=True, menuArray=True) or [])
             if cmds.menu(m, q=True, exists=True) and cmds.menu(m, q=True, label=True).strip() == "Arnold"]
    items = []
    for m in menus:
        walk(m, "Arnold", items)
    with open(MASTER, "w") as f:
        json.dump({"maya": cmds.about(version=True), "mtoa": cmds.pluginInfo("mtoa", q=True, version=True),
                   "menu": "Arnold", "items": items}, f, indent=1)
    # menu commands the recorder runs (maya_ui_record.collect covers every main menu, Arnold included)
    cmds_by = _ns["collect"]()
    res = os.path.join(OUT, "maya_arnold.jsonl")
    done = set()
    if os.path.exists(res):
        for ln in open(res):
            try:
                r = json.loads(ln)
                done.add((r["path"], r["kind"]))
            except ValueError:
                pass
    queue = []
    for it in items:
        if SKIP_RE.search(it["path"].split("/", 1)[1]) or it["checkbox"]:
            continue
        for kind in ("item", "option") if it["option_box"] else ("item",):
            if (it["path"], kind) not in done:
                queue.append({"path": it["path"], "kind": kind})
    with open(os.path.join(OUT, "targets_arnold.json"), "w") as f:
        json.dump([{"path": it["path"], "kind": k} for it in items
                   for k in (("item", "option") if it["option_box"] else ("item",))], f, indent=0)
    w = _ns["visible_windows"](), _ns["visible_wcs"]()
    _S.update(res=res, cmds_by=cmds_by, queue=queue, done=done, base_w=w[0], base_wc=w[1])


def next_target():
    _S["queue"] = [q for q in _S["queue"] if (q["path"], q["kind"]) not in _S["done"]]
    with open(os.path.join(OUT, "next.json"), "w") as f:
        json.dump(_S["queue"][0] if _S["queue"] else None, f)


def _dialogs():
    try:
        import maya_session_boot
        return maya_session_boot.DIALOGS
    except ImportError:
        return []


def one(tjson):
    t = json.loads(tjson)
    key = (t["path"], t["kind"])
    if key in _S["done"]:
        return
    n = len(_dialogs())
    if key not in _S["cmds_by"]:
        rec = {"path": t["path"], "kind": t["kind"], "status": "not in menus"}
    else:
        try:
            rec = _ns["run_one"](t, _S["cmds_by"][key], _S["base_w"], _S["base_wc"])
        except Exception:
            rec = {"path": t["path"], "kind": t["kind"], "status": "recorder error",
                   "error": traceback.format_exc()[-600:]}
    modal = _dialogs()[n:]
    if modal:
        rec["modal"] = modal
        if rec.get("status") == "nothing visible":
            rec["status"] = "modal dialog"
    rec["date"] = time.strftime("%Y-%m-%d %H:%M")
    with open(_S["res"], "a") as f:
        f.write(json.dumps(rec, default=str) + "\n")
    _S["done"].add(key)
