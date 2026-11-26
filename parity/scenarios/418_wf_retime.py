"""Workflow: block and retime. tx/ry keys on 1/10/20, a breakdown at 15, keys scaled to 1-40 (scaleKey), shifted
+5 (keyframe -tc relative), sampled."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="mover")[0]
for t, tx, ry in ((1, 0, 0), (10, 4, 45), (20, 10, 90)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=tx)
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=ry)
cmds.setKeyframe(c, attribute="translateX", t=15, v=8, breakdown=True)
cmds.scaleKey(c, time=(1, 20), timeScale=2, timePivot=1)
cmds.keyframe(c, edit=True, relative=True, timeChange=5)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_bd = cmds.keyframe(c, attribute="translateX", q=True, breakdown=True)
out_samples = {}
for f in (6, 20, 30, 45):
    cmds.currentTime(f)
    out_samples[str(f)] = [cmds.getAttr(c + ".translateX"), cmds.getAttr(c + ".rotateY")]
cmds.currentTime(1)
