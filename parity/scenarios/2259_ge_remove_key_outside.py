"""Graph Editor / Dope Sheet > Keys > Remove Key > Outside Selected Range (keys outside 5-15 removed)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Keys/Remove Key/Outside Selected Range', 'Dope Sheet/Keys/Remove Key/Outside Selected Range']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 1), (15, 4), (20, 6)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
    cmds.setKeyframe(b, at="ty", t=t, v=v * 2)
cmds.currentTime(10)
cmds.cutKey(b, attribute="tx", time=(-100000, 4.999), clear=True)
cmds.cutKey(b, attribute="tx", time=(15.001, 100000), clear=True)
out_k = cmds.keyframe(b + ".tx", q=True, timeChange=True)
out_ky = cmds.keyframe(b + ".ty", q=True, timeChange=True)
