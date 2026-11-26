"""polyCylinder -r 1 -h 3 -sx 12 -sy 2 -sc 1 (cap subdivisions)."""
PARITY = {"issues": [12, 259], "tol": {}}

import maya.cmds as cmds

out_node = cmds.polyCylinder(r=1, h=3, sx=12, sy=2, sc=1)
