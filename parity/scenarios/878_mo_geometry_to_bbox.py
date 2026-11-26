"""Modify > Convert > Geometry to Bounding Box (geomToBBox -single, suffix _BBox) on a sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Convert/Geometry to Bounding Box']}

import maya.cmds as cmds

s = cmds.polySphere(n="ball")[0]
cmds.move(1, 2, 3, s)
cmds.geomToBBox(s, nameSuffix="_BBox", single=True, shaderColor=(0.5, 0.5, 0.5))
out_box = cmds.ls(sl=True)
out_bb = cmds.exactWorldBoundingBox(out_box[0])
