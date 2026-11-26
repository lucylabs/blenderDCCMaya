"""Workflow: mirror geometry. 2x2x2 cube, -X half deleted, a vertex pulled, Mesh > Mirror across world X with merge."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(sx=2, sy=2, sz=2, n="half")[0]
# the -X half, picked in the viewport (face centers x < 0 in Maya)
neg = ["%s.f[%d]" % (c, i) for i in (0, 2, 4, 6, 8, 10, 12, 14, 20, 21, 22, 23)]
cmds.delete(neg)
cmds.move(0.3, 0.2, 0, c + ".vtx[1]", r=True)
out_node = cmds.polyMirrorFace(c, ws=True, cutMesh=1, axis=0, axisDirection=1, mergeMode=1,
                               mergeThresholdType=0, mergeThreshold=0.001, mirrorAxis=2, mirrorPosition=0, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
