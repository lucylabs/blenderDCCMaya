"""pathAnimation -follow -fa x -ua y (world up vector) on a cubic curve: rotations at 1/12/24."""
PARITY = {"issues": [138, 453], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (5, 0, 0), (10, 5, 0), (15, 5, 5)])
cube = cmds.polyCube()[0]
cmds.pathAnimation(cube, c=crv, startTimeU=1, endTimeU=24, fractionMode=True, follow=True, followAxis="x",
                   upAxis="y", worldUpType="vector", worldUpVector=(0, 1, 0))
out_rot = {}
for f in (1, 12, 24):
    cmds.currentTime(f)
    out_rot[str(f)] = cmds.xform(cube, q=True, ws=True, ro=True)
