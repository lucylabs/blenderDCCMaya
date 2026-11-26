"""Playback > Playback Speed > Play Every Frame, Free (playbackOptions -playbackSpeed 0 -maxPlaybackSpeed 0)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Playback Speed/Play Every Frame, Free']}

import maya.cmds as cmds

cmds.playbackOptions(playbackSpeed=0, maxPlaybackSpeed=0)
out_ps = cmds.playbackOptions(q=True, playbackSpeed=True)
out_mps = cmds.playbackOptions(q=True, maxPlaybackSpeed=True)
