"""Add Attribute: enum low:mid:high, set to 2, get as index and as string."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.addAttr(cube, longName="quality", attributeType="enum", enumName="low:mid:high", keyable=True)
out_default = cmds.getAttr(cube + ".quality")
cmds.setAttr(cube + ".quality", 2)
out_index = cmds.getAttr(cube + ".quality")
out_string = cmds.getAttr(cube + ".quality", asString=True)
out_enum = cmds.attributeQuery("quality", node=cube, listEnum=True)
