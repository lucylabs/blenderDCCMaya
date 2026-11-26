"""setDrivenKeyframe: locator translateX 0 -> 10 drives cube translateY 0 -> 5; driven values at 2.5, 10, 20, -5."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cube = cmds.polyCube()[0]
cmds.setDrivenKeyframe(cube + ".translateY", currentDriver=loc + ".translateX", driverValue=0, value=0)
cmds.setDrivenKeyframe(cube + ".translateY", currentDriver=loc + ".translateX", driverValue=10, value=5)
out_ty = []
for x in (2.5, 10, 20, -5):
    cmds.setAttr(loc + ".translateX", x)
    out_ty.append(cmds.getAttr(cube + ".translateY"))
