"""Deform > Nonlinear > Twist (nonLinear -type twist -endAngle 90) on a 4-unit, 8-span cylinder."""
PARITY = {"issues": [457], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cyl = cmds.polyCylinder(r=0.5, h=4, sx=6, sy=8)[0]
out_def = cmds.nonLinear(cyl, type="twist", endAngle=90)
