"""parentConstraint -maintainOffset with two rotated targets; then A moved up 3 and B's
rotateY set to 30: blended world matrix."""
PARITY = {"issues": [106], "tol": {"pos": 1e-3, "angle": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.spaceLocator(n="tgtA")[0]
b = cmds.spaceLocator(n="tgtB")[0]
cmds.move(-3, 0, 0, a)
cmds.move(3, 2, 0, b)
cmds.rotate(0, 0, 45, b)
c = cmds.polyCube(n="box")[0]
cmds.move(0, 1, 1, c)
con = cmds.parentConstraint(a, b, c, maintainOffset=True)[0]
cmds.move(0, 3, 0, a, r=True)
cmds.setAttr(b + ".rotateY", 30)
out_m = cmds.xform(c, q=True, ws=True, matrix=True)
