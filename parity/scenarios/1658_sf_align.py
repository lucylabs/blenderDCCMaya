"""Surfaces > Align (alignSurface, position continuity) of two planes' facing edges."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Surfaces/Align'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
cmds.move(5, 1, 0, b)
out_n = cmds.alignSurface(a + ".u[1]", b + ".u[0]", ch=True)
