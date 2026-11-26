"""Display > Polygons > UV Size (polyOptions -sizeUV 6) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Polygons/UV Size...']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(sizeUV=6)
out_v = cmds.polyOptions(b, q=True, sizeUV=True)
