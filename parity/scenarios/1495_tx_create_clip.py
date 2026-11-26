"""Trax Editor > Create > Animation Clip (clip -sc 0, frames 1-24) from a keyed character."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Create/Animation Clip']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
ch = cmds.character(c + ".translateX", n="char1")
out_clip = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
out_all = cmds.clip(q=True, allClips=True)
out_x12 = cmds.getAttr(c + ".translateX", time=12)
