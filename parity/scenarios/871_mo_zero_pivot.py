"""Modify > Zero Pivot (xform -zeroTransformPivots) on a cube with a moved pivot."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Modify/Zero Pivot']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.move(2, 0, 0, c)
cmds.xform(c, ws=True, piv=(3, 1, 0))
cmds.xform(c, zeroTransformPivots=True)
out_rp = cmds.xform(c, q=True, ws=True, rp=True)
out_t = cmds.getAttr(c + ".translate")[0]
