"""orientConstraint with two targets (ry 0 and ry 90, rx 40 on the second), equal weights; interpType default."""
PARITY = {"issues": [106], "tol": {"angle": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.spaceLocator(n="tgtA")[0]
b = cmds.spaceLocator(n="tgtB")[0]
cmds.rotate(40, 90, 0, b)
c = cmds.polyCube(n="box")[0]
con = cmds.orientConstraint(a, b, c)[0]
out_m = cmds.xform(c, q=True, ws=True, matrix=True)
out_interp = cmds.getAttr(con + ".interpType")
