"""Arnold aiBlackbody, aiCameraProjection, aiColorConvert, aiColorJitter, aiComplexIor, aiDistance: shadingNode -asUtility; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiBlackbody", asUtility=True)
out_aiBlackbody = node_table(n)
out_aiBlackbody["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiCameraProjection", asUtility=True)
out_aiCameraProjection = node_table(n)
out_aiCameraProjection["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiColorConvert", asUtility=True)
out_aiColorConvert = node_table(n)
out_aiColorConvert["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiColorJitter", asUtility=True)
out_aiColorJitter = node_table(n)
out_aiColorJitter["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiComplexIor", asUtility=True)
out_aiComplexIor = node_table(n)
out_aiComplexIor["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiDistance", asUtility=True)
out_aiDistance = node_table(n)
out_aiDistance["selection"] = cmds.ls(sl=True)
