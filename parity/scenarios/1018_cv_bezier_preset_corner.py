"""Curves > Bezier Curves > Anchor Presets > Corner (bezierAnchorPreset -preset 2) on a Bezier anchor."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Curves/Bezier Curves/Anchor Presets/Corner']}

import maya.cmds as cmds

crv = cmds.curve(n="bz", bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0), (6, 0, 0)])
cmds.select(crv + ".cv[3]")
cmds.bezierAnchorPreset(preset=2)
out_cvs = [cmds.pointPosition(crv + ".cv[%d]" % i) for i in range(7)]
