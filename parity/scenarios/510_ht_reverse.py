"""Utility reverse: input (0.2, 0.5, 1) -> output 1 - input."""
PARITY = {"issues": [122], "tol": {}}

import maya.cmds as cmds

r = cmds.shadingNode("reverse", asUtility=True)
cmds.setAttr(r + ".input", 0.2, 0.5, 1.0, type="double3")
out_name = r
out_output = cmds.getAttr(r + ".output")
out_outputZ = cmds.getAttr(r + ".outputZ")
