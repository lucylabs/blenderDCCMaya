"""polyMoveVertex -t 0 1 0 (world translate) on cube vertex 2 (Transform Component node)."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.rotate(0, 45, 0, m)
out_node = cmds.polyMoveVertex(m + '.vtx[2]', t=(0, 1, 0))
out_p = cmds.pointPosition(m + '.vtx[2]')
