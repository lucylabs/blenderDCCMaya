"""Graph Editor > Curves > Euler Filter (filterCurve, default euler): rotateX keyed 0, 170, -170, -10 (a 340 deg
flip) is unrolled."""
PARITY = {"issues": [192, 110], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 170), (10, -170), (15, -10)):
    cmds.setKeyframe(c, attribute="rotateX", t=t, v=v)
cmds.filterCurve(c)
out_crv = cmds.listConnections(c + ".rotateX", type="animCurve")
out_vals = cmds.keyframe(c, attribute="rotateX", q=True, valueChange=True)
out_times = cmds.keyframe(c, attribute="rotateX", q=True, timeChange=True)
