"""Playback > Playback Looping > Continuous (playbackOptions -loop continuous)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Playback Looping/Continuous']}

import maya.cmds as cmds

cmds.playbackOptions(loop="once" if "continuous" != "once" else "oscillate")
cmds.playbackOptions(loop="continuous")
out_loop = cmds.playbackOptions(q=True, loop=True)
