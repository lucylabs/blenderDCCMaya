"""Mesh > Smooth options: divisions 2 (exponential) on a cube."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="c")[0]
out_node = cmds.polySmooth(c, divisions=2, method=0, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
