"""polyMergeEdge (Merge Edge Tool) of the touching border edges of two combined 1 x 1 planes."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n='pa')[0]
b = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n='pb')[0]
cmds.move(1, 0, 0, b)
m = cmds.polyUnite(a, b, ch=False, n='merged')[0]
cmds.polyMergeEdge(m, fe=2, se=5, mm=1)
out_counts = cmds.polyEvaluate(m, v=True, f=True, e=True)
