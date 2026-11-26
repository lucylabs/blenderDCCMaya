"""setInfinity -poi cycleRelative (Cycle with Offset), -pri constant."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, v in ((1, 0), (10, 5), (20, 2)):
    cmds.setKeyframe(cube, attribute="translateX", t=t, v=v)
cmds.setInfinity(cube, attribute="translateX", preInfinite="constant", postInfinite="cycleRelative")

out_samples = {}
for f in (-15, -5, 0, 25, 33, 41):
    cmds.currentTime(f)
    out_samples[str(f)] = cmds.getAttr(cube + ".translateX")
cmds.currentTime(1)
