"""Graph Editor > Edit > Copy keys 1-10, Paste at frame 30 (pasteKey -option merge)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Copy', 'Graph Editor/Edit/Paste', 'Dope Sheet/Edit/Copy', 'Dope Sheet/Edit/Paste']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.copyKey(c, attribute="translateX", time=(1, 10))
cmds.pasteKey(c, attribute="translateX", time=(30, 30), option="merge")
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
