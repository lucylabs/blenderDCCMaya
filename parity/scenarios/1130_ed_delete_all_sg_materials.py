"""Edit > Delete All by Type > Shading Groups and Materials: two assigned materials and one unassigned."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Shading Groups and Materials']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
s = cmds.polySphere(n="ball")[0]
for obj, kind in ((c, "blinn"), (s, "phong")):
    m = cmds.shadingNode(kind, asShader=True, n=kind + "Mat")
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n=kind + "SG")
    cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
    cmds.sets(obj, e=True, forceElement=sg)
cmds.shadingNode("lambert", asShader=True, n="spareMat")
mel.eval("DeleteAllShadingGroupsAndMaterials")
out_mats = sorted(cmds.ls(materials=True))
out_sgs = sorted(cmds.ls(type="shadingEngine"))
out_box_sg = cmds.listConnections(cmds.listRelatives(c, shapes=True)[0], type="shadingEngine")
