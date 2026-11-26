"""arclen of a CV curve, a radius-2 circle and a 10-unit line."""
PARITY = {"issues": [114], "tol": {"out": 1e-3}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
c = cmds.circle(r=2, n='ring')[0]
l = cmds.curve(d=1, p=[(0, 0, 0), (10, 0, 0)], n='line')
out_crv = cmds.arclen(crv)
out_circle = cmds.arclen(c)
out_line = cmds.arclen(l)
