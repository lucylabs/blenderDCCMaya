"""Start-up code of the ONE persistent GUI Maya session (run_maya_session.py launches Maya with it): opens a local
command port (a Unix socket, UIREC_PORT) for the host-side runner and starts a Qt timer that answers modal dialogs so
an item never blocks Maya: the dialog is recorded (class, title, texts, buttons) into ``DIALOGS`` and closed with its
Cancel / Close / No button (else rejected) - a recorder only needs to see that it opened. Public maya.cmds / PySide.
"""

import os

import maya.cmds as cmds
import maya.utils

PORT = os.environ.get("UIREC_PORT", "/tmp/claude-1000/maya_uirest.sock")
DIALOGS = []
_STATE = {"busy": False, "timer": None}
_CANCEL = ("cancel", "close", "no", "don't save", "abort", "skip")


def _describe(w, QtWidgets):
    d = {"class": type(w).__name__, "title": w.windowTitle(), "texts": [], "buttons": []}
    for c in w.findChildren(QtWidgets.QLabel):
        if c.isVisible() and c.text().strip():
            d["texts"].append(c.text().strip()[:200])
    for b in w.findChildren(QtWidgets.QAbstractButton):
        if b.isVisible() and b.text().strip():
            d["buttons"].append(b.text().replace("&", "").strip())
    return d


def _answer():
    if _STATE["busy"]:
        return
    _STATE["busy"] = True
    try:
        from PySide6 import QtWidgets
        w = QtWidgets.QApplication.activeModalWidget()
        if w is None:
            return
        d = _describe(w, QtWidgets)
        btns = [b for b in w.findChildren(QtWidgets.QPushButton) if b.isVisible() and b.isEnabled()]
        cancel = next((b for b in btns if b.text().replace("&", "").strip().lower() in _CANCEL), None)
        if cancel is not None:
            d["answer"] = "pressed %r" % cancel.text().replace("&", "")
            cancel.click()
        elif isinstance(w, QtWidgets.QDialog):
            d["answer"] = "rejected"
            w.reject()
        else:
            d["answer"] = "closed"
            w.close()
        DIALOGS.append(d)
    except Exception as ex:
        DIALOGS.append({"answer_error": repr(ex)})
    finally:
        _STATE["busy"] = False


def boot():
    from PySide6 import QtCore
    if os.path.exists(PORT):
        os.unlink(PORT)
    cmds.commandPort(name=PORT, sourceType="python", echoOutput=False)
    t = QtCore.QTimer()
    t.setInterval(400)
    t.timeout.connect(_answer)
    t.start()
    _STATE["timer"] = t


def close():
    try:
        cmds.commandPort(name=PORT, close=True)
    except Exception:
        pass
    cmds.quit(force=True)


maya.utils.executeDeferred(boot)
