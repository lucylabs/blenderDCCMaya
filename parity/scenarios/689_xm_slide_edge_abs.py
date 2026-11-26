"""polySlideEdge -a (absolute) -ed 0.2 -d 1 of the middle vertical edges of a 2 x 3 plane."""
PARITY = {"issues": [262, 391], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=2, h=2, sx=2, sy=3, n="pl")[0]
cmds.polySlideEdge(m + ".e[3]", m + ".e[8]", m + ".e[13]", a=True, ed=0.2, d=1)
