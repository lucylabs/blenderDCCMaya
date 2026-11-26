"""Bridge with 3 divisions between the facing border edges of two combined planes."""
PARITY = {"issues": [337], "tol": {}}

import maya.cmds as cmds

a = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
b = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
cmds.move(0, 0, -3, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
out_node = cmds.polyBridgeEdge(merged + ".e[3]", merged + ".e[4]", divisions=3)
