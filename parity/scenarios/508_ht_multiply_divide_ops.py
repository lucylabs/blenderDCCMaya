"""Utility multiplyDivide operations 0 (none), 1 (multiply), 2 (divide), 3 (power): output for each."""
PARITY = {"issues": [122], "tol": {}}

import maya.cmds as cmds

md = cmds.shadingNode("multiplyDivide", asUtility=True, n="md_ops")
cmds.setAttr(md + ".input1", 2, 9, -3, type="double3")
cmds.setAttr(md + ".input2", 4, 0.5, 2, type="double3")
out_ops = []
for op in range(4):
    cmds.setAttr(md + ".operation", op)
    out_ops.append(cmds.getAttr(md + ".output")[0])
out_name = md
