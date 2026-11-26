"""Fill Hole with only one border edge of the bottom hole selected (fills that hole only)."""
PARITY = {"issues": [337, 463], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=1, n='cyl')[0]
cmds.delete(m + '.f[8:9]')
cmds.polyCloseBorder(m + '.e[0]')
out_counts = cmds.polyEvaluate(m, v=True, f=True)
