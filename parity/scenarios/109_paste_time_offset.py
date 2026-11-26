"""copyKey a rotateY curve and pasteKey it at time 30 with -option insert on another cube."""
PARITY = {"issues": [467], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.setKeyframe(a, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(a, attribute="rotateY", t=10, v=180)
cmds.setKeyframe(b, attribute="rotateY", t=1, v=5)
cmds.setKeyframe(b, attribute="rotateY", t=20, v=50)
cmds.copyKey(a, attribute="rotateY", time=(1, 10))
cmds.pasteKey(b, attribute="rotateY", time=(30, 30), option="insert")
out_times = cmds.keyframe(b, attribute="rotateY", q=True, timeChange=True)
out_values = cmds.keyframe(b, attribute="rotateY", q=True, valueChange=True)
