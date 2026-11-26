"""Modify > Edit Attribute (addAttr -edit -max 20 -defaultValue 5) on a user attribute."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Modify/Edit Attribute...']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.addAttr(c, longName="speed", attributeType="double", min=0, max=10, defaultValue=1, keyable=True)
cmds.addAttr(c + ".speed", edit=True, max=20, defaultValue=5)
cmds.setAttr(c + ".speed", 15)
out_v = cmds.getAttr(c + ".speed")
out_max = cmds.attributeQuery("speed", node=c, maximum=True)
