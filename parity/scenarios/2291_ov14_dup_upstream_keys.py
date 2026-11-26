"""Edit > Duplicate Special (duplicate -upstreamNodes) of a keyed cube: its own animation curves."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Duplicate Special']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.setKeyframe(b, at="tx", t=1, v=0)
cmds.setKeyframe(b, at="tx", t=10, v=5)
d = cmds.duplicate(b, upstreamNodes=True)[0]
cmds.keyframe(d + ".tx", e=True, t=(10, 10), valueChange=8)
cmds.currentTime(10)
out_tx = [cmds.getAttr(b + ".tx"), cmds.getAttr(d + ".tx")]
