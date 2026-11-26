"""polyMoveFacet -ltz 1 (Transform Component along the face normal) on the top face of a rotated cube."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.rotate(30, 0, 0, m)
cmds.polyMoveFacet(m + '.f[1]', ltz=1)
out_p = cmds.pointPosition(m + '.vtx[2]')
