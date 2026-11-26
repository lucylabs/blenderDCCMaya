"""Align Objects z max to the last selected (align -z max -atl)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube(d=2)[0]
c = cmds.polyCube()[0]
cmds.move(0, 0, 4, a)
cmds.move(2, 0, -3, b)
cmds.move(4, 0, 1, c)
cmds.align(a, b, c, z="max", alignToLead=True)
out_tz = [cmds.getAttr(n + ".translateZ") for n in (a, b, c)]
