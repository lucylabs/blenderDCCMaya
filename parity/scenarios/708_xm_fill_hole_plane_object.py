"""Fill Hole on a whole 3 x 3 plane with its centre face deleted: inner hole and outer border both filled."""
PARITY = {"issues": [337, 463], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=3, h=3, sx=3, sy=3, n='pl')[0]
cmds.delete(m + '.f[4]')
cmds.polyCloseBorder(m)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
