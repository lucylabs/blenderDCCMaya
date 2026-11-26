"""Mesh > Mirror of a cone moved to z=2, axis Z, direction - (axisDirection 0), mirrorAxis 0 with mirrorPosition 0
(from cmds the plane is at mirrorPosition: world z=0), merge on."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCone(r=1, h=2, sx=6, n="c")[0]
cmds.move(0, 0, 2, c)
out_node = cmds.polyMirrorFace(c, ws=True, cutMesh=0, axis=2, axisDirection=0, mergeMode=1, mirrorAxis=0,
                               mergeThresholdType=0, mergeThreshold=0.001, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
out_bbox = cmds.exactWorldBoundingBox(c)
