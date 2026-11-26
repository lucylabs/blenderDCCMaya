"""aimConstraint -aim 1 0 0 -u 0 1 0 -wut vector of a cube to a locator above and in front."""
PARITY = {"issues": [168, 453], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.move(4, 3, -2, loc)
cube = cmds.polyCube()[0]
out_con = cmds.aimConstraint(loc, cube, aimVector=(1, 0, 0), upVector=(0, 1, 0), worldUpType="vector",
                             worldUpVector=(0, 1, 0))
out_ro = cmds.xform(cube, q=True, ws=True, ro=True)
out_r = cmds.getAttr(cube + ".rotate")[0]
