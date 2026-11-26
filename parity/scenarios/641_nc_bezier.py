"""Bezier curve (curve -bezier, one segment) then bezierCurveToNurbs: shape type and CVs."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

b = cmds.curve(bezier=True, d=3, p=[(0, 0, 0), (1, 3, 0), (4, 3, 0), (5, 0, 0)], k=[0, 0, 0, 1, 1, 1], n='bez')
out_type = cmds.nodeType(cmds.listRelatives(b, s=True)[0])
cmds.select(b)
cmds.bezierCurveToNurbs()
out_type2 = cmds.nodeType(cmds.listRelatives(b, s=True)[0])
out_spans = cmds.getAttr(b + '.spans')
