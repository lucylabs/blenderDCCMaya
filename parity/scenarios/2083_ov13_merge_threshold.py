"""Edit Mesh > Merge (polyMergeVertex -distance 0.6) on a plane's vertices (1.0 apart: none, then all within the threshold)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Merge']}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n="pl")[0]
cmds.polyMergeVertex(p + ".vtx[0:24]", distance=0.6)
out_v = cmds.polyEvaluate(p, v=True)
