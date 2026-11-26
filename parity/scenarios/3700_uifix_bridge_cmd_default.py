"""polyBridgeEdge with no flags (the command's own defaults: 1 division) between two planes' facing border edges;
the menu's plain click (Edit Mesh > Bridge, BridgeEdge) uses the option window's 0 divisions instead."""
PARITY = {"tol": {}}

import maya.cmds as cmds

a = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
b = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
cmds.move(0, 0, -3, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
out_node = cmds.polyBridgeEdge(merged + ".e[3]", merged + ".e[4]")
out_div = cmds.getAttr(out_node[0] + ".divisions")
out_faces = cmds.polyEvaluate(merged, f=True)
