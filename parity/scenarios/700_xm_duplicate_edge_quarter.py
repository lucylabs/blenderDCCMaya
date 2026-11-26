"""polyDuplicateEdge -of 0.25 of one vertical edge of a 2 x 2 plane (a single edge offset)."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='pl')[0]
cmds.polyDuplicateEdge(m + '.e[3]', of=0.25)
out_counts = cmds.polyEvaluate(m, v=True, f=True, e=True)
