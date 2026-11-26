"""Modify > Center Pivot (xform -centerPivots) of two selected objects with moved pivots: each its own centre."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Center Pivot']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.move(3, 0, 0, c)
cmds.xform(a, ws=True, pivots=(2, 2, 2))
cmds.xform(c, ws=True, pivots=(0, 0, 0))
cmds.select(a, c)
cmds.xform(centerPivots=True)
out_rp = [cmds.xform(n, q=True, ws=True, rp=True) for n in (a, c)]
