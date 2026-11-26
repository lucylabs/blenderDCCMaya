"""Dope Sheet > Edit > Transformation Tools > Move Keys: keys 10-20 moved +3 frames (keyframe -relative -timeChange)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Dope Sheet/Edit/Transformation Tools/Move Keys Tool', 'Graph Editor/Edit/Transformation Tools/Move Keys Tool']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.keyframe(c, attribute="translateX", time=(10, 20), e=True, relative=True, timeChange=3)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
