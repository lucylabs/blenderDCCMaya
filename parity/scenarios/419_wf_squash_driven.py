"""Workflow: squash driven by height. Ball ty keyed, scaleY / scaleX driven keys from translateY (setDrivenKeyframe)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

ball = cmds.polySphere(n="ball")[0]
for dv, sy, sx in ((0, 0.6, 1.3), (1, 1.0, 1.0), (5, 1.1, 0.95)):
    cmds.setAttr(ball + ".translateY", dv)
    cmds.setAttr(ball + ".scaleY", sy)
    cmds.setAttr(ball + ".scaleX", sx)
    cmds.setDrivenKeyframe(ball + ".scaleY", currentDriver=ball + ".translateY")
    cmds.setDrivenKeyframe(ball + ".scaleX", currentDriver=ball + ".translateY")
cmds.setKeyframe(ball, attribute="translateY", t=1, v=5)
cmds.setKeyframe(ball, attribute="translateY", t=10, v=0)
out_samples = {}
for f in (1, 5, 8, 10):
    cmds.currentTime(f)
    out_samples[str(f)] = [cmds.getAttr(ball + ".translateY"), cmds.getAttr(ball + ".scaleY"),
                           cmds.getAttr(ball + ".scaleX")]
cmds.currentTime(8)
