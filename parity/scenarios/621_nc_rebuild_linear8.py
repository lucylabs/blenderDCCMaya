"""rebuildCurve -s 8 -d 1 (linear, 8 spans) with keepRange 1 (keep original parameter range)."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
cmds.rebuildCurve(crv, rpo=True, rt=0, kr=1, s=8, d=1)
out_spans = cmds.getAttr(crv + '.spans')
out_deg = cmds.getAttr(crv + '.degree')
out_range = cmds.getAttr(crv + '.minMaxValue')[0]
