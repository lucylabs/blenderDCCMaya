"""Arnold aiDiffuse, aiFuzz, aiRimLight, aiSpecular, aiToneZones: shadingNode -asShader; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiDiffuse", asShader=True)
out_aiDiffuse = node_table(n)
out_aiDiffuse["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiFuzz", asShader=True)
out_aiFuzz = node_table(n)
out_aiFuzz["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiRimLight", asShader=True)
out_aiRimLight = node_table(n)
out_aiRimLight["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiSpecular", asShader=True)
out_aiSpecular = node_table(n)
out_aiSpecular["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiToneZones", asShader=True)
out_aiToneZones = node_table(n)
out_aiToneZones["selection"] = cmds.ls(sl=True)
