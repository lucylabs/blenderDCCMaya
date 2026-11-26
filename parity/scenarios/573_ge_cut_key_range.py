"""Graph Editor > Edit > Delete (cutKey -clear -time 4:8) on translateX and rotateY; remaining keys."""
PARITY = {"issues": [192], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t in (1, 3, 5, 7, 9):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=t)
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=10 * t)
cmds.cutKey(c, attribute=["translateX", "rotateY"], time=(4, 8), clear=True)
out_tx = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_ry = cmds.keyframe(c, attribute="rotateY", q=True, valueChange=True)
