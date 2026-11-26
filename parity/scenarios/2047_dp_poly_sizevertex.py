"""Display > Polygons > Vertex Size... (polyOptions -sizeVertex 6) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Polygons/Vertex Size...']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(sizeVertex=6)
out_v = cmds.polyOptions(b, q=True, sizeVertex=True)
