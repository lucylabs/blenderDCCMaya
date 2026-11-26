"""polySelectConstraint -m 3 -t 8 -sz 1 (triangles) on a sphere: the pole faces."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polySphere(r=1, sx=8, sy=6, n='ball')[0]
cmds.select(m)
cmds.polySelectConstraint(m=3, t=8, sz=1)
out_sel = cmds.ls(sl=True, fl=True)
out_n = len(out_sel)
cmds.polySelectConstraint(dis=True)
