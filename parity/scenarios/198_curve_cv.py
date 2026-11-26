"""CV Curve (curve -d 3 -p ...) with five points: CVs, knots spans."""
PARITY = {"issues": [114, 208], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_curve = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, 0, 1), (6, 3, 2), (8, 0, 0)])
out_spans = cmds.getAttr(out_curve + ".spans")
out_degree = cmds.getAttr(out_curve + ".degree")
