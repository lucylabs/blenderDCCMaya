"""Graph Editor / Dope Sheet > Keys > Remove Key > Unsnapped (selectKey -unsnappedKeys, cutKey -clear)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Keys/Remove Key/Unsnapped', 'Dope Sheet/Keys/Remove Key/Unsnapped']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 1), (15, 4), (20, 6)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
    cmds.setKeyframe(b, at="ty", t=t, v=v * 2)
cmds.currentTime(10)
cmds.keyframe(b, attribute="tx", time=(5, 5), timeChange=5.5, absolute=True)
cmds.selectKey(clear=True)
cmds.selectKey(b, attribute="tx", unsnappedKeys=True)
cmds.cutKey(animation="keys", clear=True)
out_k = cmds.keyframe(b + ".tx", q=True, timeChange=True)
out_ky = cmds.keyframe(b + ".ty", q=True, timeChange=True)
