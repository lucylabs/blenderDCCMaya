"""Align Objects x dist (align -x dist): three cubes spread evenly between the outer two."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polyCube()[0]
cmds.move(-4, 0, 0, a)
cmds.move(5, 0, 0, b)
cmds.move(0.5, 0, 0, c)
cmds.align(a, b, c, x="dist")
out_tx = [cmds.getAttr(n + ".translateX") for n in (a, b, c)]
