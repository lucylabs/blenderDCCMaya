"""polySmooth -mth 0 -dv 1 -kb 1 (keep border, default) of a 2 x 2 plane."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='pl')[0]
cmds.polySmooth(m, mth=0, dv=1, kb=1)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
