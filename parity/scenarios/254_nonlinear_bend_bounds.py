"""Bend deformer with lowBound 0, highBound 1, curvature 45 (only the upper half bends)."""
PARITY = {"issues": [379, 457], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cyl = cmds.polyCylinder(r=0.5, h=4, sx=6, sy=8)[0]
d = cmds.nonLinear(cyl, type="bend", curvature=45, lowBound=0, highBound=1)
out_def = d
