"""Arnold aiOpenPBRSurface, aiStandard, aiHair, aiSkin, aiSky, aiVolumeCollector: shadingNode -asShader; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiOpenPBRSurface", asShader=True)
out_aiOpenPBRSurface = node_table(n)
out_aiOpenPBRSurface["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiStandard", asShader=True)
out_aiStandard = node_table(n)
out_aiStandard["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiHair", asShader=True)
out_aiHair = node_table(n)
out_aiHair["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiSkin", asShader=True)
out_aiSkin = node_table(n)
out_aiSkin["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiSky", asShader=True)
out_aiSky = node_table(n)
out_aiSky["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiVolumeCollector", asShader=True)
out_aiVolumeCollector = node_table(n)
out_aiVolumeCollector["selection"] = cmds.ls(sl=True)
