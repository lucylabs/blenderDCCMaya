"""polySelectConstraint -m 3 -t 0x8000 -l 1 -lb 1.5 3 (edges 1.5-3 long) on a 1 x 2 x 3 box."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(w=1, h=2, d=3, n='box')[0]
cmds.select(m)
cmds.polySelectConstraint(m=3, t=0x8000, l=1, lb=(1.5, 3))
out_sel = cmds.ls(sl=True, fl=True)
out_n = len(out_sel)
cmds.polySelectConstraint(dis=True)
