"""Mesh > Fill Hole (polyCloseBorder) on a cylinder with both caps deleted: two 8-sided faces."""
PARITY = {"issues": [337, 463], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=1, n='cyl')[0]
cmds.delete(m + '.f[8:9]')
out_node = cmds.polyCloseBorder(m)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
