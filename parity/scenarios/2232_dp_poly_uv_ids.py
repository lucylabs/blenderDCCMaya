"""Display > Polygons > Component IDs > UVs (polyOptions -displayItemNumbers 0 0 0 1) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Polygons/Component IDs/UVs']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(displayItemNumbers=(0, 0, 0, 1))
out_v = cmds.getAttr(shp + ".displayItemNumbers")
