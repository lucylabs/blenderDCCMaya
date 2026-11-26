"""scaleConstraint with two targets (scale 2 and 4), then the first target's weight set to 0."""
PARITY = {"issues": [280], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.spaceLocator(n="a")[0]
b = cmds.spaceLocator(n="b")[0]
cmds.scale(2, 2, 2, a)
cmds.scale(4, 1, 4, b)
cube = cmds.polyCube()[0]
cmds.scaleConstraint(a, b, cube)
out_avg = cmds.getAttr(cube + ".scale")[0]
cmds.scaleConstraint(a, cube, e=True, weight=0)
out_b_only = cmds.getAttr(cube + ".scale")[0]
