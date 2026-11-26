"""polyBridgeEdge -curveType 0 (linear) -divisions 2 -twist 0 across a cylinder's removed middle row."""
PARITY = {"issues": [337], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=3, h=6, n='cyl')[0]
cmds.delete(m + '.f[8:15]')
cmds.polyBridgeEdge(m + '.e[8:15]', m + '.e[16:23]', curveType=0, divisions=2)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
