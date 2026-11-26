"""Key > Bake Simulation variant: sampleBy 2 over 1-11 of a point-constrained cube; constraint deleted."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.setKeyframe(loc, attribute="translateX", t=1, v=0)
cmds.setKeyframe(loc, attribute="translateX", t=11, v=10)
cube = cmds.polyCube()[0]
con = cmds.pointConstraint(loc, cube)[0]
cmds.bakeResults(cube, t=(1, 11), simulation=True, sampleBy=2, attribute=["tx"])
cmds.delete(con)
out_times = cmds.keyframe(cube, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(cube, attribute="translateX", q=True, valueChange=True)
