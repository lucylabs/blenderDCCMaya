"""currentUnit -angle rad after rotate 45 30 0: getAttr / xform -q -ro read back in radians (scene stays in rad)."""
PARITY = {"issues": [229], "tol": {"out": 1e-5}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.rotate(45, 30, 0, c)
out_set = cmds.currentUnit(angle="rad")
out_unit = cmds.currentUnit(q=True, angle=True)
out_rx = cmds.getAttr(c + ".rotateX")
out_ro = cmds.xform(c, q=True, ro=True)
out_ro_ws = cmds.xform(c, q=True, ws=True, ro=True)
