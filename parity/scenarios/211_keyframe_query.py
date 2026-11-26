"""keyframe -q with -time ranges, -index, -keyframeCount, -eval at an in-between frame."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, v in ((1, 0), (5, 2), (10, 8), (20, 3)):
    cmds.setKeyframe(cube, attribute="translateX", t=t, v=v)
out_vc_range = cmds.keyframe(cube, attribute="translateX", q=True, valueChange=True, time=(4, 12))
out_tc_index = cmds.keyframe(cube, attribute="translateX", q=True, timeChange=True, index=(1, 2))
out_kc = cmds.keyframe(cube, attribute="translateX", q=True, keyframeCount=True)
out_eval7 = cmds.keyframe(cube, attribute="translateX", q=True, eval=True, time=(7, 7))
