"""Set Driven Key from a custom float attribute (0, 1, 2) to rotateZ (0, 90, 45), linear tangents."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

ctrl = cmds.spaceLocator(n="ctrl")[0]
cmds.addAttr(ctrl, longName="bend", attributeType="double", keyable=True)
cube = cmds.polyCube()[0]
for dv, v in ((0, 0), (1, 90), (2, 45)):
    cmds.setDrivenKeyframe(cube + ".rotateZ", currentDriver=ctrl + ".bend", driverValue=dv, value=v,
                           inTangentType="linear", outTangentType="linear")
out_rz = []
for x in (0.5, 1.5, 3):
    cmds.setAttr(ctrl + ".bend", x)
    out_rz.append(cmds.getAttr(cube + ".rotateZ"))
