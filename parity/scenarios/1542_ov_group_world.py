"""Edit > Group, Group Under World (group -world) on a child of a moved group."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Group']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
p = cmds.group(c, n="outer")
cmds.move(2, 0, 0, p)
g = cmds.group(c, world=True, n="inner")
out_parent = cmds.listRelatives(g, parent=True)
out_ws = cmds.xform(c, q=True, ws=True, t=True)
