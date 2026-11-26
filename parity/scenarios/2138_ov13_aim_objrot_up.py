"""Constrain > Aim (aimConstraint -aimVector 0 1 0 -upVector 1 0 0 -worldUpType objectrotation -wuo t2)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/Aim']}

import maya.cmds as cmds

a = cmds.polyCube(n="a")[0]
t1 = cmds.spaceLocator(n="t1")[0]
t2 = cmds.spaceLocator(n="t2")[0]
cmds.move(2, 3, 1, t1)
cmds.move(-1, 0, 4, t2)
cmds.rotate(20, 40, 0, t1)
cmds.rotate(0, 0, 30, t2)
cmds.aimConstraint(t1, a, aimVector=(0, 1, 0), upVector=(1, 0, 0), worldUpType="objectrotation", worldUpVector=(0, 1, 0), worldUpObject=t2)
out_t = cmds.xform(a, q=True, ws=True, t=True)
out_r = cmds.xform(a, q=True, ws=True, ro=True)
