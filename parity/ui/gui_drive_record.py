"""Record chosen scenarios in GUI Maya the way an artist runs them: through the real menus and dialogs.

Like parity/gui_record.py (same dump, writes parity/golden_gui/<name>.json), plus:
- a dialog driver: while a scenario runs, a Qt timer watches for a modal dialog; it records the dialog (title,
  texts, buttons) into the golden's ``gui_dialogs`` and answers it like an artist taking the default: a file dialog
  gets the path from DIALOG_FILES and is accepted, any other dialog gets its default button pressed;
- menu actions: ``maya.mel.eval("<runtime command>")`` of a command listed in MENU_ACTIONS triggers that editor's
  real menu item (its Qt action) instead (UV Editor menus are Qt-built; their runtime commands do nothing from a
  script).
Public maya.cmds / MEL / PySide only. Launched by run_maya_ui.py --script with UIREC_SCENARIOS="name1,name2".
"""

import json
import os
import sys
import traceback

HERE = "/DATA/lucylabs/experiments/BlenderDCC/parity"
sys.path.insert(0, HERE)

import maya.cmds as cmds  # noqa: E402
import maya.mel as mel  # noqa: E402

OUT = os.environ.get("UIREC_OUT", HERE + "/ui/out")
# runtime command -> (editor opener, menu path in that editor's menu bar)
MENU_ACTIONS = {
    "UVUnstackShells": ("TextureViewWindow", ["Modify", "Unstack Shells"]),
    "AlignUV": ("TextureViewWindow", ["Modify", "Align"]),
}
DIALOG_FILES = {"2761_hs_export_selected_network": HERE + "/files/b16/hs_export_net.ma"}
# scenario -> the button an artist presses (the dialog's own default is Cancel)
DIALOG_ANSWERS = {"2854_ref_remove_proxy": "Remove"}
_state = {"dialogs": [], "scenario": "", "timer": None, "busy": False}


def _qt():
    from PySide6 import QtCore, QtWidgets
    return QtCore, QtWidgets


def _describe(w):
    QtCore, QtWidgets = _qt()
    d = {"class": type(w).__name__, "title": w.windowTitle(), "texts": [], "buttons": []}
    for c in w.findChildren(QtWidgets.QWidget):
        if not c.isVisible():
            continue
        if isinstance(c, QtWidgets.QAbstractButton) and c.text():
            d["buttons"].append(c.text().replace("&", ""))
        elif isinstance(c, QtWidgets.QLabel) and c.text().strip():
            d["texts"].append(c.text().strip()[:200])
    return d


def _drive():
    if _state["busy"]:
        return
    _state["busy"] = True
    try:
        QtCore, QtWidgets = _qt()
        w = QtWidgets.QApplication.activeModalWidget()
        if w is None:
            return
        d = _describe(w)
        if isinstance(w, QtWidgets.QFileDialog):
            path = DIALOG_FILES.get(_state["scenario"])
            d["answer"] = "file: %s" % path
            if path:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                w.selectFile(path)
                w.accept()
            else:
                w.reject()
        else:
            btns = [b for b in w.findChildren(QtWidgets.QPushButton) if b.isVisible() and b.isEnabled()]
            want = DIALOG_ANSWERS.get(_state["scenario"])
            chosen = next((b for b in btns if want and b.text().replace("&", "") == want), None)
            default = chosen or next((b for b in btns if b.isDefault()), btns[0] if btns else None)
            if default is not None:
                d["answer"] = "pressed %s %r" % ("chosen" if chosen else "default", default.text().replace("&", ""))
                default.click()
            elif isinstance(w, QtWidgets.QDialog):
                d["answer"] = "accepted"
                w.accept()
        _state["dialogs"].append(d)
    except Exception as ex:
        _state["dialogs"].append({"driver_error": repr(ex)})
    finally:
        _state["busy"] = False


def _menu_action(opener, path):
    """The QAction at ``path`` in a menu bar of the editor ``opener`` opens."""
    QtCore, QtWidgets = _qt()
    mel.eval(opener)
    for _ in range(10):
        cmds.refresh(force=True)
        QtWidgets.QApplication.processEvents()
    for bar in QtWidgets.QApplication.instance().allWidgets():
        if not isinstance(bar, QtWidgets.QMenuBar) or not bar.isVisible():
            continue
        acts = bar.actions()
        node = None
        for i, label in enumerate(path):
            node = next((a for a in acts if a.text().replace("&", "") == label), None)
            if node is None:
                break
            if i < len(path) - 1:
                m = node.menu()
                if m is None:
                    node = None
                    break
                m.aboutToShow.emit()        # menus fill on show
                acts = m.actions()
        if node is not None:
            return node
    return None


def _patched_eval(orig):
    def ev(cmd, *a, **kw):
        word = cmd.strip().split()[0] if cmd.strip() else ""
        if word in MENU_ACTIONS and cmd.strip() == word:
            opener, path = MENU_ACTIONS[word]
            act = _menu_action(opener, path)
            if act is None:
                raise RuntimeError("menu action not found: %s" % "/".join(path))
            _state["dialogs"].append({"menu_action": "/".join(path), "via": "QAction.trigger"})
            act.trigger()
            cmds.refresh(force=True)
            return None
        return orig(cmd, *a, **kw)
    return ev


def record(names):
    import common
    import dump_maya
    QtCore, QtWidgets = _qt()
    timer = QtCore.QTimer()
    timer.setInterval(300)
    timer.timeout.connect(_drive)
    timer.start()
    _state["timer"] = timer
    out_dir = os.path.join(HERE, "golden_gui")
    version = cmds.about(version=True)
    orig = mel.eval
    for name, path in common.scenario_files(None):
        if name not in names:
            continue
        cmds.file(new=True, force=True)
        _state["scenario"], _state["dialogs"] = name, []
        if "_uve_" in name:
            mel.eval("TextureViewWindow")
            cmds.refresh(force=True)
        desc, parity = common.header(path)
        mel.eval = _patched_eval(orig)
        try:
            g, info = common.run_scenario(path)
        finally:
            mel.eval = orig
        cmds.refresh(force=True)
        try:
            data = dump_maya.dump(parity.get("dump") or ())
        except Exception as ex:
            data = {"dump_error": repr(ex)}
        data.update({"scenario": name, "description": desc, "parity": parity, "app": "maya-gui",
                     "version": version, "date": common.now(), "outputs": common.outputs(g),
                     "gui_dialogs": list(_state["dialogs"]),
                     "recorded_via": "parity/ui/gui_drive_record.py (real menus / dialogs)"})
        data.update(info)
        common.write_json(os.path.join(out_dir, name + ".json"), data)
        with open(os.path.join(OUT, "progress.txt"), "w") as f:
            f.write("%s\tscenario\t0\n" % name)
    timer.stop()


def run():
    try:
        record(set(os.environ["UIREC_SCENARIOS"].split(",")))
    except Exception:
        with open(os.path.join(OUT, "drive_error.txt"), "w") as f:
            f.write(traceback.format_exc())
    with open(os.path.join(OUT, "progress.txt"), "w") as f:
        f.write("DONE\n")
    cmds.quit(force=True)


cmds.evalDeferred(run, lowestPriority=True)
