"""Mesh > Booleans > Difference of two overlapping cubes (polyCBoolOp -op 2): result name, counts, bounding box."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs", "points"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(0.5, 0.5, 0.5, b)
out_result = cmds.polyCBoolOp(a, b, op=2, ch=1)
out_counts = cmds.polyEvaluate(out_result[0], vertex=True, face=True)
