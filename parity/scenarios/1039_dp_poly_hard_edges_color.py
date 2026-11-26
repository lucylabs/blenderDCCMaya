"""Display > Polygons > Hard Edges (color) (polyOptions hardEdge=True): shape attribute displayEdges."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Polygons/Hard Edges (color)']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shape = cmds.listRelatives(a, shapes=True)[0]
cmds.polyOptions(a, hardEdge=True)
out_attr = cmds.getAttr(shape + ".displayEdges")
