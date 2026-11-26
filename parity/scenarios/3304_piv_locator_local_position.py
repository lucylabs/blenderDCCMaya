"""Separate pivots: spaceLocator -p (shape localPosition), then the locator rotated and its pivot moved in world space."""
PARITY = {"tol": {}, "skip": []}

import maya.cmds as cmds

loc = cmds.spaceLocator(p=(2, 0, 0))[0]
cmds.rotate(0, 0, 90, loc)
out_lp = cmds.getAttr(loc + ".localPosition")[0]
cmds.move(1, 1, 0, loc + ".rotatePivot", loc + ".scalePivot")
out_rp = cmds.getAttr(loc + ".rotatePivot")[0]
out_rpt = cmds.getAttr(loc + ".rotatePivotTranslate")[0]
