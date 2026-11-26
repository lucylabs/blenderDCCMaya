"""Arnold > Lights > Mesh Light on a selected cube (mtoa.utils.createMeshLight): light_pCube1 / its shape, inMesh connection, original mesh visibility, attributes."""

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

cube = cmds.polyCube()[0]
cmds.select(cube)
out_made = mtoa.utils.createMeshLight()
out_sel = cmds.ls(sl=True)
out_table = light_table(cmds.ls(type="aiMeshLight")[0])
out_mesh_vis = cmds.getAttr("pCubeShape1.visibility")
out_children = cmds.listRelatives(cube, c=True)
