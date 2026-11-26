"""Constrain > Proximity Pin (plane then locator selected), then move the plane: pinned locator's world position."""
PARITY = {"issues": [112, 280], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n="plate")[0]
loc = cmds.spaceLocator(n="pinMe")[0]
cmds.move(0.5, 0.25, 0.5, loc)
cmds.select(p, loc)
mel.eval("ProximityPin")
cmds.move(0, 2, 0, p, relative=True)
locs = sorted(cmds.listRelatives(s, parent=True)[0] for s in cmds.ls(type="locator"))
out_locs = locs
out_pos = [cmds.xform(l, q=True, ws=True, t=True) for l in locs]
