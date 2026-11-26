"""Edge slide (polySlideEdge -ed 0.25 -d 1, relative) of the middle vertical edges (e[3], e[8], e[13]) of a 2 x 3 plane."""
PARITY = {"issues": [262, 391], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=2, h=2, sx=2, sy=3, n="pl")[0]
cmds.polySlideEdge(m + ".e[3]", m + ".e[8]", m + ".e[13]", ed=0.25, d=1)
out_p = cmds.pointPosition(m + ".vtx[4]")
