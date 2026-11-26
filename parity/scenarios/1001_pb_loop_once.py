"""Playback > Playback Looping > Once (playbackOptions -loop once)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Playback Looping/Once']}

import maya.cmds as cmds

cmds.playbackOptions(loop="once" if "once" != "once" else "oscillate")
cmds.playbackOptions(loop="once")
out_loop = cmds.playbackOptions(q=True, loop=True)
