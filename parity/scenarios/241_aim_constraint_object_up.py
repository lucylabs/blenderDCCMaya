"""aimConstraint -aim 0 0 1 -u 0 1 0 -wut object -wuo up locator: the up object steers the roll."""
PARITY = {"issues": [168, 453], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator(n="target")[0]
cmds.move(0, 0, 5, loc)
up = cmds.spaceLocator(n="up")[0]
cmds.move(3, 3, 0, up)
cube = cmds.polyCube()[0]
cmds.aimConstraint(loc, cube, aimVector=(0, 0, 1), upVector=(0, 1, 0), worldUpType="object", worldUpObject=up)
out_ro = cmds.xform(cube, q=True, ws=True, ro=True)
