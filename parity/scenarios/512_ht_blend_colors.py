"""Utility blendColors: color1 red, color2 blue, blender 0.25 -> output (color1 * b + color2 * (1 - b)); defaults."""
PARITY = {"issues": [122], "tol": {}}

import maya.cmds as cmds

b = cmds.shadingNode("blendColors", asUtility=True)
out_defaults = [cmds.getAttr(b + ".blender"), cmds.getAttr(b + ".color1"), cmds.getAttr(b + ".color2"),
                cmds.getAttr(b + ".output")]
cmds.setAttr(b + ".color1", 1, 0, 0, type="double3")
cmds.setAttr(b + ".color2", 0, 0, 1, type="double3")
cmds.setAttr(b + ".blender", 0.25)
out_output = cmds.getAttr(b + ".output")
