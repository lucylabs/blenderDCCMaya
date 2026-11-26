"""Arnold aiMotionVector, aiOslShader, aiRoundCorners, aiShuffle, aiSpaceTransform, aiStateFloat, aiStateInt, aiStateVector: shadingNode -asUtility; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiMotionVector", asUtility=True)
out_aiMotionVector = node_table(n)
out_aiMotionVector["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiOslShader", asUtility=True)
out_aiOslShader = node_table(n)
out_aiOslShader["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiRoundCorners", asUtility=True)
out_aiRoundCorners = node_table(n)
out_aiRoundCorners["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiShuffle", asUtility=True)
out_aiShuffle = node_table(n)
out_aiShuffle["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiSpaceTransform", asUtility=True)
out_aiSpaceTransform = node_table(n)
out_aiSpaceTransform["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiStateFloat", asUtility=True)
out_aiStateFloat = node_table(n)
out_aiStateFloat["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiStateInt", asUtility=True)
out_aiStateInt = node_table(n)
out_aiStateInt["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiStateVector", asUtility=True)
out_aiStateVector = node_table(n)
out_aiStateVector["selection"] = cmds.ls(sl=True)
