"""Display > Polygons > Hard Edges (polyOptions -hardEdge) on a selected cube: the mesh display attributes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Polygons/Hard Edges']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(hardEdge=True)
out_a = {k: cmds.getAttr(shp + "." + k) for k in ('displayEdges', 'displayTriangles', 'displayNonPlanar', 'displayItemNumbers', 'displayUVs', 'uvSize')}
