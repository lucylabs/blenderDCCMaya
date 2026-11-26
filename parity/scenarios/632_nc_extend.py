"""Curves > Extend > Extend Curve (extendCurve -d 2, menu defaults: linear, end at end) of a CV curve."""
PARITY = {"issues": [114], "tol": {"out": 1e-2}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
out_nodes = cmds.extendCurve(crv, d=2, em=0, et=0, s=1, rpo=True)
out_len = cmds.arclen(crv)
