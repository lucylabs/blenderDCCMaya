"""Edit > Unparent (parent -world -relative) of a child of a moved group."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Unparent']}

import maya.cmds as cmds

g = cmds.group(empty=True, n="grp")
a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.parent(a, c, g)
cmds.move(1, 0, 0, a)
cmds.move(0, 2, 0, c)
cmds.move(0, 0, 4, g)
cmds.parent(a, world=True, relative=True)
out_ws = cmds.xform(a, q=True, ws=True, t=True)
