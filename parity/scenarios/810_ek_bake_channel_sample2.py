"""bakeResults on one channel of a constrained cube, -sampleBy 2 over 1:9, constraint kept."""
PARITY = {"issues": [128, 469], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator(n="drv")[0]
cmds.setKeyframe(loc, attribute="translateZ", t=1, v=0)
cmds.setKeyframe(loc, attribute="translateZ", t=9, v=8)
c = cmds.polyCube(n="box")[0]
cmds.pointConstraint(loc, c)
cmds.bakeResults(c + ".translateZ", t=(1, 9), sampleBy=2, simulation=True)
out_times = cmds.keyframe(c, attribute="translateZ", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateZ", q=True, valueChange=True)
