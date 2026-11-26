"""polySelectConstraint -m 3 -t 8 -o 1 -oa 0 1 0 -ob 0 30 (faces facing up within 30 deg, orientation constraint) on a sphere."""
PARITY = {"issues": [435], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polySphere(r=1, sx=8, sy=6, n="ball")[0]
cmds.select(m)
cmds.polySelectConstraint(m=3, t=8, o=1, oa=(0, 1, 0), ob=(0, 30))
out_sel = cmds.ls(sl=True, fl=True)
out_n = len(out_sel)
cmds.polySelectConstraint(dis=True)
