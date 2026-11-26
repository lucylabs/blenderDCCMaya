"""Mesh > Smooth options: keep border off, divisions 1, on a 2x2 plane."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(sx=2, sy=2, n="p")[0]
out_node = cmds.polySmooth(p, divisions=1, keepBorder=False, ch=1)
out_bbox = cmds.exactWorldBoundingBox(p)
