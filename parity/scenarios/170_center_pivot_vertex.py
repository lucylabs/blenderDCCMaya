"""Modify > Center Pivot (xform -cp) after the top face of a moved cube is raised by 2."""
PARITY = {"issues": [263, 356], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.move(1, 0, 0, cube)
cmds.move(0, 2, 0, cube + ".f[1]", r=True)
cmds.xform(cube, centerPivots=True)
out_rp = cmds.xform(cube, q=True, ws=True, rp=True)
out_t = cmds.getAttr(cube + ".translate")[0]
