"""Playback > Set Range to > Enabled Clips (PlaybackRangeEnabledClips) with one clip at 1-24."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Playback/Set Range to/Enabled Clips']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
ch = cmds.character(c + ".translateX", n="char1")
cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
cmds.playbackOptions(min=1, max=120)
mel.eval("PlaybackRangeEnabledClips")
out_r = (cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True))
