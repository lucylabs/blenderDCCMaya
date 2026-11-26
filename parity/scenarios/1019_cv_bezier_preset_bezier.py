"""Curves > Bezier Curves > Anchor Presets > Bezier (bezierAnchorPreset -preset 0) on a corner anchor."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Curves/Bezier Curves/Anchor Presets/Bezier']}

import maya.cmds as cmds

crv = cmds.curve(n="bz", bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (3, 0, 0), (3, 0, 0), (3, 0, 0), (5, -2, 0), (6, 0, 0)])
cmds.select(crv + ".cv[3]")
cmds.bezierAnchorPreset(preset=0)
out_cvs = [cmds.pointPosition(crv + ".cv[%d]" % i) for i in range(7)]
