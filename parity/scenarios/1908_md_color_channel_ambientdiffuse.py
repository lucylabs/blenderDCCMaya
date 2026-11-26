"""Mesh Display > Color Material Channel > Ambient+Diffuse (polyOptions -colorMaterialChannel ambientDiffuse) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Color Material Channel/Ambient+Diffuse']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(colorMaterialChannel="ambientDiffuse")
out_c = cmds.getAttr(shp + ".displayColorChannel")
out_dc = cmds.getAttr(shp + ".displayColors")
