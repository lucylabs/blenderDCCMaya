"""Ungroup with Preserve Position off (ungroup -r) of a moved group: the children keep their local values."""
PARITY = {"issues": [464], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
cmds.move(1, 0, 0, a)
grp = cmds.group(a, n="grp")
cmds.move(0, 3, 0, grp)
cmds.ungroup(grp, relative=True)
out_t = cmds.getAttr(a + ".translate")[0]
out_ws = cmds.xform(a, q=True, ws=True, t=True)
