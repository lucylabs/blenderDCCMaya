"""Arnold aiBarndoor, aiGobo, aiLightDecay, aiLightBlocker: createNode; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.createNode("aiBarndoor")
out_aiBarndoor = node_table(n)
out_aiBarndoor["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiGobo")
out_aiGobo = node_table(n)
out_aiGobo["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiLightDecay")
out_aiLightDecay = node_table(n)
out_aiLightDecay["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiLightBlocker")
out_aiLightBlocker = node_table(n)
out_aiLightBlocker["selection"] = cmds.ls(sl=True)
