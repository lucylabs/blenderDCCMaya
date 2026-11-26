"""polySelectConstraint -m 3 -t 0x8000 -a 1 -ab 80 100 (edges whose faces meet at 80-100 deg) on a cylinder."""
PARITY = {"issues": [435], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=1, n='cyl')[0]
cmds.select(m)
cmds.polySelectConstraint(m=3, t=0x8000, a=1, ab=(80, 100))
out_sel = cmds.ls(sl=True, fl=True)
out_n = len(out_sel)
cmds.polySelectConstraint(dis=True)
