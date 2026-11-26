"""Edit Mesh > Spin Edge Backward (polySpinEdge -off 1 -rev 1) of e[3] on a 2 x 2 plane."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='pl')[0]
cmds.polySpinEdge(m + '.e[3]', offset=1, rev=True)
