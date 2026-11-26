"""Display > Polygons > Face Normals (polyOptions displayNormal=True, facet=True): shape attribute displayNormal."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Polygons/Face Normals']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shape = cmds.listRelatives(a, shapes=True)[0]
cmds.polyOptions(a, displayNormal=True, facet=True)
out_attr = cmds.getAttr(shape + ".displayNormal")
