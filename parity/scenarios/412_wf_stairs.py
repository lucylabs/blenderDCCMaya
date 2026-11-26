"""Workflow: model stairs. A step cube; the front-top region built by extruding the front face forward and the top
face up four times (localTranslateZ), then center pivot and freeze."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

st = cmds.polyCube(w=2, h=0.3, d=0.5, n="stairs")[0]
# polyCube faces: 0 front(+Z) 1 top 2 back 3 bottom 4 right 5 left
for i in range(4):
    cmds.polyExtrudeFacet(st + ".f[1]", localTranslateZ=0.3, ch=1)
    cmds.polyExtrudeFacet(st + ".f[2]", localTranslateZ=0.5, ch=1)
cmds.xform(st, centerPivots=True)
cmds.makeIdentity(st, apply=True, t=1, r=1, s=1)
out_counts = cmds.polyEvaluate(st, vertex=True, face=True)
out_bbox = cmds.exactWorldBoundingBox(st)
