"""nurbsToPoly -f 2 -ut 3 -vt 3 (general, # of isoparms in 3D) -un 6 -vn 6 of a NURBS plane."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.nurbsPlane(ax=(0, 1, 0), w=4, u=2, v=2, n='pl')[0]
out_poly = cmds.nurbsToPoly(p, f=2, pt=1, un=6, vn=6, ut=3, vt=3)
out_counts = cmds.polyEvaluate(out_poly[0], v=True, f=True)
