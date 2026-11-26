"""Surfaces > Stitch > Global Stitch (globalStitch) of two planes with a small gap."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Surfaces/Stitch/Global Stitch'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
cmds.move(4.05, 0.05, 0, b)
out_n = cmds.globalStitch(a, b, ch=True)
