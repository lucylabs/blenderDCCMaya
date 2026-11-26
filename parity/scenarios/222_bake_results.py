"""bakeResults -simulation of a cube point-constrained to a keyed locator (frames 1-10), constraint deleted."""
PARITY = {"issues": [469, 128], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.setKeyframe(loc, attribute="translateX", t=1, v=0)
cmds.setKeyframe(loc, attribute="translateX", t=10, v=9)
cmds.setKeyframe(loc, attribute="translateY", t=1, v=0)
cmds.setKeyframe(loc, attribute="translateY", t=10, v=3)
cube = cmds.polyCube()[0]
con = cmds.pointConstraint(loc, cube)[0]
cmds.bakeResults(cube, t=(1, 10), simulation=True, attribute=["tx", "ty", "tz"])
cmds.delete(con)
out_times = cmds.keyframe(cube, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(cube, attribute="translateY", q=True, valueChange=True)
