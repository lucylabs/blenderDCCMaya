"""setInfinity linear on keys with spline tangents (sloped ends): the end slopes continue."""
PARITY = {"issues": [472], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, v in ((1, 0), (10, 5), (20, 2)):
    cmds.setKeyframe(cube, attribute="translateX", t=t, v=v, inTangentType="spline", outTangentType="spline")
cmds.setInfinity(cube, attribute="translateX", preInfinite="linear", postInfinite="linear")

out_samples = {}
for f in (-15, -5, 0, 25, 33, 41):
    cmds.currentTime(f)
    out_samples[str(f)] = cmds.getAttr(cube + ".translateX")
cmds.currentTime(1)
