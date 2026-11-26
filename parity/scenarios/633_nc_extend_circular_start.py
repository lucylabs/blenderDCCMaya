"""extendCurve -et 1 (circular) -s 0 (start) -d 1."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
cmds.extendCurve(crv, d=1, et=1, s=0, rpo=True)
out_spans = cmds.getAttr(crv + '.spans')
