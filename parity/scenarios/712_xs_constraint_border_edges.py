"""polySelectConstraint -m 3 -t 0x8000 -w 1 (border edges) on a 4 x 4 plane."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='pl')[0]
cmds.select(m)
cmds.polySelectConstraint(m=3, t=0x8000, w=1)
out_sel = cmds.ls(sl=True, fl=True)
out_n = len(out_sel)
cmds.polySelectConstraint(dis=True)
