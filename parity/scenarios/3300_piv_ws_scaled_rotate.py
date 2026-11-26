"""Separate pivots: xform -ws -piv on a rotated, non-uniformly scaled cube (rotate and scale pivots part), then rotate."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.rotate(0, 0, 30, c)
cmds.scale(2, 1, 1, c)
cmds.move(1, 0, 0, c)
cmds.xform(c, ws=True, piv=(1, 2, 3))
cmds.rotate(20, 0, 60, c)
out_rp = cmds.getAttr(c + ".rotatePivot")[0]
out_sp = cmds.getAttr(c + ".scalePivot")[0]
out_rpt = cmds.getAttr(c + ".rotatePivotTranslate")[0]
out_spt = cmds.getAttr(c + ".scalePivotTranslate")[0]
out_piv_ws = cmds.xform(c, q=True, ws=True, piv=True)
