"""Channel Box > Edit > Mute Selected (mute box.ty) of a keyed channel."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Channel Box/Edit/Mute Selected']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
cmds.setKeyframe(b, at="ty", t=1, v=0)
cmds.setKeyframe(b, at="ty", t=10, v=5)
cmds.currentTime(1)
cmds.mute(b + ".ty")
cmds.currentTime(10)
out_ty = cmds.getAttr(b + ".ty")
out_m = cmds.mute(b + ".ty", q=True)
