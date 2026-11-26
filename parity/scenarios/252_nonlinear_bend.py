"""Deform > Nonlinear > Bend (nonLinear -type bend -curvature 90) on a 4-unit, 8-span cylinder: deformed points."""
PARITY = {"issues": [379, 457], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cyl = cmds.polyCylinder(r=0.5, h=4, sx=6, sy=8)[0]
out_def = cmds.nonLinear(cyl, type="bend", curvature=90)
out_handle_s = cmds.getAttr(out_def[1] + ".scale")[0]
