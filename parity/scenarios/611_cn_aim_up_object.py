"""aimConstraint with worldUpType object (up object locator above-left) and aim (0, 0, 1)."""
PARITY = {"issues": [106], "tol": {"angle": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

tgt = cmds.spaceLocator(n="tgt")[0]
cmds.move(4, 2, 5, tgt)
up = cmds.spaceLocator(n="upLoc")[0]
cmds.move(-2, 5, 0, up)
c = cmds.polyCube(n="box")[0]
cmds.aimConstraint(tgt, c, aimVector=(0, 0, 1), upVector=(0, 1, 0), worldUpType="object", worldUpObject=up)
out_rot = cmds.xform(c, q=True, ws=True, rotation=True)
