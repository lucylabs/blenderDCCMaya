"""Trax Editor > Edit > Duplicate (clip -copy, clip -paste at frame 30) of the only clip."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Edit/Duplicate']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
ch = cmds.character(c + ".translateX", n="char1")
cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
sched = cmds.character(ch, q=True, scheduler=True)
cmds.clip(ch, copy=True, name=cl[0])
cmds.clip(ch, paste=True, startTime=30)
out_clips = sorted(cmds.clipSchedule(sched, q=True) or [])
out_x = [cmds.getAttr(c + ".translateX", time=t) for t in (6, 12, 20)]
