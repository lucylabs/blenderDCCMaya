"""Playback > Play (PlaybackForward), then the play state."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Playback/Play']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("PlaybackForward")
out_state = cmds.play(q=True, state=True)
out_fwd = cmds.play(q=True, forward=True)
cmds.play(state=False)
