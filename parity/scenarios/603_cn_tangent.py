"""Constrain > Tangent (tangentConstraint): a cube near a cubic curve is aimed along the tangent at the closest
curve point (aim (1, 0, 0), up (0, 1, 0), world up vector)."""
PARITY = {"issues": [106], "tol": {"angle": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (3, 0, 2), (6, 0, -2), (9, 0, 0)], n="path")
cube = cmds.polyCube(n="rider")[0]
cmds.move(4.5, 0, 0, cube)
con = cmds.tangentConstraint(crv, cube, aimVector=(1, 0, 0), upVector=(0, 1, 0), worldUpType="vector",
                             worldUpVector=(0, 1, 0))[0]
out_con = con
out_m = cmds.xform(cube, q=True, ws=True, matrix=True)
