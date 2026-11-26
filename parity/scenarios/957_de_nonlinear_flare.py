"""Deform > Nonlinear > Flare (nonLinear -type flare, curve=0.5) on a 4-unit cylinder: deformed points."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Nonlinear/Flare']}

import maya.cmds as cmds

cyl = cmds.polyCylinder(n="cyl", r=0.5, h=4, sx=6, sy=8)[0]
out_def = cmds.nonLinear(cyl, type="flare", curve=0.5)
