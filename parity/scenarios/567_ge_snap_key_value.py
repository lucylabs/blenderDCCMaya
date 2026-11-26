"""snapKey -valueMultiple 0.5 -timeMultiple 2: values and times snapped."""
PARITY = {"issues": [192], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0.3), (4, 1.74), (9, -0.8)):
    cmds.setKeyframe(c, attribute="translateZ", t=t, v=v)
cmds.snapKey(c, attribute="translateZ", valueMultiple=0.5, timeMultiple=2)
out_times = cmds.keyframe(c, attribute="translateZ", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateZ", q=True, valueChange=True)
