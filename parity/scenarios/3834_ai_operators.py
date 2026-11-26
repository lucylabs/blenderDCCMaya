"""Arnold aiCollection, aiDisable, aiIncludeGraph, aiMaterialx, aiMerge, aiSetParameter, aiSetTransform, aiStringReplace, aiSwitchOperator: createNode; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.createNode("aiCollection")
out_aiCollection = node_table(n)
out_aiCollection["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiDisable")
out_aiDisable = node_table(n)
out_aiDisable["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiIncludeGraph")
out_aiIncludeGraph = node_table(n)
out_aiIncludeGraph["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiMaterialx")
out_aiMaterialx = node_table(n)
out_aiMaterialx["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiMerge")
out_aiMerge = node_table(n)
out_aiMerge["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiSetParameter")
out_aiSetParameter = node_table(n)
out_aiSetParameter["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiSetTransform")
out_aiSetTransform = node_table(n)
out_aiSetTransform["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiStringReplace")
out_aiStringReplace = node_table(n)
out_aiStringReplace["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiSwitchOperator")
out_aiSwitchOperator = node_table(n)
out_aiSwitchOperator["selection"] = cmds.ls(sl=True)
