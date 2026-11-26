"""Edit > Keys > Cut Keys, time 3:12, option curve: keys 5 and 10 go, keys at 3 and 12 keep the curve's shape there."""
PARITY = {"issues": [467], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 3), (20, 0)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.cutKey(c, attribute="translateX", time=(3, 12), option="curve")
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
