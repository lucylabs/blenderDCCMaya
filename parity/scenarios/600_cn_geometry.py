"""Constrain > Geometry (geometryConstraint): a locator at (3, 4, 0) snaps to the closest point of a sphere."""
PARITY = {"issues": [106], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.polySphere(r=2, sx=24, sy=16, n="ball")[0]
loc = cmds.spaceLocator(n="stick")[0]
cmds.move(3, 4, 0, loc)
con = cmds.geometryConstraint(s, loc)[0]
out_con = con
out_pos = cmds.xform(loc, q=True, ws=True, t=True)
