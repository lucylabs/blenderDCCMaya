"""Playback > Stop (PlaybackStop), then the play state."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Playback/Stop']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("PlaybackStop")
out_state = cmds.play(q=True, state=True)
out_fwd = cmds.play(q=True, forward=True)
cmds.play(state=False)
