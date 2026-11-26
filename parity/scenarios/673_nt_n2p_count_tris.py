"""nurbsToPoly -f 0 (count) -pt 0 (triangles) -pc 200 of a NURBS sphere."""
PARITY = {'limit': "nurbsToPoly -f 0 (count) = Maya's recursive quadtree split of a closed surface with poles: counts match, but the split points (u 0.4482 / 0.8898 / 1.3334 ..., v adds 4.0 and 6.0 to an even 0.727 step) and the vertex order come from Maya's adaptive subdivision (probes/p53)", "issues": [114], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.sphere(r=2, n='ball')[0]
out_poly = cmds.nurbsToPoly(s, f=0, pt=0, pc=200)
out_counts = cmds.polyEvaluate(out_poly[0], v=True, f=True)
