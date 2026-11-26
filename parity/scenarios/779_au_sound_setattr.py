"""setAttr on the audio node (offset 20, sourceStart 6, sourceEnd 30): sound -q reads the attributes back."""
PARITY = {"issues": [], "tol": {"out": 1e-4}}

import os

import maya.cmds as cmds

WAV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_tone_2s.wav")

s = cmds.sound(file=WAV)
cmds.setAttr(s + ".offset", 20)
cmds.setAttr(s + ".sourceStart", 6)
cmds.setAttr(s + ".sourceEnd", 30)
out_attrs = [cmds.getAttr(s + "." + a) for a in ("offset", "sourceStart", "sourceEnd")]

out_offset = cmds.sound(s, q=True, offset=True)
out_length = cmds.sound(s, q=True, length=True)
out_end = cmds.sound(s, q=True, endTime=True)
out_src = [cmds.sound(s, q=True, sourceStart=True), cmds.sound(s, q=True, sourceEnd=True)]
out_type = cmds.nodeType(s)
out_file = os.path.basename(cmds.getAttr(s + ".filename"))
