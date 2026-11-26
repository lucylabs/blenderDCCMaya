"""Rivet on a vertex, then move that vertex up 1 and the plane 3 in x: the locator follows."""
PARITY = {"issues": [112, 280], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n="plate")[0]
cmds.select(p + ".vtx[4]")
mel.eval("Rivet")
loc = cmds.listRelatives(cmds.ls(type="locator")[0], parent=True)[0]
cmds.move(0, 1, 0, p + ".vtx[4]", relative=True)
cmds.move(3, 0, 0, p, relative=True)
out_pos = cmds.xform(loc, q=True, ws=True, t=True)
