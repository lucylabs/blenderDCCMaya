"""setKeyframe translateY: flat tangents at 1/10/20, then a stepped out tangent on frame 10."""
PARITY = {"issues": [210], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, v in ((1, 0), (10, 5), (20, 2)):
    cmds.setKeyframe(cube, attribute="translateY", t=t, v=v, inTangentType="flat", outTangentType="flat")
cmds.keyTangent(cube, attribute="translateY", t=(10, 10), outTangentType="step")
out_ott = cmds.keyTangent(cube, attribute="translateY", q=True, outTangentType=True)
