"""playbackOptions -playbackSpeed 0.5 -maxPlaybackSpeed 1, then -fps 25: speeds and fps queried back."""
PARITY = {"issues": [308], "tol": {}}

import maya.cmds as cmds

cmds.playbackOptions(playbackSpeed=0.5, maxPlaybackSpeed=1)
out_ps = cmds.playbackOptions(q=True, playbackSpeed=True)
out_mps = cmds.playbackOptions(q=True, maxPlaybackSpeed=True)
cmds.playbackOptions(fps=25)
out_fps = cmds.playbackOptions(q=True, fps=True)
out_unit = cmds.currentUnit(q=True, time=True)
