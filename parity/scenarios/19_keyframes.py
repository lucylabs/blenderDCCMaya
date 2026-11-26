"""setKeyframe translateY / translateZ / rotateY at frames 1 and 24, keyframe -q, then currentTime + getAttr."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.setKeyframe(cube, attribute="translateY", t=1, v=0)
cmds.setKeyframe(cube, attribute="translateY", t=24, v=10)
cmds.setKeyframe(cube, attribute="translateZ", t=1, v=0)
cmds.setKeyframe(cube, attribute="translateZ", t=24, v=5)
cmds.setKeyframe(cube, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(cube, attribute="rotateY", t=24, v=90)
out_ty_values = cmds.keyframe(cube, attribute="translateY", q=True, valueChange=True)
out_ty_times = cmds.keyframe(cube, attribute="translateY", q=True, timeChange=True)
out_keycount = cmds.keyframe(cube, q=True, keyframeCount=True)
cmds.currentTime(12)
out_ty_12 = cmds.getAttr(cube + ".translateY")
out_tz_12 = cmds.getAttr(cube + ".translateZ")
out_ry_12 = cmds.getAttr(cube + ".rotateY")
out_ws_12 = cmds.xform(cube, q=True, ws=True, t=True)
