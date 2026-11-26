"""Playback > Backward (PlaybackBackward), then the play state."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Playback/Backward']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("PlaybackBackward")
out_state = cmds.play(q=True, state=True)
out_fwd = cmds.play(q=True, forward=True)
cmds.play(state=False)
