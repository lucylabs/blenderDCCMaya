"""Workflow: a simple mechanism. Base / arm / hand groups parented, pivots moved to joints, rotateZ keyed on arm and
hand, world matrix of the hand sampled."""
PARITY = {"tol": {"angle": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

base = cmds.polyCube(w=2, h=0.5, d=2, n="base")[0]
arm = cmds.polyCube(w=0.4, h=3, d=0.4, n="arm")[0]
cmds.move(0, 1.75, 0, arm)
hand = cmds.polyCube(w=0.3, h=1.5, d=0.3, n="hand")[0]
cmds.move(0, 4, 0, hand)
cmds.parent(hand, arm)
cmds.parent(arm, base)
cmds.xform(arm, ws=True, pivots=(0, 0.25, 0))
cmds.xform(hand, ws=True, pivots=(0, 3.25, 0))
cmds.setKeyframe(arm, attribute="rotateZ", t=1, v=0)
cmds.setKeyframe(arm, attribute="rotateZ", t=20, v=-45)
cmds.setKeyframe(hand, attribute="rotateZ", t=1, v=0)
cmds.setKeyframe(hand, attribute="rotateZ", t=20, v=60)
out_samples = {}
for f in (1, 10, 20):
    cmds.currentTime(f)
    out_samples[str(f)] = cmds.xform(hand, q=True, ws=True, matrix=True)
cmds.currentTime(10)
