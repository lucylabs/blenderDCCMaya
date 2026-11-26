"""Target-weld alternative: vertex snapped onto its target (move -a), then polyMergeVertex -d 0.0001."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="p")[0]
target = cmds.pointPosition(p + ".vtx[4]", world=True)
cmds.move(target[0], target[1], target[2], p + ".vtx[1]", absolute=True, worldSpace=True)
out_node = cmds.polyMergeVertex(p + ".vtx[1]", p + ".vtx[4]", distance=0.0001, ch=1)
out_counts = cmds.polyEvaluate(p, vertex=True, face=True)
