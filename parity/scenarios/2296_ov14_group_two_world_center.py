"""Edit > Group (group -world) of two children, pivot then centred (xform -cp)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Group', 'Modify/Center Pivot']}

import maya.cmds as cmds

g = cmds.group(empty=True, n="grp")
a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.parent(a, c, g)
cmds.move(1, 0, 0, a)
cmds.move(0, 2, 0, c)
g2 = cmds.group(a, c, world=True, n="g2")
cmds.xform(g2, centerPivots=True)
out_rp = cmds.xform(g2, q=True, ws=True, rp=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
