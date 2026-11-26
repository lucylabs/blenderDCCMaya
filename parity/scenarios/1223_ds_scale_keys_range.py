"""Dope Sheet > Edit > Scale on keys 5-15 only, time x0.5 about frame 10."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Dope Sheet/Edit/Scale']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.scaleKey(c, attribute="translateX", time=(5, 15), timeScale=0.5, timePivot=10)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
