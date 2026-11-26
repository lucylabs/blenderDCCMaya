"""Add to Character Set (a sphere's translate) and Remove from Character Set (box.tx)."""
PARITY = {"issues": [103, 104], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]

s = cmds.polySphere(n="ball")[0]
cmds.character(c, name="hero", excludeVisibility=True, excludeScale=True)
cmds.character(s + ".translateX", s + ".translateY", add="hero")
cmds.character(c + ".translateX", remove="hero")
out_members = sorted(cmds.character("hero", q=True))
