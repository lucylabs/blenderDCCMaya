"""Modify > Match Transformations > Match Pivots (matchTransform -piv) of a cube to a sphere with a moved pivot."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Modify/Match Transformations/Match Pivots']}

import maya.cmds as cmds

s = cmds.polySphere(n="ball")[0]
cmds.move(3, 0, 0, s)
cmds.xform(s, ws=True, piv=(3, 1, 1))
c = cmds.polyCube(n="box")[0]
cmds.matchTransform(c, s, piv=True)
out_rp = cmds.xform(c, q=True, ws=True, rp=True)
out_sp = cmds.xform(c, q=True, ws=True, sp=True)
