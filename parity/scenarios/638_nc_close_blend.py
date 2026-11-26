"""closeCurve -ps 0 (ignore shape: move ends together) of an open curve."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
cmds.closeCurve(crv, ps=0, rpo=True)
out_form = cmds.getAttr(crv + '.form')
