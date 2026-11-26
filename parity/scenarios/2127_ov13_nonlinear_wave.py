"""Deform > Nonlinear > Wave (nonLinear -type wave, amplitude 0.3, wavelength 1) on a subdivided cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Nonlinear/Wave']}

import maya.cmds as cmds

b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
d, h = cmds.nonLinear(b, type="wave")
cmds.nonLinear(d, e=True, amplitude=0.3, wavelength=1)
