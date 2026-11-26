"""setKeyframe rotateY with linear in/out tangents at 1, 10, 20: in-between values."""
PARITY = {"issues": [471], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, v in ((1, 0), (10, 90), (20, 0)):
    cmds.setKeyframe(cube, attribute="rotateY", t=t, v=v, inTangentType="linear", outTangentType="linear")
out_itt = cmds.keyTangent(cube, attribute="rotateY", q=True, inTangentType=True)
