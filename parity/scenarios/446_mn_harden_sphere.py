"""Mesh Display > Harden Edge (polySoftEdge -a 0) on a sphere: per face-corner normals."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

s = cmds.polySphere(sx=8, sy=6, n="s")[0]
out_node = cmds.polySoftEdge(s, angle=0, ch=1)
