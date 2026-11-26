"""Constrain > Parent (parentConstraint -mo -skipRotate x y) then the target moved and rotated."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/Parent']}

import maya.cmds as cmds

a = cmds.polyCube(n="a")[0]
t1 = cmds.spaceLocator(n="t1")[0]
t2 = cmds.spaceLocator(n="t2")[0]
cmds.move(2, 3, 1, t1)
cmds.move(-1, 0, 4, t2)
cmds.rotate(20, 40, 0, t1)
cmds.move(1, 0, 0, a)
cmds.parentConstraint(t1, a, mo=True, skipRotate=["x", "y"])
cmds.move(3, 3, 1, t1)
cmds.rotate(30, 60, 45, t1)
out_t = cmds.xform(a, q=True, ws=True, t=True)
out_r = cmds.xform(a, q=True, ws=True, ro=True)
