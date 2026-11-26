"""Copy Keys 1:10, Paste Keys at 12 option insert, copies 2: two copies and later keys pushed."""
PARITY = {"issues": [467], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="src")[0]
b = cmds.polyCube(n="dst")[0]
for t, v in ((1, 0), (5, 4), (10, 2)):
    cmds.setKeyframe(a, attribute="translateY", t=t, v=v)
for t, v in ((1, 1), (8, 7), (20, 3)):
    cmds.setKeyframe(b, attribute="translateY", t=t, v=v)
cmds.copyKey(a, attribute="translateY", time=(1, 10))
cmds.pasteKey(b, attribute="translateY", time=(12, 12), option="insert", copies=2)
out_times = cmds.keyframe(b, attribute="translateY", q=True, timeChange=True)
out_values = cmds.keyframe(b, attribute="translateY", q=True, valueChange=True)
