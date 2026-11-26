"""Display > Polygons > Normals Size... (polyOptions -sizeNormal 0.8) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Polygons/Normals Size...']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(sizeNormal=0.8)
out_v = cmds.polyOptions(b, q=True, sizeNormal=True)
