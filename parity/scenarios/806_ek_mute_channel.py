"""Mute translateX at frame 4 (mute box.tx): the channel holds 3 at other frames; rotateY still animates."""
PARITY = {"issues": [111], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=9)
cmds.setKeyframe(c, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateY", t=10, v=90)
cmds.currentTime(4)

out_mute = cmds.mute(c + ".translateX")
out_q = cmds.mute(c + ".translateX", q=True)
cmds.currentTime(10)
out_values = [cmds.getAttr(c + ".translateX"), cmds.getAttr(c + ".rotateY")]
