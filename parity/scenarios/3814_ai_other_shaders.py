"""Arnold aiClipGeo, aiAxfShader, aiMaterialXShader, aiGaussianSplatShader: shadingNode -asShader; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.shadingNode("aiClipGeo", asShader=True)
out_aiClipGeo = node_table(n)
out_aiClipGeo["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiAxfShader", asShader=True)
out_aiAxfShader = node_table(n)
out_aiAxfShader["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiMaterialXShader", asShader=True)
out_aiMaterialXShader = node_table(n)
out_aiMaterialXShader["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiGaussianSplatShader", asShader=True)
out_aiGaussianSplatShader = node_table(n)
out_aiGaussianSplatShader["selection"] = cmds.ls(sl=True)
