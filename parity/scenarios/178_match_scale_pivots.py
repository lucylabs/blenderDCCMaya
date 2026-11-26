"""matchTransform -scl, then -piv (Match Pivots) onto a scaled cube with a moved pivot."""
PARITY = {"issues": [338], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(4, 0, 0, b)
cmds.scale(2, 3, 1, b)
cmds.xform(b, ws=True, piv=(5, 1, 0))
cmds.matchTransform(a, b, scale=True)
out_s = cmds.getAttr(a + ".scale")[0]
cmds.matchTransform(a, b, pivots=True)
out_rp = cmds.xform(a, q=True, ws=True, rp=True)
out_t = cmds.getAttr(a + ".translate")[0]
