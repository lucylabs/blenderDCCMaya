"""Key > Set Breakdown at 11 between keys 1 and 21; move key 21 -> 41: the breakdown keeps its relative time (21)."""
PARITY = {"issues": [496], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
cmds.setKeyframe(c, attribute="translateY", t=21, v=10)
cmds.setKeyframe(c, attribute="translateY", t=11, v=8, breakdown=True)

cmds.keyframe(c, attribute="translateY", time=(21, 21), timeChange=41, absolute=True)
out_breakdown = cmds.keyframe(c, attribute="translateY", q=True, breakdown=True)

out_times = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
