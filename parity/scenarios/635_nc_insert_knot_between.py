"""insertKnotCurve between two params (-ib 1 -nk 2): two knots evenly between u=0 and u=1."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
cmds.insertKnotCurve(crv + '.u[0]', crv + '.u[1]', ib=True, nk=2, rpo=True)
out_spans = cmds.getAttr(crv + '.spans')
