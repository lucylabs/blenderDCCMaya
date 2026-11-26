"""Edit > Delete by Type > Channels (delete -channels): keys of a cube removed, values stay at the current time."""
PARITY = {"issues": [369], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.setKeyframe(cube, attribute="translateX", t=1, v=0)
cmds.setKeyframe(cube, attribute="translateX", t=10, v=4)
cmds.setKeyframe(cube, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(cube, attribute="rotateY", t=10, v=90)
cmds.currentTime(5)
cmds.delete(cube, channels=True)
out_keycount = cmds.keyframe(cube, q=True, keyframeCount=True)
out_tx = cmds.getAttr(cube + ".translateX")
