"""currentUnit -linear mm, then polyCube -w 20 -h 10 -d 5 and move 10 mm: back in cm the cube is 2 x 1 x 0.5 at x = 1."""
PARITY = {"issues": [229], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

cmds.currentUnit(linear="mm")
c = cmds.polyCube(w=20, h=10, d=5, n="box")[0]
cmds.move(10, 0, 0, c)
out_mm = cmds.xform(c, q=True, ws=True, boundingBox=True)
cmds.currentUnit(linear="cm")
out_cm_bb = cmds.xform(c, q=True, ws=True, boundingBox=True)
out_cm_t = cmds.getAttr(c + ".translate")[0]
