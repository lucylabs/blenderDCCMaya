"""Curves > Pre/Post Infinity linear with spline keys: the end tangents extend the curve; sampled outside the range."""
PARITY = {"issues": [192], "tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 4), (10, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.keyTangent(c, attribute="translateX", inTangentType="spline", outTangentType="spline")
cmds.setInfinity(c, attribute="translateX", preInfinite="linear", postInfinite="linear")
out_samples = [cmds.getAttr(c + ".translateX", time=t) for t in (-5, 0, 3, 12, 20)]
