"""Modify > Add Attribute (addAttr float, min 0, max 10, default 1, keyable)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Modify/Add Attribute...']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.addAttr(c, longName="speed", attributeType="double", min=0, max=10, defaultValue=1, keyable=True)
out_v = cmds.getAttr(c + ".speed")
out_k = cmds.getAttr(c + ".speed", keyable=True)
out_max = cmds.attributeQuery("speed", node=c, maximum=True)
