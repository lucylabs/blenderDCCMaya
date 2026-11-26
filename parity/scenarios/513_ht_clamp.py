"""Utility clamp: min (0, 0, 0), max (1, 2, 3), input (-1, 1.5, 9) -> output."""
PARITY = {"issues": [122], "tol": {}}

import maya.cmds as cmds

c = cmds.shadingNode("clamp", asUtility=True)
out_defaults = [cmds.getAttr(c + ".min"), cmds.getAttr(c + ".max")]
cmds.setAttr(c + ".max", 1, 2, 3, type="double3")
cmds.setAttr(c + ".input", -1, 1.5, 9, type="double3")
out_output = cmds.getAttr(c + ".output")
