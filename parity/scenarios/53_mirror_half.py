"""Mesh > Mirror on a half model: cube with its -X face deleted, moved +0.5 X, mirrored across world X (merge border)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.delete(cube + ".f[5]")
cmds.move(0.5, 0, 0, cube)
out_node = cmds.polyMirrorFace(cube, ws=True, cutMesh=1, axis=0, axisDirection=1, mergeMode=1, mergeThresholdType=0,
                               mergeThreshold=0.001, mirrorAxis=2, mirrorPosition=0, smoothingAngle=30, flipUVs=0, ch=1)
