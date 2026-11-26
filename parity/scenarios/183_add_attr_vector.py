"""Add Attribute: a double3 vector (offset with offsetX/Y/Z children); set the parent, get a child."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.addAttr(cube, longName="offset", attributeType="double3")
for ax in "XYZ":
    cmds.addAttr(cube, longName="offset" + ax, attributeType="double", parent="offset", keyable=True)
cmds.setAttr(cube + ".offset", 1, 2, 3)
out_vec = cmds.getAttr(cube + ".offset")[0]
out_y = cmds.getAttr(cube + ".offsetY")
out_children = cmds.attributeQuery("offset", node=cube, listChildren=True)
