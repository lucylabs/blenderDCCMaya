"""Trax Editor > Create > Blend (clipSchedule -blend) of two overlapping instances of one clip."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Create/Blend']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
ch = cmds.character(c + ".translateX", n="char1")
cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
sched = cmds.character(ch, q=True, scheduler=True)
cmds.clipSchedule(sched, instance="clip1Source", start=12, track=2)
out_info = cmds.clipSchedule(sched, q=True)
cmds.clipSchedule(sched, blend=(0, 1))
out_blends = cmds.ls(type="animBlendInOut")
out_x15 = cmds.getAttr(c + ".translateX", time=15)
