"""translateX keyed with spline tangents, translateZ with clamped, same keys 1/8/16/24 (an overshoot case)."""
PARITY = {"issues": [210, 151], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(cube, attribute="translateX", t=t, v=v, inTangentType="spline", outTangentType="spline")
    cmds.setKeyframe(cube, attribute="translateZ", t=t, v=v, inTangentType="clamped", outTangentType="clamped")
