"""polySmooth -mth 1 -sl 2 of a 1 x 2 x 1 box (linear, two levels)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(h=2, n='box')[0]
cmds.polySmooth(m, mth=1, sl=2)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
