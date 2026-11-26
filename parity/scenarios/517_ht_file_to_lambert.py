"""Hypershade: lambert assigned to a cube, file texture outColor -> lambert.color; disconnect and reconnect;
listConnections -plugs."""
PARITY = {"issues": [25, 122], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("lambert", asShader=True, n="boxMat")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="boxMatSG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
cmds.sets(cube, e=True, forceElement=sg)
f = cmds.shadingNode("file", asTexture=True, isColorManaged=True, n="boxTex")
cmds.connectAttr(f + ".outColor", m + ".color")
out_before = cmds.listConnections(m + ".color", plugs=True)
cmds.disconnectAttr(f + ".outColor", m + ".color")
out_after = cmds.listConnections(m + ".color", plugs=True)
cmds.connectAttr(f + ".outTransparency", m + ".transparency")
out_tr = cmds.listConnections(m + ".transparency", plugs=True)
out_sg = cmds.listConnections(sg + ".surfaceShader")
