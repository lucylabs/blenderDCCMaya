"""Constrain > Tangent (tangentConstraint -aimVector 0 1 0) to a curve, with a geometry constraint."""
PARITY = {'tol': {'angle': 0.05, 'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Constrain/Tangent']}

import maya.cmds as cmds

a = cmds.polyCube(n="a", w=0.2, h=0.2, d=0.2)[0]
c = cmds.curve(p=[(0, 0, 0), (2, 0, 2), (4, 0, 0), (6, 0, 2)], n="crv")
cmds.move(2, 0, 1, a)
cmds.geometryConstraint(c, a)
cmds.tangentConstraint(c, a, aimVector=(0, 1, 0), upVector=(1, 0, 0))
out_t = cmds.xform(a, q=True, ws=True, t=True)
out_r = cmds.xform(a, q=True, ws=True, ro=True)
