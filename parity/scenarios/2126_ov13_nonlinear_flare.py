"""Deform > Nonlinear > Flare (nonLinear -type flare, startFlareX 2) on a subdivided cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Nonlinear/Flare']}

import maya.cmds as cmds

b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
d, h = cmds.nonLinear(b, type="flare")
cmds.nonLinear(d, e=True, startFlareX=2)
