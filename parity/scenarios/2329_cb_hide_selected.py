"""Channel Box > Edit > Hide Selected (setAttr -keyable off -channelBox off on rotateX)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Channel Box/Edit/Hide Selected']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.setAttr(b + ".rx", keyable=False, channelBox=False)
out_k = cmds.listAttr(b, keyable=True)
out_cb = cmds.listAttr(b, channelBox=True)
