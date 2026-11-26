"""pointConstraint -mo and without, two targets (weights 1 and 1: the average)."""
PARITY = {"issues": [280], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.spaceLocator()[0]
b = cmds.spaceLocator()[0]
cmds.move(2, 0, 0, a)
cmds.move(0, 4, 0, b)
cube = cmds.polyCube()[0]
out_con = cmds.pointConstraint(a, b, cube)
out_avg = cmds.xform(cube, q=True, ws=True, t=True)
ball = cmds.polyCube(n="offsetCube")[0]
cmds.move(0, 0, 5, ball)
cmds.pointConstraint(a, ball, maintainOffset=True)
cmds.move(3, 1, 0, a)
out_mo = cmds.xform(ball, q=True, ws=True, t=True)
