"""Modify > Freeze Transformations (makeIdentity -apply -rotate) of a rotated group: the children compensated."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Freeze Transformations']}

import maya.cmds as cmds

g = cmds.group(empty=True, n="grp")
a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.parent(a, c, g)
cmds.move(1, 0, 0, a)
cmds.move(0, 2, 0, c)
cmds.rotate(0, 30, 0, g)
cmds.makeIdentity(g, apply=True, rotate=True)
out_r = [cmds.getAttr(n + ".rotate") for n in (g, a, c)]
out_ws = cmds.xform(a, q=True, ws=True, t=True)
