"""Curves > Insert Knot (insertKnotCurve -p 0.5 -nk 1) on a 2-span curve: shape kept, one more span."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
cmds.insertKnotCurve(crv + '.u[0.5]', ch=True, rpo=True, nk=1, add=True)
out_spans = cmds.getAttr(crv + '.spans')
