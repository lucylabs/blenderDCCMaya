"""Graph Editor > Keys > Snap (snapKey -timeMultiple 2) of keys at odd frames."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Snap Keys']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 1), (20, 6)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
cmds.snapKey(b, attribute="tx", timeMultiple=2)
out_k = cmds.keyframe(b + ".tx", q=True, timeChange=True)
