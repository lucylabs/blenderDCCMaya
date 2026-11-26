"""playbackOptions -by 2, then -by 0.5: Playback By queried back."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

cmds.playbackOptions(by=2)
out_by2 = cmds.playbackOptions(q=True, by=True)
cmds.playbackOptions(by=0.5)
out_by05 = cmds.playbackOptions(q=True, by=True)
