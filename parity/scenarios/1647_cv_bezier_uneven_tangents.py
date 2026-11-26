"""Curves > Bezier Curves > Tangent Options > Uneven Anchor Tangents (bezierAnchorState -even 0), then one tangent moved."""
PARITY = {'tol': {'out': 2e-3}, 'accepted': 'Maya 2027.3 lengthens the turned in tangent by 0.002 cm (|cv[2] - cv[3]| = sqrt(5) + 0.002 exactly; direction exact): the kit keeps the length (Uneven)', 'skip': ['uvs'], 'menu': ['Curves/Bezier Curves/Tangent Options/Uneven Anchor Tangents'], 'dump': ['nurbs']}

import maya.cmds as cmds

crv = cmds.curve(n="bz", bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0), (6, 0, 0)])
cmds.select(crv + ".cv[3]")
cmds.bezierAnchorState(even=False)
cmds.move(1, 0, 0, crv + ".cv[4]", r=True)
out_cvs = [cmds.pointPosition(crv + ".cv[%d]" % i) for i in range(7)]
