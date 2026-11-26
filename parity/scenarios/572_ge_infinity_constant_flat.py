"""Pre/Post Infinity constant (default) with flat tangents vs spline: values before / after the range."""
PARITY = {"issues": [192], "tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 1), (6, 3)):
    cmds.setKeyframe(c, attribute="translateZ", t=t, v=v)
cmds.keyTangent(c, attribute="translateZ", inTangentType="flat", outTangentType="flat")
out_inf = [cmds.setInfinity(c, attribute="translateZ", q=True, preInfinite=True),
           cmds.setInfinity(c, attribute="translateZ", q=True, postInfinite=True)]
out_samples = [cmds.getAttr(c + ".translateZ", time=t) for t in (-3, 2, 3.5, 5, 9)]
