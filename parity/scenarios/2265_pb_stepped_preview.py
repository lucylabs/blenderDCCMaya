"""Playback > Enable Stepped Preview (PlaybackSteppedPreview), twice: playbackOptions -blockingAnim."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Playback/Enable Stepped Preview']}

import maya.cmds as cmds
import maya.mel as mel

b0 = cmds.playbackOptions(q=True, blockingAnim=True)
mel.eval("PlaybackSteppedPreview")
out_on = cmds.playbackOptions(q=True, blockingAnim=True)
mel.eval("PlaybackSteppedPreview")
out_back = cmds.playbackOptions(q=True, blockingAnim=True)
out_b0 = b0
