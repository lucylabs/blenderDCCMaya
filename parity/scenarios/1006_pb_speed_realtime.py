"""Playback > Playback Speed > Real-time (playbackOptions -playbackSpeed 1 -maxPlaybackSpeed 1)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Playback Speed/Real-time']}

import maya.cmds as cmds

cmds.playbackOptions(playbackSpeed=1, maxPlaybackSpeed=1)
out_ps = cmds.playbackOptions(q=True, playbackSpeed=True)
out_mps = cmds.playbackOptions(q=True, maxPlaybackSpeed=True)
