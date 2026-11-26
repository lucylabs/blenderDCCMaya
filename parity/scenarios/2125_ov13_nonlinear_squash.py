"""Deform > Nonlinear > Squash (nonLinear -type squash, factor -0.5) on a subdivided cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Nonlinear/Squash']}

import maya.cmds as cmds

b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
d, h = cmds.nonLinear(b, type="squash")
cmds.nonLinear(d, e=True, factor=-0.5)
