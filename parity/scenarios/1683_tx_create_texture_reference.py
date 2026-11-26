"""Texturing > Create Texture Reference Object (CreateTextureReferenceObject) of a selected sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Texturing/Create Texture Reference Object']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.move(1, 0, 0, s)
cmds.select(s)
mel.eval("CreateTextureReferenceObject")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_ref = cmds.listConnections(cmds.listRelatives(s, shapes=True)[0] + ".referenceObject")
