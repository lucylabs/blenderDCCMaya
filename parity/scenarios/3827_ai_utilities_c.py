"""Arnold aiTraceSet, aiUvProjection, aiUvTransform, aiVectorMap: shadingNode -asUtility; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiTraceSet", asUtility=True)
out_aiTraceSet = node_table(n)
out_aiTraceSet["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiUvProjection", asUtility=True)
out_aiUvProjection = node_table(n)
out_aiUvProjection["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiUvTransform", asUtility=True)
out_aiUvTransform = node_table(n)
out_aiUvTransform["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiVectorMap", asUtility=True)
out_aiVectorMap = node_table(n)
out_aiVectorMap["selection"] = cmds.ls(sl=True)
