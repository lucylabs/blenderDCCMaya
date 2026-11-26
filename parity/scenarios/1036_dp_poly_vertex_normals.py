"""Display > Polygons > Vertex Normals (polyOptions displayNormal=True, point=True): shape attribute normalType."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Polygons/Vertex Normals']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shape = cmds.listRelatives(a, shapes=True)[0]
cmds.polyOptions(a, displayNormal=True, point=True)
out_attr = cmds.getAttr(shape + ".normalType")
