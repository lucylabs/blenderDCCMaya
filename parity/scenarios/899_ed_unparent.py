"""Edit > Unparent (parent -world) of a child under a moved, rotated group: world pose kept."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Unparent']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
g = cmds.group(c, n="grp")
cmds.move(2, 1, 0, g)
cmds.rotate(0, 45, 0, g)
out_res = cmds.parent(c, world=True)
