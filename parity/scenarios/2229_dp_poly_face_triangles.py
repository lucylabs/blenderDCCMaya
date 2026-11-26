"""Display > Polygons > Face Triangles (polyOptions -displayTriangle) on a selected cube: the mesh display attributes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Polygons/Face Triangles']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.polyOptions(displayTriangle=True)
out_a = {k: cmds.getAttr(shp + "." + k) for k in ('displayEdges', 'displayTriangles', 'displayNonPlanar', 'displayItemNumbers', 'displayUVs', 'uvSize')}
