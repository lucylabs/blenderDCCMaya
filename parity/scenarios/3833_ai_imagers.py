"""Arnold aiImagerColorCorrect, aiImagerColorCurves, aiImagerDenoiserNoice, aiImagerDenoiserOidn, aiImagerDenoiserOptix, aiImagerExposure, aiImagerInference, aiImagerLensEffects, aiImagerLightMixer, aiImagerOverlay, aiImagerShader, aiImagerTonemap, aiImagerWhiteBalance: createNode; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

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
n = cmds.createNode("aiImagerColorCorrect")
out_aiImagerColorCorrect = node_table(n)
out_aiImagerColorCorrect["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerColorCurves")
out_aiImagerColorCurves = node_table(n)
out_aiImagerColorCurves["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerDenoiserNoice")
out_aiImagerDenoiserNoice = node_table(n)
out_aiImagerDenoiserNoice["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerDenoiserOidn")
out_aiImagerDenoiserOidn = node_table(n)
out_aiImagerDenoiserOidn["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerDenoiserOptix")
out_aiImagerDenoiserOptix = node_table(n)
out_aiImagerDenoiserOptix["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerExposure")
out_aiImagerExposure = node_table(n)
out_aiImagerExposure["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerInference")
out_aiImagerInference = node_table(n)
out_aiImagerInference["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerLensEffects")
out_aiImagerLensEffects = node_table(n)
out_aiImagerLensEffects["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerLightMixer")
out_aiImagerLightMixer = node_table(n)
out_aiImagerLightMixer["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerOverlay")
out_aiImagerOverlay = node_table(n)
out_aiImagerOverlay["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerShader")
out_aiImagerShader = node_table(n)
out_aiImagerShader["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerTonemap")
out_aiImagerTonemap = node_table(n)
out_aiImagerTonemap["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.createNode("aiImagerWhiteBalance")
out_aiImagerWhiteBalance = node_table(n)
out_aiImagerWhiteBalance["selection"] = cmds.ls(sl=True)
