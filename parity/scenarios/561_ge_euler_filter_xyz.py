"""Euler Filter on rotateX/Y/Z together (filterCurve on the object: its three rotate curves): a 180-degree jump in Y with X/Z flips."""
PARITY = {"issues": [192, 110], "tol": {"out": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
keys = ((1, (0, 10, 0)), (5, (0, 80, 0)), (10, (180, 100, 180)), (15, (180, 170, 180)))
for t, (x, y, z) in keys:
    cmds.setKeyframe(c, attribute="rotateX", t=t, v=x)
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=y)
    cmds.setKeyframe(c, attribute="rotateZ", t=t, v=z)
cmds.filterCurve(c)
out_vals = [cmds.keyframe(c, attribute=a, q=True, valueChange=True) for a in ("rotateX", "rotateY", "rotateZ")]
