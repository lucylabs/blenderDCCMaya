"""Run inside GUI Maya (public maya.cmds / MEL / OpenMayaUI + PySide only): open menu items and option boxes that
only show a window / editor / tool, and record what appears structurally, plus a screenshot of each window.

Launched by run_maya_ui.py (which owns the watchdog: a modal dialog blocks Maya, the runner kills it and restarts
after the item). Reads UIREC_TARGETS (targets.json: [{"path", "kind": "item"|"option"}]), appends one JSON line per
target to UIREC_OUT/maya_ui.jsonl, writes UIREC_OUT/progress.txt before each target and shots to
UIREC_OUT/shots/maya/. Targets already in maya_ui.jsonl are skipped (resume). Quits Maya when done.
"""

import json
import os
import re
import time
import traceback

import maya.cmds as cmds
import maya.mel as mel
import maya.utils

OUT = os.environ["UIREC_OUT"]
TARGETS = os.environ["UIREC_TARGETS"]
SHOTS = os.path.join(OUT, "shots", "maya")
MENU_SETS = ["modelingMenuSet", "riggingMenuSet", "animationMenuSet", "dynamicsMenuSet", "renderingMenuSet"]
MAX_CONTROLS = 400
KEEP_WCS = {"CommandLine", "HelpLine", "MainPane", "RangeSlider", "Shelf", "StatusLine", "TimeSlider", "ToolBox"}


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


# --- 1. menu item and option-box commands of every main menu ------------------------------------------------

def walk(menu, prefix, out, depth=0):
    if depth > 6:
        return
    if depth == 0:
        _post(cmds.menu(menu, q=True, postMenuCommand=True))
    last = None
    for it in cmds.menu(menu, q=True, itemArray=True) or []:
        full = menu + "|" + it
        try:
            if cmds.menuItem(full, q=True, divider=True):
                continue
            if cmds.menuItem(full, q=True, optionBox=True):
                if last is not None:
                    out.setdefault((last, "option"), cmds.menuItem(full, q=True, command=True))
                continue
            label = cmds.menuItem(full, q=True, label=True) or it
            path = "%s/%s" % (prefix, label)
            last = path
            if cmds.menuItem(full, q=True, subMenu=True):
                _post(cmds.menuItem(full, q=True, postMenuCommand=True))
                walk(full, path, out, depth + 1)
                continue
            out.setdefault((path, "item"), cmds.menuItem(full, q=True, command=True))
        except Exception:
            continue


def collect():
    out = {}
    win = mel.eval("$tmp = $gMainWindow")
    for ms in MENU_SETS:
        try:
            cmds.menuSet(currentMenuSet=ms)
            mel.eval('setMenuMode("%s")' % ms)
        except Exception:
            pass
        cmds.refresh()
        for m in cmds.window(win, q=True, menuArray=True) or []:
            try:
                walk(m, cmds.menu(m, q=True, label=True).strip(), out)
            except Exception:
                pass
    return out


# --- 2. structural dump of a window / workspace control -----------------------------------------------------

def _q(fn, name, **kw):
    try:
        return fn(name, q=True, **kw)
    except Exception:
        return None


def control(full, typ):
    """One control: type, label(s), value(s), items (public queries per control type)."""
    c = {"t": typ}
    fn = getattr(cmds, {"staticText": "text"}.get(typ, typ), None)
    if fn is None:
        return c
    for flag in ("label", "text", "title"):
        v = _q(fn, full, **{flag: True})
        if isinstance(v, str) and v.strip():
            c["label" if flag != "text" else "text"] = v
    if typ in ("checkBoxGrp", "radioButtonGrp"):
        n = _q(fn, full, numberOfCheckBoxes=True) if typ == "checkBoxGrp" else _q(fn, full, numberOfRadioButtons=True)
        n = n or 1
        c["labels"] = [_q(fn, full, **{"label%d" % i: True}) for i in range(1, n + 1)]
        if typ == "checkBoxGrp":
            c["value"] = [_q(fn, full, **{"value%d" % i: True}) for i in range(1, n + 1)]
        else:
            c["value"] = _q(fn, full, select=True)
    elif typ in ("floatSliderGrp", "intSliderGrp", "floatField", "intField", "floatSlider", "intSlider",
                 "checkBox", "radioButton", "floatSliderButtonGrp", "attrFieldSliderGrp", "symbolCheckBox",
                 "iconTextCheckBox"):
        c["value"] = _q(fn, full, value=True)
        if typ == "radioButton":
            c["value"] = _q(fn, full, select=True)
    elif typ in ("floatFieldGrp", "intFieldGrp"):
        n = _q(fn, full, numberOfFields=True) or 1
        c["value"] = [_q(fn, full, **{"value%d" % i: True}) for i in range(1, n + 1)]
    elif typ in ("optionMenuGrp", "optionMenu"):
        c["value"] = _q(fn, full, value=True)
        items = _q(fn, full, itemListLong=True) or []
        c["items"] = [_q(cmds.menuItem, i, label=True) for i in items]
    elif typ in ("textFieldGrp", "textField", "textFieldButtonGrp", "scrollField"):
        c["value"] = _q(fn, full, text=True)
        if typ == "textFieldButtonGrp":
            c["button"] = _q(fn, full, buttonLabel=True)
    elif typ in ("colorSliderGrp",):
        c["value"] = _q(fn, full, rgbValue=True)
    elif typ == "tabLayout":
        c["tabs"] = _q(fn, full, tabLabel=True)
    elif typ == "frameLayout":
        c["collapse"] = _q(fn, full, collapse=True)
    elif typ in ("textScrollList",):
        c["items"] = (_q(fn, full, allItems=True) or [])[:30]
    en = _q(cmds.control, full, enable=True)
    if en is False:
        c["en"] = False
    return c


def tree(name, out, depth=0, seen=None):
    seen = seen if seen is not None else set()
    if depth > 25 or len(out) >= MAX_CONTROLS or name in seen:
        return
    seen.add(name)
    try:
        typ = cmds.objectTypeUI(name)
    except Exception:
        return
    if _q(cmds.control, name, visible=True) is False and depth > 0:
        return
    c = control(name, typ)
    c["d"] = depth
    if typ not in ("separator",) and (len(c) > 2 or "Layout" not in typ):
        out.append(c)
    kids = _q(cmds.layout, name, childArray=True) if cmds.layout(name, exists=True) else None
    for k in kids or []:
        tree(name + "|" + k, out, depth + 1, seen)


def menubar(win):
    menus = []
    for m in _q(cmds.window, win, menuArray=True) or []:
        full = win + "|" + m if "|" not in m else m
        label = _q(cmds.menu, full, label=True) or _q(cmds.menu, m, label=True)
        _post(_q(cmds.menu, full, postMenuCommand=True))
        items = []
        for it in _q(cmds.menu, full, itemArray=True) or []:
            fi = full + "|" + it
            if _q(cmds.menuItem, fi, divider=True):
                continue
            lab = _q(cmds.menuItem, fi, label=True)
            if _q(cmds.menuItem, fi, optionBox=True):
                lab = (items[-1] if items else "") + " [box]"
                items[-1:] = []
            items.append(lab)
        menus.append({"label": label, "items": items})
    return menus


def qt_texts(name, is_window):
    """Visible Qt widgets in layout (pre-order) order: [class, text, state]. state: "on"/"off" for check / radio
    buttons, "=value" for fields and combo boxes, "-" appended when disabled."""
    try:
        from maya import OpenMayaUI as omui
        from PySide6 import QtWidgets
        from shiboken6 import wrapInstance
        ptr = omui.MQtUtil.findWindow(name) if is_window else omui.MQtUtil.findControl(name)
        if not ptr:
            return []
        w = wrapInstance(int(ptr), QtWidgets.QWidget)
        out = []
        for c in w.findChildren(QtWidgets.QWidget):
            if not c.isVisibleTo(w) or len(out) > MAX_CONTROLS:
                continue
            t, st = None, ""
            if isinstance(c, (QtWidgets.QCheckBox, QtWidgets.QRadioButton)):
                t, st = c.text(), "on" if c.isChecked() else "off"
            elif isinstance(c, (QtWidgets.QLabel, QtWidgets.QAbstractButton)):
                t = c.text()
            elif isinstance(c, QtWidgets.QLineEdit):
                t, st = "", "=" + c.text()
            elif isinstance(c, QtWidgets.QAbstractSpinBox):
                t, st = "", "=" + c.text()
            elif isinstance(c, QtWidgets.QComboBox):
                t, st = "", "=" + c.currentText()
                t = "|".join(c.itemText(i) for i in range(min(c.count(), 40)))
            elif isinstance(c, QtWidgets.QMenuBar):
                t = "|".join(a.text() for a in c.actions())
            elif isinstance(c, QtWidgets.QTabBar):
                t = "|".join(c.tabText(i) for i in range(c.count()))
            if t is None:
                continue
            t = re.sub(r"<[^>]+>", "", t or "").replace("&", "").strip()[:160]
            if not t and not st:
                continue
            if not c.isEnabled():
                st += "-"
            out.append([type(c).__name__, t, st])
        return out
    except Exception as ex:
        return [["error", repr(ex), ""]]


def shot(name, is_window, fname):
    try:
        from maya import OpenMayaUI as omui
        from PySide6 import QtWidgets
        from shiboken6 import wrapInstance
        ptr = omui.MQtUtil.findWindow(name) if is_window else omui.MQtUtil.findControl(name)
        if not ptr:
            return None
        w = wrapInstance(int(ptr), QtWidgets.QWidget)
        if not is_window:
            w = w.parentWidget() or w
        pix = w.grab()
        if pix.isNull() or pix.width() < 4:
            return None
        if pix.width() > 1400:
            pix = pix.scaledToWidth(1400)
        os.makedirs(SHOTS, exist_ok=True)
        path = os.path.join(SHOTS, fname)
        pix.save(path)
        return os.path.relpath(path, OUT)
    except Exception:
        return None


def dump_ui(name, kind, fname):
    is_window = kind == "window"
    d = {"name": name, "type": kind}
    if is_window:
        d["title"] = _q(cmds.window, name, title=True)
        d["menus"] = menubar(name)
    else:
        d["title"] = _q(cmds.workspaceControl, name, label=True)
    ctrls = []
    if is_window:
        prefix = name + "|"
        tops = [x for x in (cmds.lsUI(long=True, controlLayouts=True) or []) + (cmds.lsUI(long=True, controls=True) or [])
                if x.startswith(prefix) and "|" not in x[len(prefix):]]
        seen = set()
        for top in tops:
            tree(top, ctrls, 0, seen)
    else:
        tree(name, ctrls)
    d["controls"] = ctrls
    d["qt"] = qt_texts(name, is_window)
    d["shot"] = shot(name, is_window, fname)
    return d


# --- 3. run one target --------------------------------------------------------------------------------------

def _idle(n=6):
    try:
        from PySide6 import QtWidgets
        app = QtWidgets.QApplication.instance()
    except Exception:
        app = None
    for _ in range(n):
        try:
            if app is not None:
                app.processEvents()
            cmds.refresh(force=True)
            maya.utils.processIdleEvents()
        except Exception:
            pass


def visible_windows():
    return {w for w in cmds.lsUI(windows=True) or [] if _q(cmds.window, w, visible=True)}


def visible_wcs():
    out = set()
    for w in cmds.lsUI(type="workspaceControl") or []:
        if _q(cmds.workspaceControl, w, visible=True) and not _q(cmds.workspaceControl, w, collapse=True):
            out.add(w)
    return out


def ctx_info(ctx):
    d = {"ctx": ctx}
    for flag in ("c", "t", "i"):
        try:
            d[{"c": "class", "t": "title", "i": "image"}[flag]] = cmds.contextInfo(ctx, **{flag: True})
        except Exception:
            pass
    return d


def safe_name(s):
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")[:90]


def run_one(t, cmd, base_w, base_wc):
    rec = {"path": t["path"], "kind": t["kind"], "command": _text(cmd)}
    for w in ("OptionBoxWindow",):
        if cmds.window(w, exists=True):
            cmds.deleteUI(w)
    cmds.file(new=True, force=True)
    try:
        cmds.setToolTo("selectSuperContext")
    except Exception:
        pass
    ctx0 = cmds.currentCtx()
    w0, wc0 = visible_windows(), visible_wcs()
    try:
        if callable(cmd):
            cmd()
        elif cmd:
            mel.eval(cmd)
        else:
            rec["status"] = "no command"
            return rec
    except Exception as ex:
        rec["error"] = str(ex).strip()[:300]
    _idle(10)
    if cmds.currentCtx() != ctx0:      # tool settings (Modeling Toolkit tools) fill in on idle
        time.sleep(0.5)
        _idle(20)
    new_w = sorted(visible_windows() - w0)
    new_wc = sorted(visible_wcs() - wc0)
    if "OptionBoxWindow" in w0 and cmds.window("OptionBoxWindow", exists=True):
        new_w.append("OptionBoxWindow")
    base = safe_name(t["path"]) + ("_box" if t["kind"] == "option" else "")
    rec["windows"] = []
    new_w = [w for w in new_w if w not in new_wc]
    for i, w in enumerate(new_w):
        rec["windows"].append(dump_ui(w, "window", "%s_%d.png" % (base, i)))
    for i, w in enumerate(new_wc):
        rec["windows"].append(dump_ui(w, "workspaceControl", "%s_wc%d.png" % (base, i)))
    ctx1 = cmds.currentCtx()
    if ctx1 != ctx0:
        rec["tool"] = ctx_info(ctx1)
        if not any(w["name"] == "ToolSettings" for w in rec["windows"]):
            try:
                mel.eval("toolPropertyWindow -inMainWindow true")
                _idle(15)
                if cmds.workspaceControl("ToolSettings", exists=True):
                    rec["tool"]["settings"] = dump_ui("ToolSettings", "workspaceControl", base + "_tool.png")
            except Exception as ex:
                rec["tool"]["settings_error"] = str(ex)[:200]
    rec["status"] = "window" if rec["windows"] else ("tool" if "tool" in rec else "nothing visible")
    # clean up: close what opened, back to the select tool
    for w in new_w:
        try:
            cmds.deleteUI(w, window=True)
        except Exception:
            pass
    for w in visible_wcs() - base_wc:
        try:
            cmds.workspaceControl(w, e=True, close=True)
        except Exception:
            pass
    for w in visible_windows() - base_w:
        try:
            cmds.deleteUI(w, window=True)
        except Exception:
            pass
    try:
        cmds.setToolTo("selectSuperContext")
    except Exception:
        pass
    return rec


def main():
    os.makedirs(OUT, exist_ok=True)
    res_path = os.path.join(OUT, "maya_ui.jsonl")
    done = set()
    if os.path.exists(res_path):
        for ln in open(res_path):
            try:
                r = json.loads(ln)
                done.add((r["path"], r["kind"]))
            except ValueError:
                pass
    targets = [t for t in json.load(open(TARGETS)) if (t["path"], t["kind"]) not in done]
    cmds.menuSet(currentMenuSet="modelingMenuSet")
    cmds_by = collect()
    mel.eval('setMenuMode("modelingMenuSet")')
    _idle()
    for w in visible_wcs() - KEEP_WCS:       # editors docked at start-up: closed, so opening one is seen
        try:
            cmds.workspaceControl(w, e=True, close=True)
        except Exception:
            pass
    _idle()
    base_w, base_wc = visible_windows(), visible_wcs()
    with open(os.path.join(OUT, "maya_session.json"), "w") as f:
        json.dump({"version": cmds.about(version=True), "base_windows": sorted(base_w),
                   "base_wcs": sorted(base_wc), "commands": len(cmds_by)}, f, indent=1)
    for t in targets:
        with open(os.path.join(OUT, "progress.txt"), "w") as f:
            f.write("%s\t%s\t%f\n" % (t["path"], t["kind"], time.time()))
        cmd = cmds_by.get((t["path"], t["kind"]))
        if cmd is None and (t["path"], t["kind"]) not in cmds_by:
            rec = {"path": t["path"], "kind": t["kind"], "status": "not in menus"}
        else:
            try:
                rec = run_one(t, cmd, base_w, base_wc)
            except Exception:
                rec = {"path": t["path"], "kind": t["kind"], "status": "recorder error",
                       "error": traceback.format_exc()[-600:]}
        rec["date"] = time.strftime("%Y-%m-%d %H:%M")
        with open(res_path, "a") as f:
            f.write(json.dumps(rec, default=str) + "\n")
    with open(os.path.join(OUT, "progress.txt"), "w") as f:
        f.write("DONE\n")


def run():
    try:
        main()
    except Exception:
        with open(os.path.join(OUT, "error.txt"), "w") as f:
            f.write(traceback.format_exc())
    cmds.quit(force=True)


cmds.evalDeferred(run, lowestPriority=True)
