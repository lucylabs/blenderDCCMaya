"""Edit > Group, Group Under Parent (group -p) under a rotated null."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Group']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.move(1, 1, 0, c)
p = cmds.group(empty=True, n="null1")
cmds.rotate(0, 90, 0, p)
g = cmds.group(c, parent=p, n="inner")
out_parent = cmds.listRelatives(g, parent=True)
out_ws = cmds.xform(c, q=True, ws=True, t=True)
