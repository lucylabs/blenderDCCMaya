"""Workflow: bouncing ball. ty keys 1/12/24 with flat tops and linear contact, squash scale keys, tx linear,
cycle and linear infinity, sampled frames."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

ball = cmds.polySphere(r=1, n="ball")[0]
for t, v in ((1, 5), (12, 1), (24, 5)):
    cmds.setKeyframe(ball, attribute="translateY", t=t, v=v)
cmds.keyTangent(ball, attribute="translateY", t=(1, 1), itt="flat", ott="flat")
cmds.keyTangent(ball, attribute="translateY", t=(24, 24), itt="flat", ott="flat")
cmds.keyTangent(ball, attribute="translateY", t=(12, 12), itt="linear", ott="linear")
for t, sy, sxz in ((10, 1.0, 1.0), (12, 0.6, 1.25), (14, 1.0, 1.0)):
    cmds.setKeyframe(ball, attribute="scaleY", t=t, v=sy)
    cmds.setKeyframe(ball, attribute="scaleX", t=t, v=sxz)
    cmds.setKeyframe(ball, attribute="scaleZ", t=t, v=sxz)
cmds.setKeyframe(ball, attribute="translateX", t=1, v=0)
cmds.setKeyframe(ball, attribute="translateX", t=24, v=10)
cmds.keyTangent(ball, attribute="translateX", itt="linear", ott="linear")
cmds.setInfinity(ball, attribute="translateY", postInfinite="cycle")
cmds.setInfinity(ball, attribute=["scaleX", "scaleY", "scaleZ"], postInfinite="cycle")
cmds.setInfinity(ball, attribute="translateX", postInfinite="linear")
out_samples = {}
for f in (6, 12, 13, 30, 35, 47):
    cmds.currentTime(f)
    out_samples[str(f)] = [cmds.getAttr(ball + "." + a) for a in ("translateX", "translateY", "scaleY")]
cmds.currentTime(1)
