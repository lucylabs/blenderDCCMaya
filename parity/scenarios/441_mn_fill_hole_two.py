"""Mesh > Fill Hole on a sphere with two separate holes (top cap faces and one side face deleted)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.polySphere(sx=8, sy=6, n="s")[0]
cmds.delete(s + ".f[40:47]", s + ".f[10]")
out_before = cmds.polyEvaluate(s, face=True)
out_node = cmds.polyCloseBorder(s, ch=1)
out_after = cmds.polyEvaluate(s, face=True, vertex=True)
