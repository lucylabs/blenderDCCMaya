"""Curves > Project Tangent (projectTangent) of a curve's end to a NURBS plane's edge."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Curves/Project Tangent'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
c = cmds.curve(n="ca", d=3, p=[(-4, 1, 0), (-3, 1, 0), (-2.5, 0.5, 0), (-2, 0, 0)])
out_n = cmds.projectTangent(c, a, ch=True)
