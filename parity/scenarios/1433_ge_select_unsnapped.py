"""Graph Editor > Edit > Select Unsnapped (selectKey -unsnappedKeys) with keys at 1, 4.5, 8, 10.25."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Select Unsnapped', 'Dope Sheet/Edit/Select Unsnapped']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (4.5, 2), (8, 4), (10.25, 1)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.selectKey(c, attribute="translateX", unsnappedKeys=True)
out_sel = cmds.keyframe(c, attribute="translateX", q=True, selected=True, timeChange=True)
