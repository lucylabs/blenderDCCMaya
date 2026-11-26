"""Surfaces > Surface Fillet > Circular Fillet (circularFillet, radii 0.5) between two perpendicular planes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Surfaces/Surface Fillet/Circular Fillet'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
b = cmds.nurbsPlane(n="srfB", ax=(1, 0, 0), w=4, u=2, v=2)[0]
cmds.move(0, 2, 0, b)
out_n = cmds.circularFillet(a, b, primaryRadius=0.5, secondaryRadius=0.5, ch=True)
