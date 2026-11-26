"""Edit > Unparent, Preserve Position off (parent -world -relative) of a child of a moved group."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Unparent']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
g = cmds.group(c, n="grp")
cmds.move(2, 3, 0, g)
cmds.parent(c, world=True, relative=True)
out_ws = cmds.xform(c, q=True, ws=True, t=True)
