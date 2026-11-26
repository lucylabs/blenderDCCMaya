"""AOV light groups and Cryptomatte: lights' aiAov (light group names), addAOV with lightGroups / lightGroupsList, crypto_object / crypto_material AOVs (the cryptomatte shader MtoA connects), AOV defaultValue shader."""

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
import mtoa.utils
key, ktr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
fill, ftr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
cmds.setAttr(key + ".aiAov", "key", type="string")
cmds.setAttr(fill + ".aiAov", "fill", type="string")
iface = mtoa.aovs.AOVInterface()
d = iface.addAOV("diffuse")
cmds.setAttr(d.node + ".lightGroups", True)
s = iface.addAOV("specular")
cmds.setAttr(s.node + ".lightGroupsList", "key fill", type="string")
c1 = iface.addAOV("crypto_object")
c2 = iface.addAOV("crypto_material")
out_aovs = [[a.name, a.node, a.index] for a in iface.getAOVs()]
out_crypto = {n: [cmds.getAttr(n + ".type"), cmds.listConnections(n, c=True, p=True)] for n in (c1.node, c2.node)}
out_values = [cmds.getAttr(d.node + ".lightGroups"), cmds.getAttr(s.node + ".lightGroupsList"),
              cmds.getAttr(key + ".aiAov"), cmds.getAttr(fill + ".aiAov")]
out_nodes = sorted(cmds.ls(type=["aiAOV", "cryptomatte", "aiAOVFilter", "aiAOVDriver"]))
