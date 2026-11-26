"""polyReduce -ver 1 -p 30 -kqw 1 (keep quads weight) of a 12 x 12 plane."""
PARITY = {'limit': 'polyReduce with Keep Quads Weight = Maya quadric tie-break order: a rigid rotation of the same plane changes Maya\'s own result, vertex count included (probes/p52, kqw 1: 110/90, rotated 90 deg about Y or Z 117/96; kqw 0.5: 115 / 118 / 111 / 107 vertices), so float rounding inside Maya decides it', "issues": [], "tol": {"out": 0.5}, "skip": ["uvs", "points"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=4, h=4, sx=12, sy=12, n='pl')[0]
cmds.move(0, 1, 0, m + '.vtx[84]', r=True)
cmds.polyReduce(m, ver=1, p=30, kqw=1)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
