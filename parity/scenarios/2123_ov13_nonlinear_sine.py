"""Deform > Nonlinear > Sine (nonLinear -type sine, amplitude 0.5, wavelength 2) on a subdivided cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Nonlinear/Sine']}

import maya.cmds as cmds

b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
d, h = cmds.nonLinear(b, type="sine")
cmds.nonLinear(d, e=True, amplitude=0.5, wavelength=2)
