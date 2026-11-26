"""Utility multiplyDivide: input1 (2, 3, 4) * input2 (5, 6, 0.5); default operation, output."""
PARITY = {"issues": [122], "tol": {}}

import maya.cmds as cmds

md = cmds.shadingNode("multiplyDivide", asUtility=True)
out_default_op = cmds.getAttr(md + ".operation")
out_default_in2 = cmds.getAttr(md + ".input2")
cmds.setAttr(md + ".input1", 2, 3, 4, type="double3")
cmds.setAttr(md + ".input2", 5, 6, 0.5, type="double3")
out_mult = cmds.getAttr(md + ".output")
out_outputX = cmds.getAttr(md + ".outputX")
