"""keyframe -edit -relative -valueChange 2 on keys 2-3 (index range) of four keys; others unchanged."""
PARITY = {"issues": [192], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (4, 1), (7, 2), (10, 3)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.keyframe(c, attribute="translateY", edit=True, index=(1, 2), relative=True, valueChange=2)
out_vals = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
