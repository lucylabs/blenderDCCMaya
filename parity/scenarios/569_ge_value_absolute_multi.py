"""keyframe -edit -absolute -valueChange 5 on the keys in time range 3-8, and -relative -timeChange 2 on all keys."""
PARITY = {"issues": [192], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (4, 1), (7, 2), (10, 3)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.keyframe(c, attribute="translateY", edit=True, time=(3, 8), absolute=True, valueChange=5)
out_vals = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
cmds.keyframe(c, attribute="translateY", edit=True, relative=True, timeChange=2)
out_times = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
