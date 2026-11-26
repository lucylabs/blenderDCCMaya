"""Group of two moved cubes, then Center Pivot (xform -cp) on the group: pivot at the bounding box centre."""
PARITY = {"issues": [263, 356], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(2, 1, 0, a)
cmds.move(6, 3, -2, b)
grp = cmds.group(a, b, n="grp")
cmds.xform(grp, centerPivots=True)
out_rp = cmds.xform(grp, q=True, ws=True, rp=True)
out_sp = cmds.xform(grp, q=True, ws=True, sp=True)
