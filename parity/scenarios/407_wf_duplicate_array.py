"""Workflow: Duplicate Special array. A step moved off-centre, duplicated 10 times with translate 0.5 Y and
rotate 36 Y relative per copy (duplicate -rr + xform -r)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

step = cmds.polyCube(w=3, h=0.2, d=1, n="step")[0]
cmds.move(1.5, 0, 0, step + ".vtx[*]", r=True)
prev = step
out_names = []
for i in range(10):
    prev = cmds.duplicate(prev, rr=True)[0]
    cmds.xform(prev, r=True, t=(0, 0.5, 0), ro=(0, 36, 0))
    out_names.append(prev)
out_last = cmds.xform(prev, q=True, ws=True, matrix=True)
