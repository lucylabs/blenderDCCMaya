"""Utility setRange: value (5, 0.5, 20), oldMin 0, oldMax 10, min 0, max 1 -> outValue."""
PARITY = {"issues": [122], "tol": {}}

import maya.cmds as cmds

s = cmds.shadingNode("setRange", asUtility=True)
cmds.setAttr(s + ".value", 5, 0.5, 20, type="double3")
cmds.setAttr(s + ".oldMax", 10, 10, 10, type="double3")
cmds.setAttr(s + ".max", 1, 1, 1, type="double3")
out_name = s
out_value = cmds.getAttr(s + ".outValue")
