"""Arnold aiAOV, aiAOVDriver, aiAOVFilter, aiLookSwitch, aiOptions: createNode; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.createNode("aiAOV")
out_aiAOV = node_table(n)
out_aiAOV["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiAOVDriver")
out_aiAOVDriver = node_table(n)
out_aiAOVDriver["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiAOVFilter")
out_aiAOVFilter = node_table(n)
out_aiAOVFilter["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiLookSwitch")
out_aiLookSwitch = node_table(n)
out_aiLookSwitch["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiOptions")
out_aiOptions = node_table(n)
out_aiOptions["selection"] = cmds.ls(sl=True)
