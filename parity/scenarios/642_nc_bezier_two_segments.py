"""Bezier curve with two segments (7 points) converted with bezierCurveToNurbs: midpoint position."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

b = cmds.curve(bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0), (6, 0, 0)], k=[0, 0, 0, 1, 1, 1, 2, 2, 2], n='bez')
cmds.select(b)
cmds.bezierCurveToNurbs()
out_mid = cmds.pointOnCurve(b, pr=1.0, p=True)
