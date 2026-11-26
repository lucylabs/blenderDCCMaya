"""setKeyframe -insert at frame 8 between keys 1/20: the curve keeps its shape."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.setKeyframe(cube, attribute="translateY", t=1, v=0)
cmds.setKeyframe(cube, attribute="translateY", t=20, v=10)
cmds.setKeyframe(cube, attribute="translateY", t=8, insert=True)
out_values = cmds.keyframe(cube, attribute="translateY", q=True, valueChange=True)
