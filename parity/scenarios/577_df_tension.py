"""Deform > Tension (tension, defaults) on a plane stretched by a cluster: positions and default attributes."""
PARITY = {"issues": [112], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="sheet")[0]
cl, clh = cmds.cluster(p + ".vtx[0:4]", n="pull")
cmds.move(0, 0, 1.0, clh, r=True)
t = cmds.tension(p)[0]
out_name = t
out_defaults = [cmds.getAttr(t + "." + a) for a in ("smoothingIterations", "smoothingStep", "inwardConstraint",
                                                    "outwardConstraint", "squashConstraint", "stretchConstraint")]
