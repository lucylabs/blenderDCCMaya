"""deltaMush -smoothingIterations 20 -smoothingStep 0.8 on a bent cylinder (nonLinear bend 60 deg under it)."""
PARITY = {"issues": [112], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCylinder(r=0.5, h=6, sx=8, sy=12, n="tube")[0]
bend, bh = cmds.nonLinear(c, type="bend", curvature=60)
dm = cmds.deltaMush(c, smoothingIterations=20, smoothingStep=0.8)[0]
out_attrs = [cmds.getAttr(dm + ".smoothingIterations"), cmds.getAttr(dm + ".smoothingStep")]
