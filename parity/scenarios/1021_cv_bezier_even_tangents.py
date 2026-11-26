"""Curves > Bezier Curves > Tangent Options > Even Anchor Tangents (bezierAnchorState -even)."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Curves/Bezier Curves/Tangent Options/Even Anchor Tangents']}

import maya.cmds as cmds

crv = cmds.curve(n="bz", bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 1, 0), (3, 0, 0), (5, -2, 0), (5, -2, 0), (6, 0, 0)])
cmds.select(crv + ".cv[3]")
cmds.bezierAnchorState(even=True)
out_cvs = [cmds.pointPosition(crv + ".cv[%d]" % i) for i in range(7)]
