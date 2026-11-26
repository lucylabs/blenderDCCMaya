"""Mesh Display > Color Material Channel > None (polyOptions -colorMaterialChannel none) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Color Material Channel/None']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(colorMaterialChannel="none")
out_c = cmds.getAttr(shp + ".displayColorChannel")
out_dc = cmds.getAttr(shp + ".displayColors")
