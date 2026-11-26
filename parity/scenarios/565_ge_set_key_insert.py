"""Key > Set Key with -insert (setKeyframe -insert) at frame 7 keeps the curve's value; then key count and values."""
PARITY = {"issues": [192], "tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 9)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.currentTime(7)
before = cmds.getAttr(c + ".translateY")
cmds.setKeyframe(c, attribute="translateY", insert=True, t=7)
out_before = before
out_after = cmds.getAttr(c + ".translateY", time=7)
out_times = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
out_mid = [cmds.getAttr(c + ".translateY", time=t) for t in (3, 5, 9)]
