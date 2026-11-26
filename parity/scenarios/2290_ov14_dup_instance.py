"""Edit > Duplicate Special (Geometry type Instance: instance) of a cube, moved: the shapes are shared."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Duplicate Special']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
d = cmds.instance(b)[0]
cmds.move(3, 0, 0, d)
out_d = d
out_p = cmds.listRelatives(shp, allParents=True)
