"""character -name hero on a cube with no excludes: every keyable channel (translate, rotate, scale, visibility)."""
PARITY = {"issues": [103, 104], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]

cmds.character(c, name="hero")
out_members = sorted(cmds.character("hero", q=True))
