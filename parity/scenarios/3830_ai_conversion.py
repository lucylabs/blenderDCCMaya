"""Arnold aiColorToFloat, aiFloatToInt, aiFloatToMatrix, aiFloatToRgba, aiRgbToVector, aiRgbaToFloat, aiShaderToRgba, aiVectorToRgb: shadingNode -asUtility; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiColorToFloat", asUtility=True)
out_aiColorToFloat = node_table(n)
out_aiColorToFloat["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiFloatToInt", asUtility=True)
out_aiFloatToInt = node_table(n)
out_aiFloatToInt["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiFloatToMatrix", asUtility=True)
out_aiFloatToMatrix = node_table(n)
out_aiFloatToMatrix["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiFloatToRgba", asUtility=True)
out_aiFloatToRgba = node_table(n)
out_aiFloatToRgba["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiRgbToVector", asUtility=True)
out_aiRgbToVector = node_table(n)
out_aiRgbToVector["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiRgbaToFloat", asUtility=True)
out_aiRgbaToFloat = node_table(n)
out_aiRgbaToFloat["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiShaderToRgba", asUtility=True)
out_aiShaderToRgba = node_table(n)
out_aiShaderToRgba["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiVectorToRgb", asUtility=True)
out_aiVectorToRgb = node_table(n)
out_aiVectorToRgb["selection"] = cmds.ls(sl=True)
