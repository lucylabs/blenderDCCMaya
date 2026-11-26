"""Two sounds (2 s and 1 s files), delete the first: ls -type audio lists the rest."""
PARITY = {"issues": [], "tol": {"out": 1e-4}}

import os

import maya.cmds as cmds

WAV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_tone_2s.wav")

a = cmds.sound(file=WAV, name="first")
b = cmds.sound(file=WAV.replace("_2s", "_1s"), name="second", offset=50)
out_before = sorted(cmds.ls(type="audio"))
cmds.delete(a)
out_after = sorted(cmds.ls(type="audio"))
out_len = cmds.sound(b, q=True, length=True)
