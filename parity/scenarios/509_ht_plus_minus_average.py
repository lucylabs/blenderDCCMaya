"""Utility plusMinusAverage: input1D[0..2] and input3D[0..1] with sum / subtract / average."""
PARITY = {"issues": [122], "tol": {}}

import maya.cmds as cmds

p = cmds.shadingNode("plusMinusAverage", asUtility=True)
out_default_op = cmds.getAttr(p + ".operation")
for i, v in enumerate((1.5, 4.0, -2.0)):
    cmds.setAttr("%s.input1D[%d]" % (p, i), v)
cmds.setAttr(p + ".input3D[0]", 1, 2, 3, type="double3")
cmds.setAttr(p + ".input3D[1]", 10, 20, 30, type="double3")
out_res = []
for op in (1, 2, 3):
    cmds.setAttr(p + ".operation", op)
    out_res.append([cmds.getAttr(p + ".output1D"), cmds.getAttr(p + ".output3D")[0]])
