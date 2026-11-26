"""Curves > Fillet (filletCurve -r 1) between two crossing straight lines: a circular arc curve."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

a = cmds.curve(d=1, p=[(-5, 0, 0), (5, 0, 0)], n='lineA')
b = cmds.curve(d=1, p=[(0, -5, 0), (0, 5, 0)], n='lineB')
out_nodes = cmds.filletCurve(a + '.u[0.7]', b + '.u[0.7]', r=1)
