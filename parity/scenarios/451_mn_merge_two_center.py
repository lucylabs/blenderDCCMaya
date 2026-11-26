"""Target-weld alternative: polyMergeVertex -am 1 of two non-adjacent vertices (merge at their center)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="p")[0]
out_node = cmds.polyMergeVertex(p + ".vtx[0]", p + ".vtx[4]", distance=10, alwaysMergeTwoVertices=True, ch=1)
out_counts = cmds.polyEvaluate(p, vertex=True, face=True)
