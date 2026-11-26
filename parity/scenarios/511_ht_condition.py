"""Utility condition: firstTerm 3 vs secondTerm 5 for operations 0-5 (==, !=, >, >=, <, <=); outColor true/false."""
PARITY = {"issues": [122], "tol": {}}

import maya.cmds as cmds

c = cmds.shadingNode("condition", asUtility=True)
out_defaults = [cmds.getAttr(c + ".operation"), cmds.getAttr(c + ".colorIfTrue"), cmds.getAttr(c + ".colorIfFalse")]
cmds.setAttr(c + ".firstTerm", 3)
cmds.setAttr(c + ".secondTerm", 5)
cmds.setAttr(c + ".colorIfTrue", 1, 0, 0, type="double3")
cmds.setAttr(c + ".colorIfFalse", 0, 0, 1, type="double3")
out_res = []
for op in range(6):
    cmds.setAttr(c + ".operation", op)
    out_res.append(cmds.getAttr(c + ".outColor")[0])
