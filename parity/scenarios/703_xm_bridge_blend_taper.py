"""Edit Mesh > Bridge (polyBridgeEdge -curveType 1 blend -divisions 3 -taper 0.5) across a cylinder's removed middle row."""
PARITY = {"issues": [337], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=3, h=6, n='cyl')[0]
cmds.delete(m + '.f[8:15]')
out_node = cmds.polyBridgeEdge(m + '.e[8:15]', m + '.e[16:23]', curveType=1, divisions=3, taper=0.5)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
