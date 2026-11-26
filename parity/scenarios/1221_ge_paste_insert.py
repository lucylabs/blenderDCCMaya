"""Graph Editor > Edit > Paste with -option insert at frame 5 (keys after shift right)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Paste', 'Dope Sheet/Edit/Paste']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.copyKey(c, attribute="translateX", time=(1, 5))
cmds.pasteKey(c, attribute="translateX", time=(5, 5), option="insert")
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
