"""Playback > Prev Key (currentTime -edit `findKeyframe -which previous`) from frame 10."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Prev Key']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((3, 0), (8, 2), (15, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.playbackOptions(min=1, max=20, animationStartTime=1, animationEndTime=30)
cmds.select(c)
cmds.currentTime(10)
cmds.currentTime(cmds.findKeyframe(which="previous"))
out_time = cmds.currentTime(q=True)
