"""Graph Editor > Keys > Scale Keys (scaleKey -valueScale 2 -valuePivot 1)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Scale Keys']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 1), (20, 6)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
cmds.scaleKey(b, attribute="tx", valueScale=2, valuePivot=1)
out_v = cmds.keyframe(b + ".tx", q=True, valueChange=True)
