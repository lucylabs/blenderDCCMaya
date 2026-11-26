"""Display > Polygons > Face Centers (polyOptions displayCenter=True): shape attribute displayCenter."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Polygons/Face Centers']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shape = cmds.listRelatives(a, shapes=True)[0]
cmds.polyOptions(a, displayCenter=True)
out_attr = cmds.getAttr(shape + ".displayCenter")
