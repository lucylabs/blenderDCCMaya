"""Edit > Parent (parent -relative) of a moved cube under a rotated group: local values kept."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Parent']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.move(2, 1, 0, b)
g = cmds.group(empty=True, n="grp")
cmds.rotate(0, 45, 0, g)
cmds.parent(b, g, relative=True)
out_ws = cmds.xform(b, q=True, ws=True, t=True)
