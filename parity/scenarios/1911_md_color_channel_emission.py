"""Mesh Display > Color Material Channel > Emission (polyOptions -colorMaterialChannel emission) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Color Material Channel/Emission']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(colorMaterialChannel="emission")
out_c = cmds.getAttr(shp + ".displayColorChannel")
out_dc = cmds.getAttr(shp + ".displayColors")
