"""EP Curve (curve -ep ... -d 3) through four points: the CVs Maya solves for."""
PARITY = {"issues": [114, 208], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_curve = cmds.curve(d=3, ep=[(0, 0, 0), (3, 2, 0), (6, 0, 0), (9, 2, 0)])
out_spans = cmds.getAttr(out_curve + ".spans")
