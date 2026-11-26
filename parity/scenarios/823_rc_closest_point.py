"""Constrain > Closest Point (sphere then locator selected): the point on the sphere nearest (3, 0.5, 0.4)."""
PARITY = {"issues": [112, 280], "tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(r=1, sx=16, sy=16, n="ball")[0]
loc = cmds.spaceLocator(n="probe")[0]
cmds.move(3, 0.5, 0.4, loc)
cmds.select(s, loc)
mel.eval("ClosestPointOn")
out_locs = sorted(cmds.listRelatives(x, parent=True)[0] for x in cmds.ls(type="locator"))
# Maya builds an input locator (cpConstraintIn, at the origin) and an output one (cpConstraintPos): put the input
# where the probe is, read the output. A tool that constrains the selected locator itself moves the probe.
if cmds.objExists("cpConstraintIn"):
    cmds.move(3, 0.5, 0.4, "cpConstraintIn")
out_on_surface = cmds.xform("cpConstraintPos" if cmds.objExists("cpConstraintPos") else loc, q=True, ws=True, t=True)
