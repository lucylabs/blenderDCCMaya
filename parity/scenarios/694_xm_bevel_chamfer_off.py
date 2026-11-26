"""polyBevel3 -chamfer 0 -segments 2 -fraction 0.4 on cube edge e[4]."""
PARITY = {"issues": [368], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyBevel3(m + '.e[4]', fraction=0.4, segments=2, chamfer=False)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
