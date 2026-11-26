"""rebuildCurve -kcp 1 -d 2 (keep control points: one span per CV, degree 2)."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
cmds.rebuildCurve(crv, rpo=True, rt=0, kcp=True, d=2)
out_spans = cmds.getAttr(crv + '.spans')
out_deg = cmds.getAttr(crv + '.degree')
