"""Modify > Center Pivot (xform -cp) of a NURBS curve whose CVs sit off the origin."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Center Pivot']}

import maya.cmds as cmds

cv = cmds.curve(d=1, p=[(2, 0, 0), (4, 0, 0), (4, 2, 0)], n="crv")
cmds.xform(cv, centerPivots=True)
out_rp = cmds.xform(cv, q=True, ws=True, rp=True)
