"""Modify > Add Attribute: a keyable float with min 0, max 10, default 2.5; set, query range and default."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.addAttr(cube, longName="speed", attributeType="double", minValue=0, maxValue=10, defaultValue=2.5, keyable=True)
out_default = cmds.getAttr(cube + ".speed")
cmds.setAttr(cube + ".speed", 7)
out_set = cmds.getAttr(cube + ".speed")
out_range = cmds.attributeQuery("speed", node=cube, range=True)
out_dv = cmds.addAttr(cube + ".speed", q=True, defaultValue=True)
out_keyable = cmds.getAttr(cube + ".speed", keyable=True)
