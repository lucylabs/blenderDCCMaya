"""Graph Editor > Edit > Cut on the keys at 5-10 (cutKey -time 5:10, default option)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Cut', 'Dope Sheet/Edit/Cut']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.cutKey(c, attribute="translateX", time=(5, 10))
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
