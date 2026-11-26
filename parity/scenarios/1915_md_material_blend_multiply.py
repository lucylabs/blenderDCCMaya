"""Mesh Display > Material Blend Setting > Multiply (polyOptions -materialBlend multiply) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Material Blend Setting/Multiply']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(materialBlend="multiply")
out_mb = cmds.getAttr(shp + ".materialBlend")
