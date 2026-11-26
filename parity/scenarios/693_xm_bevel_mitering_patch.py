"""polyBevel3 -mitering 2 (patch) -segments 2 on the three edges at one cube corner."""
PARITY = {"issues": [149, 213], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyBevel3(m + '.e[0]', m + '.e[4]', m + '.e[10]', fraction=0.3, segments=2, mitering=2)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
