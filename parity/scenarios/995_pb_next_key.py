"""Playback > Next Key (currentTime -edit `findKeyframe -which next`) from frame 5."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Next Key']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((3, 0), (8, 2), (15, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.playbackOptions(min=1, max=20, animationStartTime=1, animationEndTime=30)
cmds.select(c)
cmds.currentTime(5)
cmds.currentTime(cmds.findKeyframe(which="next"))
out_time = cmds.currentTime(q=True)
