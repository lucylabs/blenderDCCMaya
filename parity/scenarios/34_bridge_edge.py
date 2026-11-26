"""Two 1x1 planes combined, Edit Mesh > Bridge between facing border edges (default options: 0 divisions)."""
PARITY = {"issues": [337], "tol": {}}

import maya.cmds as cmds

a = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
b = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
cmds.move(0, 0, -3, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
# e[3] = a's edge at z=-1, e[4] = b's edge at z=-2
out_node = cmds.polyBridgeEdge(merged + ".e[3]", merged + ".e[4]", ch=1, divisions=0, twist=0, taper=1, curveType=0,
                               smoothingAngle=30, direction=0, sourceDirection=0, targetDirection=0)
