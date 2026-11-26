"""Separate pivots: scale -p and rotate -p on a cube (pivot translates), Freeze Transformations of rotate only, then Reset."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, c)
cmds.rotate(0, 0, 30, c)
cmds.scale(2, 1, 1, c)
cmds.scale(2, 2, 2, c, r=True, p=(1, 1, 0))
cmds.rotate(0, 45, 0, c, r=True, os=True, p=(0, 1, 1))
out_rpt = cmds.getAttr(c + ".rotatePivotTranslate")[0]
out_spt = cmds.getAttr(c + ".scalePivotTranslate")[0]
cmds.makeIdentity(c, apply=True, t=0, r=1, s=0)
out_t = cmds.getAttr(c + ".translate")[0]
out_rp = cmds.getAttr(c + ".rotatePivot")[0]
out_sp = cmds.getAttr(c + ".scalePivot")[0]
d = cmds.polyCube(n="box2")[0]
cmds.rotate(0, 30, 0, d)
cmds.xform(d, piv=(1, 1, 1))
cmds.makeIdentity(d, apply=False)
out_d = cmds.getAttr(d + ".rotatePivot")[0]
