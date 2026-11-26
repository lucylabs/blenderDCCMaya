"""Graph Editor > Curves > Buffer Curve > Snapshot, a key edited, then Swap Buffer Curve (bufferCurve)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Buffer Curve/Snapshot', 'Graph Editor/Curves/Swap Buffer Curve']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.selectKey(c, attribute="translateY")
cmds.bufferCurve(animation="keys", overwrite=True)
cmds.keyframe(c, attribute="translateY", t=(8, 8), absolute=True, valueChange=20)
cmds.bufferCurve(animation="keys", swap=True)
out_vals = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
