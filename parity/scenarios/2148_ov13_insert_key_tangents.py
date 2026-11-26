"""Key > Set Key with Insert (setKeyframe -insert) at frame 7: the curve shape is kept."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Set Key']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 1), (20, 6)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
cmds.setKeyframe(b, at="tx", t=7, insert=True)
out_v = cmds.keyframe(b + ".tx", q=True, valueChange=True)
