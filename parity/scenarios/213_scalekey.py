"""scaleKey -ts 2 -tp 1 -vs 0.5 -vp 0 on translateX keys 1/10/20."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, v in ((1, 0), (10, 8), (20, 4)):
    cmds.setKeyframe(cube, attribute="translateX", t=t, v=v)
cmds.scaleKey(cube, attribute="translateX", time=(1, 20), timeScale=2, timePivot=1, valueScale=0.5, valuePivot=0)
out_times = cmds.keyframe(cube, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(cube, attribute="translateX", q=True, valueChange=True)
