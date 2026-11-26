"""Key > Bake Simulation variant: bake 5-10 of a keyed cube with preserveOutsideKeys on (keys at 1 and 20 kept)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube()[0]
cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
cmds.setKeyframe(c, attribute="translateY", t=20, v=19)
cmds.bakeResults(c, t=(5, 10), simulation=True, preserveOutsideKeys=True, attribute=["ty"])
out_times = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
