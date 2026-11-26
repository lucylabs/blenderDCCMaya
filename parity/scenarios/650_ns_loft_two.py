"""Surfaces > Loft (loft, menu defaults) of two circles: radius 2 at y 0, radius 1 at y 4."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.circle(nr=(0, 1, 0), r=2, n='c0')[0]
b = cmds.circle(nr=(0, 1, 0), r=1, n='c1')[0]
cmds.move(0, 4, 0, b)
out_nodes = cmds.loft(a, b, ch=True, u=True, c=False, ar=True, d=3, ss=1, rn=False, po=0, rsn=True)
out_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]
