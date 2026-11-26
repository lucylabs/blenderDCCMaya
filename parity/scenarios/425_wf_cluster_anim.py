"""Workflow: animate a few vertices with a cluster. Cylinder top ring clustered, cluster handle keyed (translate and
scale), sampled at frame 5."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCylinder(r=1, h=2, sx=8, sy=2, n="tube")[0]
top = ["%s.vtx[%d]" % (c, i) for i in range(16, 24)]
cl, h = cmds.cluster(top, n="top_cl")
cmds.setKeyframe(h, attribute="translateY", t=1, v=0)
cmds.setKeyframe(h, attribute="translateY", t=10, v=2)
cmds.setKeyframe(h, attribute="scaleX", t=1, v=1)
cmds.setKeyframe(h, attribute="scaleX", t=10, v=0.5)
cmds.currentTime(5)
out_pt = cmds.pointPosition(c + ".vtx[16]", world=True)
