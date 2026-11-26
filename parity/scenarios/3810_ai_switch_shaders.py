"""Arnold aiRaySwitch, aiSwitch, aiPassthrough: shadingNode -asShader; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiRaySwitch", asShader=True)
out_aiRaySwitch = node_table(n)
out_aiRaySwitch["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiSwitch", asShader=True)
out_aiSwitch = node_table(n)
out_aiSwitch["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiPassthrough", asShader=True)
out_aiPassthrough = node_table(n)
out_aiPassthrough["selection"] = cmds.ls(sl=True)
