"""Surfaces > Stitch > Stitch Surface Points (stitchSurfacePoints -rpo 1) of two corner CVs of two planes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Surfaces/Stitch/Stitch Surface Points'], 'dump': ['nurbs']}

import maya.cmds as cmds

# Replace Original on: without it Maya's stitchSrf can't evaluate the new copies ("Invalid NURBS surface to
# stitch", p65 / p66 probes); with it the CVs move in place.
a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
cmds.move(4.5, 0.5, 0, b)
out_n = cmds.stitchSurfacePoints(a + ".cv[4][0]", b + ".cv[0][0]", ch=True, rpo=True)
