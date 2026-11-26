"""Mute translateX then Unmute (mute -disable -force): the channel animates again."""
PARITY = {"issues": [111], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=9)
cmds.setKeyframe(c, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateY", t=10, v=90)
cmds.currentTime(4)

cmds.mute(c + ".translateX")
cmds.mute(c + ".translateX", disable=True, force=True)
out_q = cmds.mute(c + ".translateX", q=True)
cmds.currentTime(10)
out_values = [cmds.getAttr(c + ".translateX"), cmds.getAttr(c + ".rotateY")]
out_mute_nodes = cmds.ls(type="mute")
