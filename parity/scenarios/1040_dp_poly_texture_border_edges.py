"""Display > Polygons > Texture Border Edges (polyOptions displayMapBorder=True): shape attribute displayMapBorders."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Polygons/Texture Border Edges']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shape = cmds.listRelatives(a, shapes=True)[0]
cmds.polyOptions(a, displayMapBorder=True)
out_attr = cmds.getAttr(shape + ".displayMapBorders")
