"""Curves > Smooth (smoothCurve -s 10) on all CVs of a zig-zag 7-CV curve, ends kept."""
PARITY = {"issues": [114], "tol": {"pos": 1e-3}, "dump": ["nurbs"]}

import maya.cmds as cmds

z = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (2, -2, 0), (3, 2, 0), (4, -2, 0), (5, 2, 0), (6, 0, 0)], n='zig')
cmds.smoothCurve(z + '.cv[*]', s=10, rpo=True)
