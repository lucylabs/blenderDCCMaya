"""polyBevel3 -mitering 1 (uniform) -segments 2 -fraction 0.3 on all edges of a cube."""
PARITY = {"issues": [149, 213], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyBevel3(m + '.e[*]', fraction=0.3, segments=2, mitering=1)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
