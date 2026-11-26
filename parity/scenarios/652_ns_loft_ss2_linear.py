"""loft of three circles -d 1 -ss 2 (linear, two sections per span)."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.circle(nr=(0, 1, 0), r=2, n='c0')[0]
b = cmds.circle(nr=(0, 1, 0), r=1, n='c1')[0]
cmds.move(0, 4, 0, b)
c = cmds.circle(nr=(0, 1, 0), r=3, n='c2')[0]
cmds.move(0, 8, 0, c)
out_nodes = cmds.loft(a, b, c, u=True, d=1, ss=2)
out_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]
out_deg = cmds.getAttr(out_nodes[0] + '.degreeUV')[0]
