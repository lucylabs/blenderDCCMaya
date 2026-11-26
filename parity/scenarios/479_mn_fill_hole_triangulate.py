"""Mesh > Fill Hole then Mesh > Triangulate of only the new face (a 12-sided cylinder without its top cap)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCylinder(sx=12, sy=1, n="c")[0]
cmds.delete(c + ".f[13]")
cmds.polyCloseBorder(c, ch=1)
n = cmds.polyEvaluate(c, face=True)
out_node = cmds.polyTriangulate("%s.f[%d]" % (c, n - 1), ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True, triangle=True)
