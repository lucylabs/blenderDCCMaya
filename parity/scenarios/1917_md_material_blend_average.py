"""Mesh Display > Material Blend Setting > Average (polyOptions -materialBlend average) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Material Blend Setting/Average']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(materialBlend="average")
out_mb = cmds.getAttr(shp + ".materialBlend")
