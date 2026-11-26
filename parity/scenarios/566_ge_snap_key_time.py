"""Graph Editor > Keys > Snap (snapKey -timeMultiple 1): keys at 2.4, 5.6, 8.5 snap to whole frames."""
PARITY = {"issues": [192], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((2.4, 1), (5.6, 3), (8.5, 2)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.snapKey(c, attribute="translateX", timeMultiple=1)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
