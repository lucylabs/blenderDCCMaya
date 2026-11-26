"""polySelectConstraint -m 3 -t 8 -ga 1 -gab 0 0.3 (faces with area up to 0.3) on a sphere."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polySphere(r=1, sx=8, sy=6, n='ball')[0]
cmds.select(m)
cmds.polySelectConstraint(m=3, t=8, ga=1, gab=(0, 0.3))
out_sel = cmds.ls(sl=True, fl=True)
out_n = len(out_sel)
cmds.polySelectConstraint(dis=True)
