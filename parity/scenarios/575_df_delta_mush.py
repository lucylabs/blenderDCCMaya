"""Deform > Delta Mush (deltaMush, defaults) after a cluster that lifts one corner of a subdivided plane: deformed
positions (the mush smooths the deformation, not the rest shape)."""
PARITY = {"issues": [112], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=6, sy=6, n="sheet")[0]
cl, clh = cmds.cluster(p + ".vtx[0:2]", p + ".vtx[7:9]", n="lift")
cmds.move(0, 1.5, 0, clh, r=True)
dm = cmds.deltaMush(p)[0]
out_dm = dm
out_defaults = [cmds.getAttr(dm + "." + a) for a in ("smoothingIterations", "smoothingStep", "inwardConstraint",
                                                     "outwardConstraint", "envelope")]
out_hist = cmds.ls(cmds.listHistory(p), type="geometryFilter")
