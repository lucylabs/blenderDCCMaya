"""Mesh Display > Material Blend Setting > Divide (polyOptions -materialBlend divide) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Material Blend Setting/Divide']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(materialBlend="divide")
out_mb = cmds.getAttr(shp + ".materialBlend")
