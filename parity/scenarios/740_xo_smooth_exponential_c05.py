"""Mesh > Smooth, exponential (polySmooth -mth 0 -dv 1 -c 0.5 continuity) of a cube."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polySmooth(m, mth=0, dv=1, c=0.5)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
