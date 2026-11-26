"""polyMoveVertex -ltz 0.5 (local translate along the vertex normal) on cube vertices 2 and 3."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyMoveVertex(m + '.vtx[2:3]', ltz=0.5)
out_p = cmds.pointPosition(m + '.vtx[2]')
