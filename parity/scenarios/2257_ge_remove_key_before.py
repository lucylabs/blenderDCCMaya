"""Graph Editor / Dope Sheet > Keys > Remove Key > Before Current Frame (cutKey -clear, keys before frame 10)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Keys/Remove Key/Before Current Frame', 'Dope Sheet/Keys/Remove Key/Before Current Frame']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 1), (15, 4), (20, 6)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
    cmds.setKeyframe(b, at="ty", t=t, v=v * 2)
cmds.currentTime(10)
cmds.cutKey(b, attribute="tx", time=(-100000, 9.999), clear=True)
out_k = cmds.keyframe(b + ".tx", q=True, timeChange=True)
out_ky = cmds.keyframe(b + ".ty", q=True, timeChange=True)
