"""Graph Editor > Keys > Convert to Breakdown on frame 10 (keyframe -breakdown true): its value follows its neighbours when they move."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Keys/Convert to Breakdown', 'Dope Sheet/Keys/Convert to Breakdown']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.keyframe(c, attribute="translateX", time=(10, 10), e=True, breakdown=True)
out_bd = cmds.keyframe(c, attribute="translateX", q=True, breakdown=True)
cmds.keyframe(c, attribute="translateX", time=(15, 15), e=True, relative=True, valueChange=4)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
