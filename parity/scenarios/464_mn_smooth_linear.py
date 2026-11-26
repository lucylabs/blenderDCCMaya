"""Mesh > Smooth options: Linear (method 1), divisions 1, on a cube."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="c")[0]
out_node = cmds.polySmooth(c, method=1, divisions=1, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
