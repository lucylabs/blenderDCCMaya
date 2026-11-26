"""Deform > Tension, then squashConstraint 0.5 / inwardConstraint 0.3 (setAttr), on a cylinder squashed by moving a
cluster on its top ring down 1."""
PARITY = {"issues": [112], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCylinder(r=1, h=4, sx=8, sy=4, n="tube")[0]
cl, clh = cmds.cluster(c + ".vtx[32:39]", n="topRing")
cmds.move(0, -1, 0, clh, r=True)
t = cmds.tension(c)[0]
cmds.setAttr(t + ".squashConstraint", 0.5)
cmds.setAttr(t + ".inwardConstraint", 0.3)
out_attrs = [cmds.getAttr(t + ".squashConstraint"), cmds.getAttr(t + ".inwardConstraint")]
