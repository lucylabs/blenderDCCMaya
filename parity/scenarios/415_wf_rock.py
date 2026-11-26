"""Workflow: low-poly rock. Sphere 10x8, a few vertices pushed (move -r), smoothed once, history deleted."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

r = cmds.polySphere(r=1, sx=10, sy=8, n="rock")[0]
for i, d in ((3, (0.2, 0.1, 0)), (25, (-0.1, 0.3, 0.1)), (47, (0, -0.2, 0.25)), (60, (0.15, 0, -0.2))):
    cmds.move(d[0], d[1], d[2], "%s.vtx[%d]" % (r, i), r=True)
cmds.scale(1.4, 0.8, 1, r)
cmds.polySmooth(r, divisions=1, ch=1)
cmds.delete(r, constructionHistory=True)
out_counts = cmds.polyEvaluate(r, vertex=True, face=True)
out_bbox = cmds.exactWorldBoundingBox(r)
