"""nurbsToPoly -f 1 (standard fit) -ch 1 -cht 0.1 -ucr 0 -chr 0.9 of a NURBS sphere."""
PARITY = {'limit': "nurbsToPoly -f 1 (standard fit, chord height) = Maya's adaptive tessellation: 200 / 216 against Blender's even surface resolution, split points u 0.3345 / 0.669 / 1.0012 ..., v 0.4443 steps plus 6.0 (probes/p53); Maya's chord-height split rule is not recoverable from these", "issues": [114], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.sphere(r=2, n='ball')[0]
out_poly = cmds.nurbsToPoly(s, f=1, pt=1, cht=0.1, chr=0.9, ft=0.01, mel=0.001, d=0.1, ucr=False)
out_counts = cmds.polyEvaluate(out_poly[0], v=True, f=True)
