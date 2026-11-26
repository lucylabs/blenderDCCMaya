"""Mesh Display > Material Blend Setting > Subtract (polyOptions -materialBlend subtract) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Material Blend Setting/Subtract']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(materialBlend="subtract")
out_mb = cmds.getAttr(shp + ".materialBlend")
