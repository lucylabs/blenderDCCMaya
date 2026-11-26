"""Edit Mesh > Bridge options: curve type Blend (1), divisions 5, between two offset planes' facing edges."""
PARITY = {"tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
b = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
cmds.move(0, 2, -4, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
out_node = cmds.polyBridgeEdge(merged + ".e[3]", merged + ".e[4]", curveType=1, divisions=5, ch=1)
out_counts = cmds.polyEvaluate(merged, vertex=True, face=True)
