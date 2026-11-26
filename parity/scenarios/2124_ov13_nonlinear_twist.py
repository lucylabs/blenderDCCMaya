"""Deform > Nonlinear > Twist (nonLinear -type twist, startAngle 0, endAngle 90) on a subdivided cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Nonlinear/Twist']}

import maya.cmds as cmds

b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
d, h = cmds.nonLinear(b, type="twist")
cmds.nonLinear(d, e=True, startAngle=0, endAngle=90)
