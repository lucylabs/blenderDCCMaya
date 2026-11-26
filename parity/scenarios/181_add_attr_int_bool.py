"""Add Attribute: integer (default 3, max 5) and boolean; set and get; the keyable list."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.addAttr(cube, longName="count", attributeType="long", defaultValue=3, minValue=0, maxValue=5, keyable=True)
cmds.addAttr(cube, longName="enabled", attributeType="bool", defaultValue=True, keyable=True)
out_defaults = [cmds.getAttr(cube + ".count"), cmds.getAttr(cube + ".enabled")]
cmds.setAttr(cube + ".count", 4)
cmds.setAttr(cube + ".enabled", False)
out_values = [cmds.getAttr(cube + ".count"), cmds.getAttr(cube + ".enabled")]
out_types = [cmds.getAttr(cube + ".count", type=True), cmds.getAttr(cube + ".enabled", type=True)]
out_user = cmds.listAttr(cube, userDefined=True)
