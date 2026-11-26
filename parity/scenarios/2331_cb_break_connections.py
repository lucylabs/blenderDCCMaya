"""Channel Box > Edit > Break Connections (the keyed translateX's anim curve deleted)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Channel Box/Edit/Break Connections']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.setKeyframe(b, at="tx", t=1, v=0)
cmds.setKeyframe(b, at="tx", t=10, v=5)
cmds.currentTime(10)
cv = cmds.listConnections(b + ".tx", source=True, destination=False)
cmds.delete(cv)
cmds.currentTime(1)
out_tx = cmds.getAttr(b + ".tx")
out_c = cmds.listConnections(b + ".tx", source=True, destination=False)
