"""Graph Editor > Select > Out Tangent (selectKey(b + "_translateX", time=(10, 10), outTangent=True))."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Select/Out Tangent']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 5), (20, 2)):
    cmds.setKeyframe(b, attribute="tx", t=t, v=v)
    cmds.setKeyframe(b, attribute="ry", t=t, v=v * 10)
cmds.selectKey(b + "_translateX", time=(10, 10), outTangent=True)
out_sk = sorted(cmds.keyframe(q=True, selected=True, name=True) or [])
out_kt = cmds.keyframe(q=True, selected=True, timeChange=True)
out_it = cmds.keyframe(q=True, selected=True, indexValue=True)
