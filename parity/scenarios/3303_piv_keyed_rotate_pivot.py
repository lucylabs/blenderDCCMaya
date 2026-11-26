"""Separate pivots: keyed rotatePivot and scalePivot with a keyed rotate (pivot animation), sampled at frame 6."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="rotatePivotX", t=1, v=0)
cmds.setKeyframe(c, attribute="rotatePivotX", t=10, v=2)
cmds.setKeyframe(c, attribute="scalePivotX", t=1, v=0)
cmds.setKeyframe(c, attribute="scalePivotX", t=10, v=1)
cmds.setKeyframe(c, attribute="rotateZ", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateZ", t=10, v=90)
cmds.currentTime(6)
out_rp = cmds.getAttr(c + ".rotatePivot")[0]
out_ws = cmds.xform(c, q=True, ws=True, rp=True)
