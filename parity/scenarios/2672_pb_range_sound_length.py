"""Playback > Set Range to > Sound Length (PlaybackRangeSound) with a 2 s clip at frame 1."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Playback/Set Range to/Sound Length'], 'gui': "recorded in GUI Maya through the real menu and dialogs (parity/ui/gui_drive_record.py, 2026-11-26); libaudiofile on LD_LIBRARY_PATH; Set Range to Sound Length leaves 1-120: Maya reads the Time Slider's displayed sound and cmds.sound doesn't display it"}

import maya.cmds as cmds
import maya.mel as mel

import os
F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_tone_2s.wav")
cmds.sound(file=F, offset=1, n="tone")
cmds.playbackOptions(min=1, max=120)
mel.eval("PlaybackRangeSound")
out_r = (cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True))
