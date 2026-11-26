"""Display > Polygons > Standard Edges (polyOptions allEdges=True): shape attribute displayEdges."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Polygons/Standard Edges']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shape = cmds.listRelatives(a, shapes=True)[0]
cmds.polyOptions(a, softEdge=True)
cmds.polyOptions(a, allEdges=True)
out_attr = cmds.getAttr(shape + ".displayEdges")
