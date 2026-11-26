"""pointOnCurve -ch 1 creates a pointOnCurveInfo node: its position attribute at u=1.2."""
PARITY = {"issues": [114], "tol": {"out": 1e-3}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
info = cmds.pointOnCurve(crv, ch=True, pr=1.2)
out_type = cmds.nodeType(info)
out_pos = cmds.getAttr(info + '.position')[0]
