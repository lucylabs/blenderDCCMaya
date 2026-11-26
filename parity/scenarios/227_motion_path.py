"""Attach to Motion Path (pathAnimation -fractionMode, no follow, frames 1-24) on a cubic curve: positions at 1/6/12/24."""
PARITY = {"issues": [138, 453], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (5, 0, 0), (10, 5, 0), (15, 5, 5)])
cube = cmds.polyCube()[0]
out_mp = cmds.pathAnimation(cube, c=crv, startTimeU=1, endTimeU=24, fractionMode=True, follow=False)
out_pos = {}
for f in (1, 6, 12, 24):
    cmds.currentTime(f)
    out_pos[str(f)] = cmds.xform(cube, q=True, ws=True, t=True)
