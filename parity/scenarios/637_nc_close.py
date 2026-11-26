"""Curves > Open/Close (closeCurve -ps 1, menu: preserve shape) of an open 5-CV curve: periodic."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
cmds.closeCurve(crv, ch=True, ps=1, rpo=True, bb=0.5, bki=False, p=0.1)
out_form = cmds.getAttr(crv + '.form')
out_spans = cmds.getAttr(crv + '.spans')
