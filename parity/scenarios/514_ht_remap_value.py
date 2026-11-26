"""Utility remapValue: default ramp (linear 0..1), input 5 in [0, 10] to [2, 4]; then a mid point at 0.5 -> 0.2."""
PARITY = {"issues": [122], "tol": {}}

import maya.cmds as cmds

r = cmds.shadingNode("remapValue", asUtility=True)
out_entries = cmds.getAttr(r + ".value", multiIndices=True)
cmds.setAttr(r + ".inputMax", 10)
cmds.setAttr(r + ".outputMin", 2)
cmds.setAttr(r + ".outputMax", 4)
cmds.setAttr(r + ".inputValue", 5)
out_value = cmds.getAttr(r + ".outValue")
cmds.setAttr(r + ".value[2].value_Position", 0.5)
cmds.setAttr(r + ".value[2].value_FloatValue", 0.2)
cmds.setAttr(r + ".value[2].value_Interp", 1)
out_value_mid = cmds.getAttr(r + ".outValue")
cmds.setAttr(r + ".inputValue", 7.5)
out_value_75 = cmds.getAttr(r + ".outValue")
