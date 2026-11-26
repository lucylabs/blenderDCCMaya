"""Node graph: condition (cube.translateY > 1) drives a second cube's visibility through outColorR; keyed ty, sampled."""
PARITY = {"issues": [122], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="ctrl")[0]
b = cmds.polyCube(n="shown")[0]
c = cmds.shadingNode("condition", asUtility=True)
cmds.setAttr(c + ".operation", 2)
cmds.setAttr(c + ".secondTerm", 1)
cmds.setAttr(c + ".colorIfTrue", 1, 1, 1, type="double3")
cmds.setAttr(c + ".colorIfFalse", 0, 0, 0, type="double3")
cmds.connectAttr(a + ".translateY", c + ".firstTerm")
cmds.connectAttr(c + ".outColorR", b + ".visibility")
cmds.setKeyframe(a, attribute="translateY", t=1, v=0)
cmds.setKeyframe(a, attribute="translateY", t=10, v=2)
out_vis = {}
for f in (1, 4, 6, 10):
    cmds.currentTime(f)
    out_vis[str(f)] = cmds.getAttr(b + ".visibility")
cmds.currentTime(10)
