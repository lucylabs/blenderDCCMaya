"""UV > Planar along Y as the menu echoes it (polyPlanarProjection -md y, fit to bounding box) on a 3 x 2 x 1 box."""
PARITY = {"issues": [439, 440], "tol": {}}

import maya.cmds as cmds

cube = cmds.polyCube(w=3, h=2, d=1)[0]
out_node = cmds.polyPlanarProjection(cube + ".f[0:5]", ch=1, ibd=1, md="y")
