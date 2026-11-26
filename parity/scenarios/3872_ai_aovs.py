"""Arnold > AOVs: mtoa.aovs AOVInterface addAOV diffuse / specular / N (vector) / Z, getAOVs, aiAOV_* nodes with driver / filter connections into defaultArnoldRenderOptions.aovList, removeAOV."""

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
import mtoa.aovs

mtoa.core.createOptions()
iface = mtoa.aovs.AOVInterface()
made = [iface.addAOV("diffuse"), iface.addAOV("specular"), iface.addAOV("N", aovType="vector"), iface.addAOV("Z")]
out_made = [[a.name, a.node, a.index] for a in made]
out_aovs = [[a.name, a.node] for a in iface.getAOVs()]
out_nodes = sorted(cmds.ls(type="aiAOV"))
out_tables = {n: node_table(n) for n in out_nodes}
out_list = cmds.listConnections("defaultArnoldRenderOptions.aovList", c=True, p=True)
iface.removeAOV("specular")
out_after = [sorted(cmds.ls(type="aiAOV")), cmds.getAttr("defaultArnoldRenderOptions.aovList", mi=True),
             [a.name for a in iface.getAOVs()]]
