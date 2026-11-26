"""Mesh Tools > Offset Edge Loop (polyDuplicateEdge -of 0.5) of the middle loop of a 2-high cylinder."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=2, n='cyl')[0]
out_node = cmds.polyDuplicateEdge(m + '.e[8:15]', of=0.5)
out_counts = cmds.polyEvaluate(m, v=True, f=True, e=True)
