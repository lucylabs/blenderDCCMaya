"""Texturing > Delete Texture Reference Object (DeleteTextureReferenceObject) of a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Texturing/Delete Texture Reference Object']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
mel.eval("CreateTextureReferenceObject")
cmds.select(b)
mel.eval("DeleteTextureReferenceObject")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_c = cmds.listConnections(shp + ".referenceObject")
