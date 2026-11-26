"""Curves > Attach (attachCurve, menu defaults: connect, keep multiple knots) of two end-to-end lines/curves."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

a = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n='cA')
b = cmds.curve(d=3, p=[(4, 0, 0), (5, -2, 0), (7, -2, 0), (8, 0, 0)], n='cB')
out_nodes = cmds.attachCurve(a, b, ch=True, rpo=True, kmk=True, m=0)
out_spans = cmds.getAttr(a + '.spans')
