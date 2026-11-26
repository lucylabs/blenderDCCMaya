"""Workflow: turntable. A model grouped (pivot at origin), group rotateY keyed 0 -> 360 over 1-100 with linear
tangents, cycle infinity, camera parented to the group's opposite (counter-rotation sample)."""
PARITY = {"tol": {"angle": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyTorus(r=1, sr=0.3, n="model")[0]
cmds.move(0, 1, 0, m)
grp = cmds.group(m, n="turntable_grp")
cmds.xform(grp, ws=True, pivots=(0, 0, 0))
cmds.setKeyframe(grp, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(grp, attribute="rotateY", t=100, v=360)
cmds.keyTangent(grp, attribute="rotateY", itt="linear", ott="linear")
cmds.setInfinity(grp, attribute="rotateY", postInfinite="cycle")
out_samples = {}
for f in (25, 50, 125, 175):
    cmds.currentTime(f)
    out_samples[str(f)] = [cmds.getAttr(grp + ".rotateY")] + cmds.xform(m, q=True, ws=True, matrix=True)
cmds.currentTime(25)
