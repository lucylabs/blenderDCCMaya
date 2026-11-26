"""Align Objects y mid (align -y mid) of three cubes of different heights (combined bounding box)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube(h=3)[0]
c = cmds.polyCube()[0]
cmds.move(0, 5, 0, a)
cmds.move(2, -1, 0, b)
cmds.move(4, 2, 1, c)
cmds.align(a, b, c, y="mid")
out_ty = [cmds.getAttr(n + ".translateY") for n in (a, b, c)]
