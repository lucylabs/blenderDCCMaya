"""Graph Editor > Curves > Simplify Curve (filterCurve -filter simplify -timeTolerance 0.05): a dense linear-ish
curve (keys every frame on a straight line with one bump) loses its redundant keys."""
PARITY = {"issues": [192], "tol": {"out": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t in range(1, 21):
    v = t * 0.5 + (2.0 if t == 10 else 0.0)
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.filterCurve(c, filter="simplify", timeTolerance=0.05)
out_count = cmds.keyframe(c, attribute="translateX", q=True, keyframeCount=True)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
