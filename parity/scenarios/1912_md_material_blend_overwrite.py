"""Mesh Display > Material Blend Setting > Overwrite (polyOptions -materialBlend overwrite) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Material Blend Setting/Overwrite']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(materialBlend="add")
cmds.polyOptions(materialBlend="overwrite")
out_mb = cmds.getAttr(shp + ".materialBlend")
