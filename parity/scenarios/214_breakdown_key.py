"""setKeyframe -breakdown at 10 between keys at 1 and 20: keyframe -q -breakdown."""
PARITY = {"issues": [496], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.setKeyframe(cube, attribute="translateY", t=1, v=0)
cmds.setKeyframe(cube, attribute="translateY", t=20, v=10)
cmds.setKeyframe(cube, attribute="translateY", t=10, v=8, breakdown=True)
out_breakdown = cmds.keyframe(cube, attribute="translateY", q=True, breakdown=True)
out_times = cmds.keyframe(cube, attribute="translateY", q=True, timeChange=True)
