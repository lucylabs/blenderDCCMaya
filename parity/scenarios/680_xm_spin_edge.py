"""Edit Mesh > Spin Edge Forward (polySpinEdge -off 1) of the inner edge e[3] of a 2 x 2 plane."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='pl')[0]
out_node = cmds.polySpinEdge(m + '.e[3]', offset=1, ch=True)
