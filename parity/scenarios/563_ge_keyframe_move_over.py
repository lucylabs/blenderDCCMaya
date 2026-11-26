"""keyframe -edit -option over: the key at 5 moved by +5 onto the key at 10: Maya keeps
both keys (one at 10 - 1.7e-7), nothing is replaced."""
PARITY = {"issues": [192], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 4), (10, 2), (15, 6)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.keyframe(c, attribute="translateY", edit=True, time=(5, 5), relative=True, timeChange=5, option="over")
out_times = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
