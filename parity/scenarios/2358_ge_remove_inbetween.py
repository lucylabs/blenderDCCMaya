"""Graph Editor / Dope Sheet > Keys > Remove Inbetween at frame 7 (keyframe -relative -timeChange -1 of the keys after)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Keys/Remove Inbetween', 'Dope Sheet/Keys/Remove Inbetween']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 1), (15, 4), (20, 6)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
    cmds.setKeyframe(b, at="ty", t=t, v=v * 2)
cmds.currentTime(7)
cmds.keyframe(b, edit=True, relative=True, timeChange=-1, time=(7.001, 100000))
out_k = cmds.keyframe(b + ".tx", q=True, timeChange=True)
out_ky = cmds.keyframe(b + ".ty", q=True, timeChange=True)
