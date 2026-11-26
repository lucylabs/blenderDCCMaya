"""Curves > Rebuild (rebuildCurve -rt 0 -s 4 -d 3 -kr 0, menu defaults) of a 5-CV cubic curve."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
out_node = cmds.rebuildCurve(crv, ch=True, rpo=True, rt=0, end=1, kr=0, kcp=False, kep=True, kt=False, s=4, d=3, tol=0.01)
out_spans = cmds.getAttr(crv + '.spans')
out_range = cmds.getAttr(crv + '.minMaxValue')[0]
