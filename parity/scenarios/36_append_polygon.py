"""Mesh Tools > Append to Polygon: polyAppend a face between two border edges of two combined planes."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

a = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
b = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
cmds.move(0, 0, -3, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
out_node = cmds.polyAppend(merged, edge=[3, 4], ch=1)
