"""Run inside GUI Maya (public maya.cmds / MEL / PySide only), launched by run_maya_ui.py --script (--result
maya_editors.jsonl): open each editor of EDITORS on a small keyed scene, walk its menu bar and record what every item
and option box opens (new windows / workspace controls / tool, the same structural dump as maya_ui_record.py).

Menus Maya builds with maya.cmds are walked with menu / menuItem queries (option boxes included: their command is run
like maya_ui_record.py does); the UV Editor's and Shape Editor's Qt-built menus are walked as QMenu actions and
triggered (their option boxes are separate actions in the same menu, see ``_qt_walk``). Help menus and items that go
online are never run (docs/AGENT_RULES.md).

Run by run_maya_session.py (one persistent GUI Maya): ``prepare()``, then ``next_target()`` / ``one(target)`` per item.
Per editor, ``UIREC_OUT/maya_editor_menus.json`` gets every menu path seen (and whether it has an option box); every
path not yet in ``UIREC_OUT/maya_editors.jsonl`` is run and recorded, with the modal dialogs the session cancelled.
"""

import json
import os
import re
import time
import traceback

import maya.cmds as cmds
import maya.mel as mel

OUT = os.environ["UIREC_OUT"]
REC = os.path.join(os.environ.get("UIREC_DIR") or os.path.dirname(os.environ["UIREC_TARGETS"]), "maya_ui_record.py")
_src = open(REC).read().rsplit("cmds.evalDeferred(run", 1)[0]
_ns = {"__name__": "maya_ui_record_lib"}
exec(compile(_src, REC, "exec"), _ns)
_idle, dump_ui, visible_windows, visible_wcs, ctx_info, safe_name, _text, _post = (
    _ns["_idle"], _ns["dump_ui"], _ns["visible_windows"], _ns["visible_wcs"], _ns["ctx_info"], _ns["safe_name"],
    _ns["_text"], _ns["_post"])
_ns["SHOTS"] = os.path.join(OUT, "shots", "maya_editors")

# editor -> (runtime command that opens it, substrings of its UI paths, Qt object names to look in)
EDITORS = {
    "Graph Editor": ("GraphEditor", ("graphEditor",)),
    "Dope Sheet": ("DopeSheetEditor", ("dopeSheetPanel",)),
    "Trax Editor": ("CharacterAnimationEditor", ("clipEditorPanel",)),
    "Time Editor": ("TimeEditorWindow", ("timeEditorPanel",)),
    "Camera Sequencer": ("SequenceEditor", ("sequenceEditorPanel",)),
    "UV Editor": ("TextureViewWindow", ("polyTexturePlacementPanel",)),
    "Shape Editor": ("ShapeEditor", ("shapePanel", "shapeEditor")),
    "Hypershade": ("HypershadeWindow", ("hyperShadePanel",)),
    "Node Editor": ("NodeEditorWindow", ("nodeEditorPanel",)),
    "Outliner": ("OutlinerWindow", ("outlinerPanel",)),
    "Render View": ("RenderViewWindow", ("renderView",)),
    "Hypergraph": ("HypergraphHierarchyWindow", ("hyperGraphPanel",)),
    "Script Editor": ("ScriptEditor", ("scriptEditorPanel",)),
    "Connection Editor": ("ConnectionEditor", ("connectWindow",)),
    "Component Editor": ("ComponentEditor", ("componentEditorPanel",)),
    "Reference Editor": ("ReferenceEditor", ("referenceEditorPanel",)),
    "Channel Box": ("OpenChannelBox", ("ChannelBoxLayerEditor",)),
    "Attribute Editor": ("AttributeEditor", ("AttributeEditor",)),
}
SKIP_MENUS = {"help"}
# never run: online / browser items, quitting, the OS file browser, things that wipe prefs
SKIP_RE = re.compile(r"(help|tutorial|learning|what's new|autodesk|online|web|home page|community|forum|"
                     r"search|feedback|about|documentation|reference$|ask the|marketplace|download|"
                     r"exit|quit|reset.*preferences|restore.*default)", re.I)


def setup_scene():
    cmds.file(new=True, force=True)
    sph = cmds.polySphere(name="probeSphere")[0]
    cmds.setKeyframe(sph, attribute="translateX", t=1, v=0)
    cmds.setKeyframe(sph, attribute="translateX", t=10, v=5)
    cmds.setKeyframe(sph, attribute="rotateY", t=1, v=0)
    cmds.setKeyframe(sph, attribute="rotateY", t=10, v=90)
    cmds.select(sph)
    return sph


def open_editor(name):
    opener, keys = EDITORS[name]
    before_m = set(cmds.lsUI(menus=True, long=True) or [])
    w0, wc0 = visible_windows(), visible_wcs()
    try:
        mel.eval(opener)
    except Exception:
        pass
    _idle(25)
    after = cmds.lsUI(menus=True, long=True) or []
    menus = [m for m in after if any(k in m for k in keys)]
    for _ in range(4):          # a newly opened editor builds its menu bar on later idles (UV / Shape Editor)
        if menus:
            break
        time.sleep(1.0)
        _idle(25)
        after = cmds.lsUI(menus=True, long=True) or []
        menus = [m for m in after if any(k in m for k in keys)]
    if not menus:
        menus = [m for m in after if m not in before_m]
    tops = sorted(set(visible_windows() - w0) | set(visible_wcs() - wc0))
    allm = set(after)
    # submenus are menus too (lsUI): walk only the menu-bar menus, the walk reaches their submenus
    menus = [m for m in menus if m.rsplit("|", 1)[0] not in allm]
    return menus, tops


def _menu_label(m):
    try:
        return (cmds.menu(m, q=True, label=True) or "").strip()
    except Exception:
        return ""


def cmds_walk(menu, prefix, out, depth=0):
    """{path: {"cmd": command, "box": option-box command or None, "check": bool}} of a maya.cmds menu."""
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
                if last is not None and last in out:
                    out[last]["box"] = cmds.menuItem(full, q=True, command=True)
                continue
            label = cmds.menuItem(full, q=True, label=True) or it
            path = "%s/%s" % (prefix, label)
            last = path
            if cmds.menuItem(full, q=True, subMenu=True):
                _post(cmds.menuItem(full, q=True, postMenuCommand=True))
                cmds_walk(full, path, out, depth + 1)
                last = None
                continue
            out.setdefault(path, {"cmd": cmds.menuItem(full, q=True, command=True), "box": None,
                                  "check": bool(cmds.menuItem(full, q=True, isCheckBox=True)
                                                or cmds.menuItem(full, q=True, isRadioButton=True)),
                                  "ui": full})
        except Exception:
            continue


def _qwidget(name, is_window):
    from maya import OpenMayaUI as omui
    from PySide6 import QtWidgets
    from shiboken6 import wrapInstance
    ptr = omui.MQtUtil.findWindow(name) if is_window else omui.MQtUtil.findControl(name)
    if not ptr:
        ptr = omui.MQtUtil.findControl(name) or omui.MQtUtil.findLayout(name)
    return wrapInstance(int(ptr), QtWidgets.QWidget) if ptr else None


def qt_menubars(tops):
    from PySide6 import QtWidgets
    bars = []
    for t in tops:
        w = _qwidget(t, cmds.window(t, exists=True))
        if w is None:
            continue
        for mb in w.findChildren(QtWidgets.QMenuBar):
            if mb.isVisibleTo(w) and mb not in bars:
                bars.append(mb)
    return bars


def _clean(t):
    return re.sub(r"&(?!&)", "", t or "").replace("&&", "&").strip()


def qt_walk(menu, prefix, out, depth=0):
    """Qt-built menus: {path: {"action": QAction, "box": QAction or None}}. Maya draws an option box as its own
    action right after the item (no text, or the item's text, with an option-box icon / property)."""
    if depth > 6 or menu is None:
        return
    try:
        menu.aboutToShow.emit()
    except Exception:
        pass
    last = None
    for a in menu.actions():
        if a.isSeparator():
            continue
        text = _clean(a.text())
        is_box = bool(a.property("optionBox")) or (not text and last is not None) or \
            (last is not None and text == last.rsplit("/", 1)[-1] and a.menu() is None and
             "option" in (a.objectName() or "").lower())
        if is_box and last is not None and last in out:
            out[last]["box"] = a
            continue
        if not text:
            continue
        path = "%s/%s" % (prefix, text)
        if a.menu() is not None:
            qt_walk(a.menu(), path, out, depth + 1)
            last = None
            continue
        out.setdefault(path, {"action": a, "box": None, "check": a.isCheckable()})
        last = path


def discover(name):
    """All menu items of editor ``name``: {path: entry} (cmds entries and Qt entries)."""
    menus, tops = open_editor(name)
    items = {}
    for m in menus:
        lab = _menu_label(m)
        if not lab or lab.lower() in SKIP_MENUS:
            continue
        try:
            cmds_walk(m, "%s/%s" % (name, lab), items)
        except Exception:
            pass
    if not items or name in ("UV Editor", "Shape Editor"):
        for mb in qt_menubars(tops):
            for a in mb.actions():
                lab = _clean(a.text())
                if not lab or lab.lower() in SKIP_MENUS or a.menu() is None:
                    continue
                qt_walk(a.menu(), "%s/%s" % (name, lab), items)
    return items, tops


def close_new(base_w, base_wc):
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


def run_entry(name, path, kind, entry, base_w, base_wc):
    rec = {"path": path, "kind": kind, "editor": name}
    target = entry.get("box") if kind == "option" else (entry.get("action") or entry.get("cmd"))
    if "action" in entry and kind == "item":
        target = entry["action"]
    rec["command"] = _text(target) if not hasattr(target, "trigger") else "qt:" + _clean(getattr(target, "text", lambda: "")())
    ctx0 = cmds.currentCtx()
    w0, wc0 = visible_windows(), visible_wcs()
    if "OptionBoxWindow" in w0:
        cmds.deleteUI("OptionBoxWindow")
        w0 = visible_windows()
    try:
        if hasattr(target, "trigger"):
            target.trigger()
        elif callable(target):
            target()
        elif target:
            mel.eval(target)
        else:
            rec["status"] = "no command"
            return rec
    except Exception as ex:
        rec["error"] = str(ex).strip()[:300]
    _idle(6)
    if cmds.currentCtx() != ctx0:
        time.sleep(0.4)
        _idle(15)
    new_w = sorted(visible_windows() - w0)
    new_wc = sorted(visible_wcs() - wc0)
    new_w = [w for w in new_w if w not in new_wc]
    base = safe_name(path) + ("_box" if kind == "option" else "")
    rec["windows"] = [dump_ui(w, "window", "%s_%d.png" % (base, i)) for i, w in enumerate(new_w)]
    rec["windows"] += [dump_ui(w, "workspaceControl", "%s_wc%d.png" % (base, i)) for i, w in enumerate(new_wc)]
    ctx1 = cmds.currentCtx()
    if ctx1 != ctx0:
        rec["tool"] = ctx_info(ctx1)
        try:
            mel.eval("toolPropertyWindow -inMainWindow true")
            _idle(15)
            if cmds.workspaceControl("ToolSettings", exists=True):
                rec["tool"]["settings"] = _ns["qt_texts"]("ToolSettings", False)
        except Exception as ex:
            rec["tool"]["settings_error"] = str(ex)[:200]
    rec["status"] = "window" if rec["windows"] else ("tool" if "tool" in rec else "nothing visible")
    for w in new_w:
        try:
            cmds.deleteUI(w, window=True)
        except Exception:
            pass
    for w in new_wc:
        try:
            cmds.workspaceControl(w, e=True, close=True)
        except Exception:
            pass
    try:
        cmds.setToolTo("selectSuperContext")
    except Exception:
        pass
    return rec


# --- the persistent-session API (run_maya_session.py): prepare(), next_target(), one(target) ----------------------

_S = {}


def _dialogs():
    try:
        import maya_session_boot
        return maya_session_boot.DIALOGS
    except ImportError:
        return []


def prepare():
    res_path = os.path.join(OUT, "maya_editors.jsonl")
    done = set()
    if os.path.exists(res_path):
        for ln in open(res_path):
            try:
                r = json.loads(ln)
                done.add((r["path"], r["kind"]))
            except ValueError:
                pass
    _idle()
    for w in visible_wcs() - _ns["KEEP_WCS"]:
        try:
            cmds.workspaceControl(w, e=True, close=True)
        except Exception:
            pass
    _idle()
    menus_path = os.path.join(OUT, "maya_editor_menus.json")
    _S.update(res=res_path, done=done, base_w=visible_windows(), base_wc=visible_wcs(), menus_path=menus_path,
              seen=json.load(open(menus_path)) if os.path.exists(menus_path) else {},
              editors=[e for e in os.environ.get("UIREC_EDITORS", "").split(",") if e] or list(EDITORS),
              name=None, items={}, tops=[], queue=[])


def _open_next_editor():
    name = _S["editors"].pop(0)
    setup_scene()
    items, tops = discover(name)
    _S["seen"][name] = {"tops": tops, "items": {p: {"box": e.get("box") is not None, "check": bool(e.get("check")),
                                                     "cmd": _text(e.get("cmd")) if "cmd" in e else "qt"}
                                                 for p, e in items.items()}}
    with open(_S["menus_path"], "w") as f:
        json.dump(_S["seen"], f, indent=1, sort_keys=True)
    close_new(_S["base_w"] | set(tops), _S["base_wc"] | set(tops))
    queue = []
    for p, e in items.items():
        if SKIP_RE.search(p.split("/", 1)[1]):
            continue
        if e.get("check") and e.get("box") is None:
            continue        # a check / radio item: an editor display toggle, it opens nothing
        for kind in ("item", "option") if e.get("box") is not None else ("item",):
            if (p, kind) not in _S["done"]:
                queue.append({"path": p, "kind": kind, "editor": name})
    _S.update(name=name, items=items, tops=tops, queue=queue)


def next_target():
    """Write the next target to UIREC_OUT/next.json (null when every editor is done)."""
    _S["queue"] = [q for q in _S["queue"] if (q["path"], q["kind"]) not in _S["done"]]
    while not _S["queue"] and _S["editors"]:
        close_new(_S["base_w"], _S["base_wc"])
        _open_next_editor()
    nxt = _S["queue"][0] if _S["queue"] else None
    if nxt is None:
        close_new(_S["base_w"], _S["base_wc"])
    with open(os.path.join(OUT, "next.json"), "w") as f:
        json.dump(nxt, f)


def one(tjson):
    t = json.loads(tjson)
    if (t["path"], t["kind"]) in _S["done"]:
        return        # the command port may hand the same code over twice: run each target once
    if _S["queue"] and _S["queue"][0]["path"] == t["path"] and _S["queue"][0]["kind"] == t["kind"]:
        _S["queue"].pop(0)
    name, p, kind = t["editor"], t["path"], t["kind"]
    n_dialogs = len(_dialogs())
    try:
        if name != _S["name"]:
            _S["editors"].insert(0, name)
            _open_next_editor()
            _S["queue"] = [q for q in _S["queue"] if (q["path"], q["kind"]) != (p, kind)]
        setup_scene()
        tops = _S["tops"]
        if not all(x in visible_windows() or x in visible_wcs() for x in tops):
            items, tops = discover(name)        # an item closed the editor: open it again
            _S.update(items=items, tops=tops)
            close_new(_S["base_w"] | set(tops), _S["base_wc"] | set(tops))
        e = _S["items"].get(p)
        if e is None:
            rec = {"path": p, "kind": kind, "editor": name, "status": "not in menus"}
        else:
            rec = run_entry(name, p, kind, e, _S["base_w"], _S["base_wc"])
    except Exception:
        rec = {"path": p, "kind": kind, "editor": name, "status": "recorder error",
               "error": traceback.format_exc()[-600:]}
    modal = _dialogs()[n_dialogs:]
    if modal:
        rec["modal"] = modal          # dialogs the session's Qt timer recorded and cancelled
        if rec.get("status") == "nothing visible":
            rec["status"] = "modal dialog"
    rec["date"] = time.strftime("%Y-%m-%d %H:%M")
    with open(_S["res"], "a") as f:
        f.write(json.dumps(rec, default=str) + "\n")
    _S["done"].add((p, kind))
    close_new(_S["base_w"] | set(_S["tops"]), _S["base_wc"] | set(_S["tops"]))


def main():
    prepare()
    while True:
        next_target()
        nxt = json.load(open(os.path.join(OUT, "next.json")))
        if nxt is None:
            break
        with open(os.path.join(OUT, "progress.txt"), "w") as f:
            f.write("%s\t%s\t%f\n" % (nxt["path"], nxt["kind"], time.time()))
        one(json.dumps(nxt))
    with open(os.path.join(OUT, "progress.txt"), "w") as f:
        f.write("DONE\n")


def run():
    try:
        main()
    except Exception:
        with open(os.path.join(OUT, "error.txt"), "w") as f:
            f.write(traceback.format_exc())
    if os.environ.get("UIREC_NO_QUIT") != "1":
        cmds.quit(force=True)


if os.environ.get("UIREC_NO_AUTORUN") != "1":
    cmds.evalDeferred(run, lowestPriority=True)
