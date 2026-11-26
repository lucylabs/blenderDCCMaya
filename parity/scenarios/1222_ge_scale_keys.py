"""Graph Editor > Edit > Scale (scaleKey) time x2 about frame 1, value x0.5."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Scale', 'Dope Sheet/Edit/Scale']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.scaleKey(c, attribute="translateX", timeScale=2, timePivot=1, valueScale=0.5, valuePivot=0)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
