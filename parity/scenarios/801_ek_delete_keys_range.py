"""Edit > Keys > Delete Keys over 3:12 (cutKey -clear): keys 5 and 10 removed, clipboard untouched."""
PARITY = {"issues": [467], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 3), (20, 0)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.copyKey(c, attribute="translateX", time=(15, 20))
cmds.cutKey(c, attribute="translateX", time=(3, 12), clear=True)
cmds.pasteKey(c, attribute="translateX", time=(40, 40))
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
