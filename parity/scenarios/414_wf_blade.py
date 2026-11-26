"""Workflow: model a blade. Thin long cube, an edge loop inserted (polySplitRing), tip vertices merged to center,
edge vertices scaled thin."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

b = cmds.polyCube(w=0.6, h=4, d=0.1, sy=2, n="blade")[0]
cmds.polySplitRing(b + ".e[0:5]", splitType=1, weight=0.5, smoothingAngle=30, fixQuads=1, ch=1)
top = [v for v in cmds.ls(b + ".vtx[*]", flatten=True) if cmds.pointPosition(v, world=True)[1] > 1.99]
out_top = len(top)
cmds.polyMergeVertex(top, distance=10, ch=1)
cmds.scale(1, 1, 0.2, b + ".vtx[*]", relative=True)
out_counts = cmds.polyEvaluate(b, vertex=True, face=True, edge=True)
out_bbox = cmds.exactWorldBoundingBox(b)
