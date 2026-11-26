"""Arnold aiReadFloat, aiReadInt, aiReadRGB, aiReadRGBA, aiWriteColor, aiWriteFloat, aiWriteInt, aiWriteRgba, aiWriteVector, cryptomatte: shadingNode -asUtility; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiReadFloat", asUtility=True)
out_aiReadFloat = node_table(n)
out_aiReadFloat["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiReadInt", asUtility=True)
out_aiReadInt = node_table(n)
out_aiReadInt["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiReadRGB", asUtility=True)
out_aiReadRGB = node_table(n)
out_aiReadRGB["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiReadRGBA", asUtility=True)
out_aiReadRGBA = node_table(n)
out_aiReadRGBA["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiWriteColor", asUtility=True)
out_aiWriteColor = node_table(n)
out_aiWriteColor["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiWriteFloat", asUtility=True)
out_aiWriteFloat = node_table(n)
out_aiWriteFloat["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiWriteInt", asUtility=True)
out_aiWriteInt = node_table(n)
out_aiWriteInt["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiWriteRgba", asUtility=True)
out_aiWriteRgba = node_table(n)
out_aiWriteRgba["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiWriteVector", asUtility=True)
out_aiWriteVector = node_table(n)
out_aiWriteVector["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("cryptomatte", asUtility=True)
out_cryptomatte = node_table(n)
out_cryptomatte["selection"] = cmds.ls(sl=True)
