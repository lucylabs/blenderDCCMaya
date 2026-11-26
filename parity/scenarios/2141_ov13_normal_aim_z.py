"""Constrain > Normal (normalConstraint -aimVector 0 0 1 -upVector 0 1 0) to a sphere."""
PARITY = {'tol': {'angle': 0.05, 'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Constrain/Normal']}

import maya.cmds as cmds

a = cmds.polyCube(n="a", w=0.2, h=0.2, d=0.2)[0]
s = cmds.polySphere(n="ball", r=2)[0]
cmds.move(1, 1.5, 0.5, a)
cmds.geometryConstraint(s, a)
cmds.normalConstraint(s, a, aimVector=(0, 0, 1), upVector=(0, 1, 0), worldUpType="scene")
out_t = cmds.xform(a, q=True, ws=True, t=True)
out_r = cmds.xform(a, q=True, ws=True, ro=True)
