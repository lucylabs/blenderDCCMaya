"""Modify > Delete Attribute (deleteAttr) of one of two user attributes."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Modify/Delete Attribute...']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.addAttr(c, longName="speed", attributeType="double", keyable=True)
cmds.addAttr(c, longName="gain", attributeType="double", keyable=True)
cmds.deleteAttr(c, attribute="speed")
out_ud = cmds.listAttr(c, userDefined=True)
