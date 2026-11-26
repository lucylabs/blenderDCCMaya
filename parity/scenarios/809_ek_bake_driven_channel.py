"""Key > Bake Channel (bakeResults box.ty -t 1:5) of a driven key channel driven by a keyed locator: time keys 1-5."""
PARITY = {"issues": [128, 469], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator(n="drv")[0]
cmds.setKeyframe(loc, attribute="translateX", t=1, v=0)
cmds.setKeyframe(loc, attribute="translateX", t=5, v=4)
c = cmds.polyCube(n="box")[0]
cmds.setDrivenKeyframe(c + ".translateY", currentDriver=loc + ".translateX", driverValue=0, value=0)
cmds.setDrivenKeyframe(c + ".translateY", currentDriver=loc + ".translateX", driverValue=4, value=8)
cmds.bakeResults(c + ".translateY", t=(1, 5), sampleBy=1)
out_times = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
out_driver = cmds.listConnections(c + ".translateY", source=True, destination=False)
