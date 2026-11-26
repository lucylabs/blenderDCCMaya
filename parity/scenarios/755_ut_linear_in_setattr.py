"""currentUnit -linear in, setAttr translateX 2 and move -r 0 1 0 (inches), back to cm: 5.08 / 2.54."""
PARITY = {"issues": [229], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.currentUnit(linear="in")
cmds.setAttr(c + ".translateX", 2)
cmds.move(0, 1, 0, c, relative=True)
out_in = cmds.getAttr(c + ".translate")[0]
cmds.currentUnit(linear="cm")
out_cm = cmds.getAttr(c + ".translate")[0]
