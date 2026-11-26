"""Constrain > Normal (normalConstraint, aim (0, 1, 0), worldUpType vector): a cone placed on a sphere by a
geometry constraint is aligned to its normal."""
PARITY = {"issues": [106], "tol": {"angle": 1e-2, "pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.polySphere(r=2, sx=24, sy=16, n="ball")[0]
cone = cmds.polyCone(r=0.3, h=1, n="spike")[0]
cmds.move(2, 2, 1, cone)
cmds.geometryConstraint(s, cone)
con = cmds.normalConstraint(s, cone, aimVector=(0, 1, 0), upVector=(1, 0, 0), worldUpType="vector",
                            worldUpVector=(0, 1, 0))[0]
out_con = con
out_m = cmds.xform(cone, q=True, ws=True, matrix=True)
