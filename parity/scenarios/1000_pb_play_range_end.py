"""Playback > Play Range End (GoToMaxFrame) from frame 7."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Play Range End']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((3, 0), (8, 2), (15, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.playbackOptions(min=1, max=20, animationStartTime=1, animationEndTime=30)
cmds.select(c)
cmds.currentTime(7)
mel.eval("GoToMaxFrame")
out_time = cmds.currentTime(q=True)
