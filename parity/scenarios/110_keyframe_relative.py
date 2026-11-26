"""keyframe -e -r -tc 5 (shift keys in time) and -vc 2 (shift values) on translateX."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.setKeyframe(cube, attribute="translateX", t=1, v=0)
cmds.setKeyframe(cube, attribute="translateX", t=10, v=4)
cmds.keyframe(cube, attribute="translateX", edit=True, relative=True, timeChange=5)
cmds.keyframe(cube, attribute="translateX", edit=True, relative=True, valueChange=2, time=(15, 15))
out_times = cmds.keyframe(cube, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(cube, attribute="translateX", q=True, valueChange=True)
