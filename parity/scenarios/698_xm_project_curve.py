"""Mesh Tools > Project Curve on Mesh (polyProjectCurve -d 0 -1 0) of a line over a plane: curve count."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["nurbs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='pl')[0]
c = cmds.curve(d=1, p=[(-1.5, 2, -1.5), (1.5, 2, 1.5)], n='line')
out_nodes = cmds.polyProjectCurve(m, c, d=(0, -1, 0))
