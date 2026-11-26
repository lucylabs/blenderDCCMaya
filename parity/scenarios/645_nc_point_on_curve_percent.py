"""pointOnCurve -top 1 (turnOnPercentage) at 25 / 50 / 100 percent of a curve."""
PARITY = {"issues": [114], "tol": {"out": 1e-3}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
out_p25 = cmds.pointOnCurve(crv, top=True, pr=0.25, p=True)
out_p50 = cmds.pointOnCurve(crv, top=True, pr=0.5, p=True)
out_p100 = cmds.pointOnCurve(crv, top=True, pr=1.0, p=True)
