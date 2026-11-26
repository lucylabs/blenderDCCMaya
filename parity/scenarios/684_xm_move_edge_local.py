"""polyMoveEdge -ltz 0.5 (Transform Component, local Z = along the edge normal) on cube edge e[1]."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyMoveEdge(m + '.e[1]', ltz=0.5)
out_p = cmds.pointPosition(m + '.vtx[2]')
