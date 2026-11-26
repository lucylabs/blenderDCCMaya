"""Constrain > Rivet on a plane vertex (2027 uvPin): a locator at the vertex."""
PARITY = {"issues": [112, 280], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n="plate")[0]
cmds.move(1, 2, 0, p)
cmds.select(p + ".vtx[4]")
mel.eval("Rivet")
locs = [cmds.listRelatives(s, parent=True)[0] for s in cmds.ls(type="locator")]
out_count = len(locs)
out_pos = [cmds.xform(l, q=True, ws=True, t=True) for l in locs]
