"""Playback > Set Range to > Selected (PlaybackRangeHighlight): the time slider highlight."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Playback/Set Range to/Selected']}

import maya.cmds as cmds
import maya.mel as mel

cmds.playbackOptions(min=1, max=120)
mel.eval("PlaybackRangeHighlight")
out_r = (cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True))
