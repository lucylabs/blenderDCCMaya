"""Arnold aiFacingRatio, aiUserDataBool, aiUserDataColor, aiUserDataFloat, aiUserDataInt, aiUserDataString, aiUserDataVec2, aiUserDataVector: shadingNode -asUtility; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiFacingRatio", asUtility=True)
out_aiFacingRatio = node_table(n)
out_aiFacingRatio["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiUserDataBool", asUtility=True)
out_aiUserDataBool = node_table(n)
out_aiUserDataBool["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiUserDataColor", asUtility=True)
out_aiUserDataColor = node_table(n)
out_aiUserDataColor["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiUserDataFloat", asUtility=True)
out_aiUserDataFloat = node_table(n)
out_aiUserDataFloat["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiUserDataInt", asUtility=True)
out_aiUserDataInt = node_table(n)
out_aiUserDataInt["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiUserDataString", asUtility=True)
out_aiUserDataString = node_table(n)
out_aiUserDataString["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiUserDataVec2", asUtility=True)
out_aiUserDataVec2 = node_table(n)
out_aiUserDataVec2["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiUserDataVector", asUtility=True)
out_aiUserDataVector = node_table(n)
out_aiUserDataVector["selection"] = cmds.ls(sl=True)
