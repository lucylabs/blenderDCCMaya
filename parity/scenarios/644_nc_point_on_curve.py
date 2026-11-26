"""pointOnCurve -pr 0.5 queries: position, normalized tangent, tangent, normal, curvature."""
PARITY = {"issues": [114], "tol": {"out": 1e-3}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
out_p = cmds.pointOnCurve(crv, pr=0.5, p=True)
out_nt = cmds.pointOnCurve(crv, pr=0.5, nt=True)
out_t = cmds.pointOnCurve(crv, pr=0.5, t=True)
out_nn = cmds.pointOnCurve(crv, pr=0.5, nn=True)
out_k = cmds.pointOnCurve(crv, pr=0.5, cr=True)
