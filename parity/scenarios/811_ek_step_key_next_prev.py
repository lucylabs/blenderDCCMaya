"""Playback > Next / Previous Key (findKeyframe -which next / previous from frame 7) and first / last."""
PARITY = {"issues": [467], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 3), (20, 0)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)

cmds.currentTime(7)
out_next = cmds.findKeyframe(c, which="next")
out_prev = cmds.findKeyframe(c, which="previous")
out_first = cmds.findKeyframe(c, which="first")
out_last = cmds.findKeyframe(c, which="last")
cmds.currentTime(out_next)
out_time = cmds.currentTime(q=True)
