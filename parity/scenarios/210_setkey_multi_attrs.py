"""setKeyframe on several attributes at once (-at tx ry sz) at 1 and 10 after setAttr; evaluated at frame 5."""
PARITY = {"issues": [37], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.setKeyframe(cube, attribute=["translateX", "rotateY", "scaleZ"], t=1)
cmds.setAttr(cube + ".translateX", 4)
cmds.setAttr(cube + ".rotateY", 90)
cmds.setAttr(cube + ".scaleZ", 2)
cmds.setKeyframe(cube, attribute=["translateX", "rotateY", "scaleZ"], t=10)
cmds.currentTime(5)
out_keycount = cmds.keyframe(cube, q=True, keyframeCount=True)
out_attrs = sorted(cmds.keyframe(cube, q=True, name=True))
