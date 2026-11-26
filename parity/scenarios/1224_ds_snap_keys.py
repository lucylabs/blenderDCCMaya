"""Dope Sheet > Edit > Snap (snapKey) keys moved to fractional times."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Dope Sheet/Edit/Snap', 'Graph Editor/Edit/Snap']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.keyframe(c, attribute="translateX", time=(5, 10), relative=True, timeChange=0.4)
cmds.snapKey(c, attribute="translateX")
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
