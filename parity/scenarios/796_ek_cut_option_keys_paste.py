"""Cut Keys 5:10 (option keys) then Paste Keys at 30 on the same channel: the clipboard lands at 30."""
PARITY = {"issues": [467], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 3), (20, 0)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.cutKey(c, attribute="translateX", time=(5, 10), option="keys")
cmds.pasteKey(c, attribute="translateX", time=(30, 30))
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
