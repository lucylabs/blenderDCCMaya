"""currentUnit -linear mm after a move in cm: getAttr / xform -ws / bbox read back in millimetres (back to cm at the end)."""
PARITY = {"issues": [229], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.move(2, 3, 4, c)
cmds.rotate(45, 0, 0, c)
out_set = cmds.currentUnit(linear="mm")
out_unit = cmds.currentUnit(q=True, linear=True)
out_full = cmds.currentUnit(q=True, linear=True, fullName=True)
out_t = cmds.getAttr(c + ".translate")[0]
out_ws = cmds.xform(c, q=True, ws=True, t=True)
out_bb = cmds.xform(c, q=True, ws=True, boundingBox=True)
cmds.currentUnit(linear="cm")
