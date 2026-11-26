"""Playback > Set Range to > Sound Length (PlaybackRangeSound) with a 2 s clip at frame 1."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'unverified': 'the GUI golden failed at sound -file (Maya: cannot open sound file: libaudiofile missing): re-record in GUI Maya with libaudiofile on LD_LIBRARY_PATH (README, Batch 7 audio)', 'menu': ['Playback/Set Range to/Sound Length']}

import maya.cmds as cmds
import maya.mel as mel

import os
F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_tone_2s.wav")
cmds.sound(file=F, offset=1, n="tone")
cmds.playbackOptions(min=1, max=120)
mel.eval("PlaybackRangeSound")
out_r = (cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True))
