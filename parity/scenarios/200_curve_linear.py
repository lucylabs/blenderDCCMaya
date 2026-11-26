"""Linear curve (curve -d 1 -n path) through four points: the CVs."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_curve = cmds.curve(d=1, p=[(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], n="path")
out_cvs = cmds.getAttr(out_curve + ".cv[*]")
