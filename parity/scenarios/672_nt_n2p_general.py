"""nurbsToPoly -f 2 (general) -pt 1 (quads) -un 3 -vn 3 -ut 1 -vt 1 (per span # of isoparms) of a NURBS sphere."""
PARITY = {'limit': "nurbsToPoly -ut 1 (isoparms in 3D) is not a function of -un: un 1 / 2 / 3 give the same 162 / 160 mesh, un 4 gives 134 / 144 (u in thirds), un 6 306 / 304, un 10 164 / 162 with uneven 3D steps (probes/p50); Maya's adaptive placement is not recoverable from these", "issues": [114], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.sphere(r=2, n='ball')[0]
out_poly = cmds.nurbsToPoly(s, f=2, pt=1, un=3, vn=3, ut=1, vt=1)
out_counts = cmds.polyEvaluate(out_poly[0], v=True, f=True)
