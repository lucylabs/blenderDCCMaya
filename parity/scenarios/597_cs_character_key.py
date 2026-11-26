"""setKeyframe on a character set keys every member attribute; keys moved by keyframe; evaluated translateX."""
PARITY = {"issues": [103, 104], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
ch = cmds.character(c + ".translateX", c + ".translateY", c + ".rotateY", name="hero")
cmds.currentTime(1)
cmds.setKeyframe(ch)
cmds.setAttr(c + ".translateX", 4)
cmds.setAttr(c + ".rotateY", 45)
cmds.currentTime(10)
cmds.setKeyframe(ch)
out_keyed = sorted(cmds.keyframe(c, q=True, name=True) or [])
out_count = cmds.keyframe(ch, q=True, keyframeCount=True)
cmds.currentTime(5)
