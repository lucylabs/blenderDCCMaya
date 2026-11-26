"""reverseSurface -d 3 (swap U and V) of a NURBS plane with 3 x 1 spans."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.nurbsPlane(ax=(0, 1, 0), w=6, lr=0.5, u=3, v=1, n='pl')[0]
cmds.reverseSurface(p, d=3, rpo=True)
out_spans = cmds.getAttr(p + '.spansUV')[0]
