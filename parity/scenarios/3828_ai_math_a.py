"""Arnold aiAbs, aiAdd, aiAtan, aiCompare, aiCompareString, aiComplement, aiCross, aiDivide, aiDot, aiExp, aiFraction, aiIsFinite, aiLength, aiLog, aiMax: shadingNode -asUtility; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)


def node_table(n):
    """Everything listAttr / getAttr / nodeType / getClassification / listConnections say about node ``n``."""
    t = cmds.nodeType(n)
    attrs = cmds.listAttr(n) or []
    values = {}
    for a in attrs:
        if "." in a:
            continue
        try:
            values[a] = [cmds.getAttr(n + "." + a, type=True), cmds.getAttr(n + "." + a)]
        except Exception:
            values[a] = "error"
    return {"name": n, "type": t, "inherited": cmds.nodeType(n, inherited=True),
            "classification": cmds.getClassification(t), "all": attrs,
            "keyable": cmds.listAttr(n, keyable=True), "values": values,
            "connections": cmds.listConnections(n, c=True, p=True)}

cmds.file(new=True, force=True)
n = cmds.shadingNode("aiAbs", asUtility=True)
out_aiAbs = node_table(n)
out_aiAbs["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiAdd", asUtility=True)
out_aiAdd = node_table(n)
out_aiAdd["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiAtan", asUtility=True)
out_aiAtan = node_table(n)
out_aiAtan["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiCompare", asUtility=True)
out_aiCompare = node_table(n)
out_aiCompare["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiCompareString", asUtility=True)
out_aiCompareString = node_table(n)
out_aiCompareString["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiComplement", asUtility=True)
out_aiComplement = node_table(n)
out_aiComplement["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiCross", asUtility=True)
out_aiCross = node_table(n)
out_aiCross["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiDivide", asUtility=True)
out_aiDivide = node_table(n)
out_aiDivide["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiDot", asUtility=True)
out_aiDot = node_table(n)
out_aiDot["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiExp", asUtility=True)
out_aiExp = node_table(n)
out_aiExp["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiFraction", asUtility=True)
out_aiFraction = node_table(n)
out_aiFraction["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiIsFinite", asUtility=True)
out_aiIsFinite = node_table(n)
out_aiIsFinite["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiLength", asUtility=True)
out_aiLength = node_table(n)
out_aiLength["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiLog", asUtility=True)
out_aiLog = node_table(n)
out_aiLog["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiMax", asUtility=True)
out_aiMax = node_table(n)
out_aiMax["selection"] = cmds.ls(sl=True)
