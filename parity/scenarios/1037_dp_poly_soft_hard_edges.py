"""Display > Polygons > Soft/Hard Edges (polyOptions softEdge=True): shape attribute displayEdges."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Polygons/Soft/Hard Edges']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shape = cmds.listRelatives(a, shapes=True)[0]
cmds.polyOptions(a, softEdge=True)
out_attr = cmds.getAttr(shape + ".displayEdges")
