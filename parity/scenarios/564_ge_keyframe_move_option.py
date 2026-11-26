"""keyframe -edit -option move: moving the key at 5 by +3 (to 8, between 5 and 10) keeps the other keys."""
PARITY = {"issues": [192], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 4), (10, 2), (15, 6)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.keyframe(c, attribute="translateY", edit=True, time=(5, 5), relative=True, timeChange=3, option="move")
out_times = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
