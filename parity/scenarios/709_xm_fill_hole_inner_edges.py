"""Fill Hole with the 4 edges of a plane's inner hole selected: only the hole is filled."""
PARITY = {"issues": [337, 463], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyPlane(w=3, h=3, sx=3, sy=3, n='pl')[0]
cmds.delete(m + '.f[4]')
cmds.select(m + '.e[*]')
cmds.polySelectConstraint(m=2, t=0x8000, w=1)
cmds.polySelectConstraint(dis=True)
border = cmds.ls(sl=True, fl=True)
inner = [e for e in border if e in set(cmds.ls(cmds.polyListComponentConversion(m + '.vtx[5]', m + '.vtx[6]', m + '.vtx[9]', m + '.vtx[10]', fv=True, te=True), fl=True))]
out_inner = inner
cmds.polyCloseBorder(inner)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
