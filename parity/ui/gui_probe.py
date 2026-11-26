"""GUI Maya probes for option defaults the UI layer found (parity/report_ui.md): does a plain menu click use the value
the option window shows? Runs each item's menu command (master/maya2027_menu_commands.json) in GUI Maya with factory
option values (scratch MAYA_APP_DIR) and writes out/gui_probe.json. Launched by run_maya_ui.py --script."""

import json
import os
import traceback

import maya.cmds as cmds
import maya.mel as mel

OUT = os.environ["UIREC_OUT"]


def probes():
    res = {}
    cmds.file(new=True, force=True)
    mel.eval("CreatePolygonPlatonic")
    sel = cmds.ls(sl=True) or cmds.ls(type="transform")
    node = (cmds.ls(type="polyPlatonic") or [None])[0]
    res["CreatePolygonPlatonic"] = {"vertices": cmds.polyEvaluate(sel[0], vertex=True) if sel else None,
                                    "subdivisions": cmds.getAttr(node + ".subdivisions") if node else None}
    cmds.file(new=True, force=True)
    c = cmds.polyCube()[0]
    cmds.select(c)
    mel.eval("Tension")
    t = cmds.ls(type="tension")
    res["Tension"] = {"smoothingStep": cmds.getAttr(t[0] + ".smoothingStep") if t else None,
                      "smoothingIterations": cmds.getAttr(t[0] + ".smoothingIterations") if t else None}
    cmds.file(new=True, force=True)
    c = cmds.polyCube()[0]
    cmds.delete(c + ".f[1]", c + ".f[3]")       # top and bottom faces: two border loops
    cmds.select(c + ".e[0:1]", c + ".e[2:3]")
    cmds.select(cmds.polyListComponentConversion(c + ".f[*]", toEdge=True, border=True) or [], r=True)
    try:
        mel.eval("BridgeEdge")
        b = cmds.ls(type="polyBridgeEdge")
        res["BridgeEdge"] = {"divisions": cmds.getAttr(b[0] + ".divisions") if b else None}
    except Exception as ex:
        res["BridgeEdge"] = {"error": str(ex)[:200]}
    return res


def run():
    try:
        data = probes()
    except Exception:
        data = {"error": traceback.format_exc()}
    data["version"] = cmds.about(version=True)
    with open(os.path.join(OUT, "gui_probe.json"), "w") as f:
        json.dump(data, f, indent=1)
    with open(os.path.join(OUT, "progress.txt"), "w") as f:
        f.write("DONE\n")
    cmds.quit(force=True)


cmds.evalDeferred(run, lowestPriority=True)
