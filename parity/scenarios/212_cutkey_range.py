"""cutKey -time 5:15 on five translateX keys: the remaining keys and the curve between them."""
PARITY = {"issues": [467], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 3), (20, 0)):
    cmds.setKeyframe(cube, attribute="translateX", t=t, v=v)
cmds.cutKey(cube, attribute="translateX", time=(5, 15))
out_times = cmds.keyframe(cube, attribute="translateX", q=True, timeChange=True)
