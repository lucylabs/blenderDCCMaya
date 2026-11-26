"""Curves > Reverse Direction (reverseCurve) of a 5-CV curve: the CV order flips."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
cmds.reverseCurve(crv, ch=True, rpo=True)
out_start = cmds.pointOnCurve(crv, pr=0.0, p=True)
