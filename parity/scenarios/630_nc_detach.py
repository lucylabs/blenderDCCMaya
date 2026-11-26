"""Curves > Detach (detachCurve at u=0.75 of a 2-span curve): two curves."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
out_nodes = cmds.detachCurve(crv + '.u[0.75]', ch=True, rpo=True)
out_curves = out_nodes[:2]
