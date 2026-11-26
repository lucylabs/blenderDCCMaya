"""Edit Mesh > Bridge options: divisions 4, taper 0.5, twist 0, between two combined planes (linear path)."""
PARITY = {"tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyPlane(sx=2, sy=1, w=2, h=2)[0]
b = cmds.polyPlane(sx=2, sy=1, w=2, h=2)[0]
cmds.move(0, 0, -4, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
# the -Z border of a (z = -1) and the +Z border of b (z = -3), as picked in the viewport
side_a = [merged + ".e[5]", merged + ".e[6]"]
side_b = [merged + ".e[7]", merged + ".e[9]"]
out_sides = [side_a, side_b]
out_node = cmds.polyBridgeEdge(side_a + side_b, divisions=4, taper=0.5, twist=0, ch=1)
out_counts = cmds.polyEvaluate(merged, vertex=True, face=True)
