"""Hypershade > Edit > Delete All by Type > Textures (delete ls -textures)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Delete All by Type/Textures']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("lambert", asShader=True, n="mat")
f1 = cmds.shadingNode("file", asTexture=True, n="tex1")
f2 = cmds.shadingNode("checker", asTexture=True, n="tex2")
cmds.connectAttr(f1 + ".outColor", m + ".color")
l1 = cmds.pointLight(n="pl1")
l2 = cmds.directionalLight(n="dl1")
cam = cmds.camera(n="cam1")[0]
cmds.delete(cmds.ls(textures=True))
out_tex = cmds.ls(textures=True)
out_mat = sorted(cmds.ls(materials=True))
