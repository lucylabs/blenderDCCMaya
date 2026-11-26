"""Modify > Add Attribute (addAttr float, Displayable: channelBox on, not keyable)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Add Attribute...']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.addAttr(b, ln="gain", at="double", dv=2)
cmds.setAttr(b + ".gain", channelBox=True)
out_k = cmds.getAttr(b + ".gain", keyable=True)
out_cb = cmds.getAttr(b + ".gain", channelBox=True)
out_v = cmds.getAttr(b + ".gain")
out_ud = cmds.listAttr(b, userDefined=True)
