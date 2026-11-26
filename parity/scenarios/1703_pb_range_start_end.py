"""Playback > Set Range to > Start/End (PlaybackRangeStartEnd) after narrowing the playback range."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Playback/Set Range to/Start/End']}

import maya.cmds as cmds
import maya.mel as mel

cmds.playbackOptions(animationStartTime=1, animationEndTime=48, minTime=10, maxTime=20)
mel.eval("PlaybackRangeStartEnd")
out_r = [cmds.playbackOptions(q=True, minTime=True), cmds.playbackOptions(q=True, maxTime=True)]
cmds.playbackOptions(animationStartTime=1, animationEndTime=120, minTime=1, maxTime=120)
