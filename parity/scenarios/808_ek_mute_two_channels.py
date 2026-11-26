"""Mute translateX and rotateY at frame 4: both hold; mute -q lists them."""
PARITY = {"issues": [111], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=9)
cmds.setKeyframe(c, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateY", t=10, v=90)
cmds.currentTime(4)

cmds.mute([c + ".translateX", c + ".rotateY"])
out_q = [cmds.mute(c + "." + a, q=True) for a in ("translateX", "rotateY", "translateY")]
cmds.currentTime(10)
out_values = [cmds.getAttr(c + ".translateX"), cmds.getAttr(c + ".rotateY")]
