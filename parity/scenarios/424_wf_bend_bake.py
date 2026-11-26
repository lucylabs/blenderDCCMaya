"""Workflow: bent plank. Long subdivided cube, nonlinear bend (curvature 90), deformer moved, history deleted."""
PARITY = {"tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyCube(w=6, h=0.2, d=1, sx=12, n="plank")[0]
bend, handle = cmds.nonLinear(p, type="bend", curvature=90)
cmds.rotate(0, 0, 90, handle)
cmds.delete(p, constructionHistory=True)
out_bbox = cmds.exactWorldBoundingBox(p)
