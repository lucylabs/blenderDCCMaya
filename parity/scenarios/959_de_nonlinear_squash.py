"""Deform > Nonlinear > Squash (nonLinear -type squash, factor=-0.5) on a 4-unit cylinder: deformed points."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Nonlinear/Squash']}

import maya.cmds as cmds

cyl = cmds.polyCylinder(n="cyl", r=0.5, h=4, sx=6, sy=8)[0]
out_def = cmds.nonLinear(cyl, type="squash", factor=-0.5)
