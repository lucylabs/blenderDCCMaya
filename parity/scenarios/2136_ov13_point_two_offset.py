"""Constrain > Point (pointConstraint -offset 1 0 0, two targets, weight 0.25 on the second)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/Point']}

import maya.cmds as cmds

a = cmds.polyCube(n="a")[0]
t1 = cmds.spaceLocator(n="t1")[0]
t2 = cmds.spaceLocator(n="t2")[0]
cmds.move(2, 3, 1, t1)
cmds.move(-1, 0, 4, t2)
cmds.rotate(20, 40, 0, t1)
cmds.pointConstraint(t1, t2, a, offset=(1, 0, 0))
cmds.pointConstraint(t2, a, e=True, weight=0.25)
out_t = cmds.xform(a, q=True, ws=True, t=True)
out_r = cmds.xform(a, q=True, ws=True, ro=True)
