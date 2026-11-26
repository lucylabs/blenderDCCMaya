"""orientConstraint with two targets, weights 1 and 3 (added one by one): the blended rotation."""
PARITY = {"issues": [280, 168], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.spaceLocator(n="a")[0]
b = cmds.spaceLocator(n="b")[0]
cmds.rotate(0, 0, 0, a)
cmds.rotate(0, 80, 0, b)
cube = cmds.polyCube()[0]
cmds.orientConstraint(a, cube, weight=1)
con = cmds.orientConstraint(b, cube, weight=3)[0]
out_weights = cmds.orientConstraint(con, q=True, weightAliasList=True)
out_ro = cmds.xform(cube, q=True, ws=True, ro=True)
