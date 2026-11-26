"""Surfaces > Extend (extendSurface, distance 1, both sides of U) of a NURBS plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Surfaces/Extend'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
out_n = cmds.extendSurface(a, distance=1, extendSide=0, extendDirection=1, ch=True)
