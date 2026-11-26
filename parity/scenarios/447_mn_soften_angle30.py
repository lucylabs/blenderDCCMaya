"""Mesh Display > Soften/Harden Edges with angle 30 (polySoftEdge -a 30) on a 12-sided cylinder: normals."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

c = cmds.polyCylinder(sx=12, sy=1, n="c")[0]
out_node = cmds.polySoftEdge(c, angle=30, ch=1)
