"""Key > Hold Current Keys (setKeyframe -insert on the selection) at 5: a key on the animated channel only, curve unchanged."""
PARITY = {"issues": [467], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=9)
cmds.currentTime(5)
cmds.select(c)
cmds.setKeyframe(insert=True)
out_curves = sorted(cmds.keyframe(c, q=True, name=True))
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_samples = [cmds.getAttr(c + ".translateX", time=t) for t in (1, 3, 5, 7, 10)]
