"""Display > Polygons > Edge Width... (polyOptions -sizeBorder 4) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Polygons/Edge Width...']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(sizeBorder=4)
out_v = cmds.polyOptions(b, q=True, sizeBorder=True)
