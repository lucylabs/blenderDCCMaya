"""Edit > Delete by Type > Static Channels (delete -staticChannels): flat curves go, the moving one stays."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.setKeyframe(cube, attribute="translateX", t=1, v=0)
cmds.setKeyframe(cube, attribute="translateX", t=10, v=5)
cmds.setKeyframe(cube, attribute="translateY", t=1, v=2)
cmds.setKeyframe(cube, attribute="translateY", t=10, v=2)
cmds.setKeyframe(cube, attribute="rotateZ", t=1, v=0)
cmds.setKeyframe(cube, attribute="rotateZ", t=10, v=0)
cmds.delete(cube, staticChannels=True)
out_keycount = cmds.keyframe(cube, q=True, keyframeCount=True)
out_ty = cmds.getAttr(cube + ".translateY")
