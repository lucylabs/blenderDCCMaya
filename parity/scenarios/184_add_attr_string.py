"""Add Attribute: a string attribute (dt string), set and get."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.addAttr(cube, longName="note", dataType="string")
cmds.setAttr(cube + ".note", "hello world", type="string")
out_note = cmds.getAttr(cube + ".note")
out_type = cmds.getAttr(cube + ".note", type=True)
