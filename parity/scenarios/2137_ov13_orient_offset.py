"""Constrain > Orient (orientConstraint -offset 0 45 0) to a rotated locator."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/Orient']}

import maya.cmds as cmds

a = cmds.polyCube(n="a")[0]
t1 = cmds.spaceLocator(n="t1")[0]
t2 = cmds.spaceLocator(n="t2")[0]
cmds.move(2, 3, 1, t1)
cmds.move(-1, 0, 4, t2)
cmds.rotate(20, 40, 0, t1)
cmds.orientConstraint(t1, a, offset=(0, 45, 0))
out_t = cmds.xform(a, q=True, ws=True, t=True)
out_r = cmds.xform(a, q=True, ws=True, ro=True)
