"""Playback > Set Range to > Min/Max (PlaybackRangeMinMax): playback range = animation range."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Set Range to/Min/Max']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((3, 0), (8, 2), (15, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.playbackOptions(min=1, max=20, animationStartTime=1, animationEndTime=30)
cmds.select(c)
mel.eval("PlaybackRangeMinMax")
out_range = [cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True)]
