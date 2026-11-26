"""File interop: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30)."""
PARITY = {'import': ['fbx'], 'reexport': ['fbx'], 'skip': ['uvs']}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, y, tt in ((1, 0, "spline"), (10, 4, "flat"), (20, 1, "clamped"), (30, 3, "spline")):
    cmds.setKeyframe(cube, at="translateY", t=t, v=y, itt=tt, ott=tt)
cmds.keyTangent(cube, at="translateY", t=(20, 20), ott="step")
cmds.currentTime(1)
cmds.select(clear=True)
