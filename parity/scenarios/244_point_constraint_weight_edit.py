"""pointConstraint of two targets, then pointConstraint -e -w 0 on the first: the cube goes to the second."""
PARITY = {"issues": [280], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.spaceLocator(n="a")[0]
b = cmds.spaceLocator(n="b")[0]
cmds.move(4, 0, 0, a)
cmds.move(0, 0, 6, b)
cube = cmds.polyCube()[0]
cmds.pointConstraint(a, b, cube)
cmds.pointConstraint(a, cube, e=True, weight=0)
out_t = cmds.getAttr(cube + ".translate")[0]
out_targets = cmds.pointConstraint(cube, q=True, targetList=True)
