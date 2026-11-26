"""rebuildCurve -s 3 -d 3 -kr 2 (parameter range 0 to #spans)."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
cmds.rebuildCurve(crv, rpo=True, rt=0, kr=2, s=3, d=3)
out_range = cmds.getAttr(crv + '.minMaxValue')[0]
out_spans = cmds.getAttr(crv + '.spans')
