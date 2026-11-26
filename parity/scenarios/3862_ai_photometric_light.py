"""Arnold > Lights > aiPhotometricLight (mtoa.utils.createLocator, the menu's call): names, shape table, defaultLightSet / light list, selection."""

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


def light_table(shape):
    tr = cmds.listRelatives(shape, parent=True)[0]
    t = node_table(shape)
    t["transform"] = tr
    t["light_sets"] = sorted(cmds.listSets(object=tr) or [])
    t["lights"] = cmds.ls(lights=True)
    return t

import mtoa.utils

out_made = mtoa.utils.createLocator("aiPhotometricLight", asLight=True)
out_sel = cmds.ls(sl=True)
out_table = light_table(cmds.ls(type="aiPhotometricLight")[0])
out_lightset = cmds.sets("defaultLightSet", q=True)
