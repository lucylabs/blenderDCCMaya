"""Surfaces > Insert Isoparms (insertKnotSurface -d 0 -p 0.5) on a NURBS plane: one more U span."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.nurbsPlane(ax=(0, 1, 0), w=4, u=2, v=2, n='pl')[0]
cmds.insertKnotSurface(p + '.u[0.25]', ch=True, nk=1, add=True, ib=False, rpo=True)
out_spans = cmds.getAttr(p + '.spansUV')[0]
