"""Playback > Prev Frame (PreviousFrame) from frame 5."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Prev Frame']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((3, 0), (8, 2), (15, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.playbackOptions(min=1, max=20, animationStartTime=1, animationEndTime=30)
cmds.select(c)
cmds.currentTime(5)
mel.eval("PreviousFrame")
out_time = cmds.currentTime(q=True)
