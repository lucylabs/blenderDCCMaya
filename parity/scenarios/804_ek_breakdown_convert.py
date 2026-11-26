"""keyframe -e -breakdown true on a normal key and false on the breakdown: breakdown list swaps."""
PARITY = {"issues": [496], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
cmds.setKeyframe(c, attribute="translateY", t=21, v=10)
cmds.setKeyframe(c, attribute="translateY", t=11, v=8, breakdown=True)

cmds.setKeyframe(c, attribute="translateY", t=31, v=2)
cmds.keyframe(c, attribute="translateY", time=(21, 21), breakdown=True)
cmds.keyframe(c, attribute="translateY", time=(11, 11), breakdown=False)
out_breakdown = cmds.keyframe(c, attribute="translateY", q=True, breakdown=True)
