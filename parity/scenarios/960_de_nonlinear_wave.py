"""Deform > Nonlinear > Wave (nonLinear -type wave, amplitude=0.2, wavelength=1) on a 4-unit cylinder: deformed points."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Nonlinear/Wave']}

import maya.cmds as cmds

cyl = cmds.polyCylinder(n="cyl", r=0.5, h=4, sx=6, sy=8)[0]
out_def = cmds.nonLinear(cyl, type="wave", amplitude=0.2, wavelength=1)
