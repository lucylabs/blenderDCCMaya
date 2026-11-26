"""Workflow: constraint chain. A keyed driver locator; cube A parent constraint (maintain offset), cube B point
constraint with offset, cube C orient constraint with offset; bake 1-10 (simulation), delete constraints."""
PARITY = {"tol": {"angle": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

drv = cmds.spaceLocator(n="driver")[0]
cmds.setKeyframe(drv, attribute="translateX", t=1, v=0)
cmds.setKeyframe(drv, attribute="translateX", t=10, v=6)
cmds.setKeyframe(drv, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(drv, attribute="rotateY", t=10, v=90)
a = cmds.polyCube(n="boxA")[0]
cmds.move(0, 2, 0, a)
b = cmds.polyCube(n="boxB")[0]
c = cmds.polyCube(n="boxC")[0]
cmds.move(0, 0, 3, c)
cons = [cmds.parentConstraint(drv, a, maintainOffset=True)[0],
        cmds.pointConstraint(drv, b, offset=(0, 1, -2))[0],
        cmds.orientConstraint(drv, c, offset=(10, 0, 0))[0]]
cmds.bakeResults([a, b, c], t=(1, 10), simulation=True, attribute=["tx", "ty", "tz", "rx", "ry", "rz"])
cmds.delete(cons)
out_samples = {}
for f in (1, 4, 10):
    cmds.currentTime(f)
    out_samples[str(f)] = [cmds.xform(n, q=True, ws=True, matrix=True) for n in (a, b, c)]
cmds.currentTime(4)
out_keys = cmds.keyframe(a, attribute="translateX", q=True, timeChange=True)
