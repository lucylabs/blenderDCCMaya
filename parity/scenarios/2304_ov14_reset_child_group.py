"""Modify > Reset Transformations (makeIdentity, no apply) of a moved, rotated group with children."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Reset Transformations']}

import maya.cmds as cmds

g = cmds.group(empty=True, n="grp")
a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.parent(a, c, g)
cmds.move(1, 0, 0, a)
cmds.move(0, 2, 0, c)
cmds.move(4, 0, 0, g)
cmds.rotate(0, 90, 0, g)
cmds.makeIdentity(g)
out_ws = cmds.xform(a, q=True, ws=True, t=True)
