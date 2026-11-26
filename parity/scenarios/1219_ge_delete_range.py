"""Graph Editor > Edit > Delete on the keys at 10-15 (cutKey -clear)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Delete', 'Dope Sheet/Edit/Delete']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.cutKey(c, attribute="translateX", time=(10, 15), clear=True)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
