"""attachCurve -m 1 -bb 0.5 (blend) of two curves with a gap between them."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

a = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n='cA')
b = cmds.curve(d=3, p=[(5, 0, 0), (6, -2, 0), (8, -2, 0), (9, 0, 0)], n='cB')
out_nodes = cmds.attachCurve(a, b, rpo=True, m=1, bb=0.5, kmk=False)
out_spans = cmds.getAttr(a + '.spans')
