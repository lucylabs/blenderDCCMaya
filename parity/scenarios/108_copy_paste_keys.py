"""copyKey translateY of one cube, pasteKey onto another (default merge), then cutKey a key."""
PARITY = {"issues": [467], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.setKeyframe(a, attribute="translateY", t=1, v=0)
cmds.setKeyframe(a, attribute="translateY", t=12, v=6)
cmds.setKeyframe(a, attribute="translateY", t=24, v=0)
cmds.copyKey(a, attribute="translateY")
cmds.pasteKey(b, attribute="translateY")
out_b_times = cmds.keyframe(b, attribute="translateY", q=True, timeChange=True)
cmds.cutKey(a, attribute="translateY", time=(12, 12))
out_a_times = cmds.keyframe(a, attribute="translateY", q=True, timeChange=True)
