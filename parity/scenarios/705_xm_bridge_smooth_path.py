"""polyBridgeEdge -curveType 2 (smooth path + curve, no curve given) -divisions 4 -taper 1.5."""
PARITY = {"issues": [337], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=3, h=6, n='cyl')[0]
cmds.delete(m + '.f[8:15]')
cmds.polyBridgeEdge(m + '.e[8:15]', m + '.e[16:23]', curveType=2, divisions=4, taper=1.5)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
