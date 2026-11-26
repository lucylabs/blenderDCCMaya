"""Curves > Bezier Curves > Anchor Presets > Bezier Corner (bezierAnchorPreset -preset 1) on a Bezier anchor."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Curves/Bezier Curves/Anchor Presets/Bezier Corner'], 'dump': ['nurbs']}

import maya.cmds as cmds

crv = cmds.curve(n="bz", bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0), (6, 0, 0)])
cmds.select(crv + ".cv[3]")
cmds.bezierAnchorPreset(preset=1)
out_cvs = [cmds.pointPosition(crv + ".cv[%d]" % i) for i in range(7)]
