"""Select > Select Border Edge Tool's batch form: Select > Select Borders (polySelectConstraint -m 2 -t 0x8000 -w 1 on all edges) of a plane with a hole."""
PARITY = {"issues": [463], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=3, h=3, sx=3, sy=3, n='pl')[0]
cmds.delete(m + '.f[4]')
cmds.select(m + '.e[*]')
cmds.polySelectConstraint(m=2, t=0x8000, w=1)
out_sel = cmds.ls(sl=True, fl=True)
out_n = len(out_sel)
cmds.polySelectConstraint(dis=True)
