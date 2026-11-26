"""Key > Hold Current Keys (HoldCurrentKeys): keys inserted at frame 5 on every keyed channel of the selection."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Hold Current Keys']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 6)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=v * 10)
cmds.currentTime(5)
cmds.select(c)
mel.eval("HoldCurrentKeys")
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_rtimes = cmds.keyframe(c, attribute="rotateY", q=True, timeChange=True)
