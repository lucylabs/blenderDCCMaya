"""Hypershade > Edit > Delete All by Type > Cameras and Image Planes (the non-startup cameras)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Delete All by Type/Cameras and Image Planes']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("lambert", asShader=True, n="mat")
f1 = cmds.shadingNode("file", asTexture=True, n="tex1")
f2 = cmds.shadingNode("checker", asTexture=True, n="tex2")
cmds.connectAttr(f1 + ".outColor", m + ".color")
l1 = cmds.pointLight(n="pl1")
l2 = cmds.directionalLight(n="dl1")
cam = cmds.camera(n="cam1")[0]
cams = [c for c in cmds.ls(cameras=True) if not cmds.camera(c, q=True, startupCamera=True)]
cmds.delete(cmds.listRelatives(cams, parent=True))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
