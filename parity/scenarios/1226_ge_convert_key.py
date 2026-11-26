"""Graph Editor > Keys > Convert to Key on a breakdown at frame 10."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Keys/Convert to Key', 'Dope Sheet/Keys/Convert to Key']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 2), (20, 8)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.keyframe(c, attribute="translateX", time=(10, 10), e=True, breakdown=True)
cmds.keyframe(c, attribute="translateX", time=(10, 10), e=True, breakdown=False)
out_bd = cmds.keyframe(c, attribute="translateX", q=True, breakdown=True)
cmds.keyframe(c, attribute="translateX", time=(15, 15), e=True, relative=True, valueChange=4)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
