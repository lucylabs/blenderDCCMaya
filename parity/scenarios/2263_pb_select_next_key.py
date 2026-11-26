"""Playback > Select Next Key (SelectNextKey) from frame 7: time and selected keys."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Playback/Select Next Key']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 1), (15, 4), (20, 6)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
    cmds.setKeyframe(b, at="ty", t=t, v=v * 2)
cmds.currentTime(10)
cmds.currentTime(7)
mel.eval("SelectNextKey")
out_time = cmds.currentTime(q=True)
