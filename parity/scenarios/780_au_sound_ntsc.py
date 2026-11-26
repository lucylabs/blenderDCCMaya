"""currentUnit -time ntsc, then sound -file: the 2 s clip is 60 frames long."""
PARITY = {"issues": [], "tol": {"out": 1e-4}}

import os

import maya.cmds as cmds

WAV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_tone_2s.wav")

cmds.currentUnit(time="ntsc")
s = cmds.sound(file=WAV, offset=1)

out_offset = cmds.sound(s, q=True, offset=True)
out_length = cmds.sound(s, q=True, length=True)
out_end = cmds.sound(s, q=True, endTime=True)
out_src = [cmds.sound(s, q=True, sourceStart=True), cmds.sound(s, q=True, sourceEnd=True)]
out_type = cmds.nodeType(s)
out_file = os.path.basename(cmds.getAttr(s + ".filename"))
