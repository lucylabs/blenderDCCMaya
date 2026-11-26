"""Channel Box > Edit > Make Selected Nonkeyable (setAttr -keyable off -channelBox on scaleZ)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Channel Box/Edit/Make Selected Nonkeyable']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.setAttr(b + ".sz", keyable=False, channelBox=True)
out_k = cmds.getAttr(b + ".sz", keyable=True)
out_cb = cmds.getAttr(b + ".sz", channelBox=True)
