"""Post Infinity cycle with offset (cycleRelative) and Pre Infinity oscillate; linear tangents; sampled."""
PARITY = {"issues": [192], "tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 2), (9, 1)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.keyTangent(c, attribute="translateY", inTangentType="linear", outTangentType="linear")
cmds.setInfinity(c, attribute="translateY", preInfinite="oscillate", postInfinite="cycleRelative")
out_samples = [cmds.getAttr(c + ".translateY", time=t) for t in (-6, -3, 3, 11, 13, 17, 21)]
out_inf = [cmds.setInfinity(c, attribute="translateY", q=True, preInfinite=True),
           cmds.setInfinity(c, attribute="translateY", q=True, postInfinite=True)]
