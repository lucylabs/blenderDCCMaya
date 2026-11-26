"""setInfinity -pri cycle -poi cycle on translateX keys 1/10/20: values outside the key range."""
PARITY = {"issues": [472], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, v in ((1, 0), (10, 5), (20, 2)):
    cmds.setKeyframe(cube, attribute="translateX", t=t, v=v)
cmds.setInfinity(cube, attribute="translateX", preInfinite="cycle", postInfinite="cycle")
out_inf = cmds.setInfinity(cube, attribute="translateX", q=True, preInfinite=True, postInfinite=True)

out_samples = {}
for f in (-15, -5, 0, 25, 33, 41):
    cmds.currentTime(f)
    out_samples[str(f)] = cmds.getAttr(cube + ".translateX")
cmds.currentTime(1)
