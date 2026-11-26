"""Mesh > Smooth, linear (polySmooth -mth 1 -dv 1, 'Linear' method: quads from each n-gon, no rounding) of a cube."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polySmooth(m, mth=1, dv=1)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
