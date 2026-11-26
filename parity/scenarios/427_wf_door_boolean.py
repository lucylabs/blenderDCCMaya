"""Workflow: wall with a door opening. Wall cube minus a door cube (polyCBoolOp difference), history deleted,
renamed."""
PARITY = {"tol": {}, "skip": ["uvs", "points"]}

import maya.cmds as cmds

wall = cmds.polyCube(w=6, h=3, d=0.3, n="wall")[0]
cmds.move(0, 1.5, 0, wall)
door = cmds.polyCube(w=1, h=2.2, d=1, n="door_cut")[0]
cmds.move(1, 1.0, 0, door)
res = cmds.polyCBoolOp(wall, door, op=2, ch=1)[0]
cmds.delete(res, constructionHistory=True)
res = cmds.rename(res, "wall_geo")
out_counts = cmds.polyEvaluate(res, face=True)
out_bbox = cmds.exactWorldBoundingBox(res)
