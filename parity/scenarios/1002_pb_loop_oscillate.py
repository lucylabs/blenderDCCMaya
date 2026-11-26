"""Playback > Playback Looping > Oscillate (playbackOptions -loop oscillate)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Playback/Playback Looping/Oscillate']}

import maya.cmds as cmds

cmds.playbackOptions(loop="once" if "oscillate" != "once" else "oscillate")
cmds.playbackOptions(loop="oscillate")
out_loop = cmds.playbackOptions(q=True, loop=True)
