"""Modify > Convert > NURBS to Polygons (nurbsToPoly -f 3 -pt 1: control points, quads) of a default NURBS sphere."""
PARITY = {"issues": [114], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

sph = cmds.sphere()[0]
out_poly = cmds.nurbsToPoly(sph, format=3, polygonType=1)
out_counts = cmds.polyEvaluate(out_poly[0], vertex=True, face=True)
