"""Deform > Nonlinear > Bend (nonLinear -type bend, curvature 90, lowBound -0.5, highBound 1) on a subdivided cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Nonlinear/Bend']}

import maya.cmds as cmds

b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
d, h = cmds.nonLinear(b, type="bend")
cmds.nonLinear(d, e=True, curvature=90, lowBound=-0.5, highBound=1)
