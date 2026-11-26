"""Mesh Display > Material Blend Setting > Modulate 2x (polyOptions -materialBlend modulate2x) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Material Blend Setting/Modulate 2x']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(materialBlend="modulate2x")
out_mb = cmds.getAttr(shp + ".materialBlend")
