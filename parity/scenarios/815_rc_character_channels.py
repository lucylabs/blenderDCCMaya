"""character box.tx box.ry -name hero: a character set from two channels."""
PARITY = {"issues": [103, 104], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]

cmds.character(c + ".translateX", c + ".rotateY", name="hero")
out_members = sorted(cmds.character("hero", q=True))
