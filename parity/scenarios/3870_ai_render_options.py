"""Arnold render settings nodes (mtoa.core.createOptions, what opening Render Settings with Arnold does): defaultArnoldRenderOptions / Driver / DisplayDriver / Filter / Denoiser tables and connections."""
PARITY = {'accepted': "currentRenderer: headless mayapy keeps mayaSoftware, the kit's default is the viewport renderer (accepted difference, CLAUDE.md)", 'accepted_skip': {'outputs': ['out_renderer']}}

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

import mtoa.core

before = set(cmds.ls())
mtoa.core.createOptions()
out_new = sorted(set(cmds.ls()) - before)
out_tables = {n: node_table(n) for n in ("defaultArnoldRenderOptions", "defaultArnoldDriver",
                                          "defaultArnoldDisplayDriver", "defaultArnoldFilter",
                                          "defaultArnoldDenoiser")}
out_renderer = cmds.getAttr("defaultRenderGlobals.currentRenderer")
