"""Trax Editor > Modify > Enable/Disable (clipSchedule -clipIndex 0 -enable 0) of the only clip."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Modify/Enable/Disable']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
ch = cmds.character(c + ".translateX", n="char1")
cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
sched = cmds.character(ch, q=True, scheduler=True)
cmds.clipSchedule(sched, ci=0, enable=False)
out_en = cmds.clipSchedule(sched, q=True, ci=0, enable=True)
out_x12 = cmds.getAttr(c + ".translateX", time=12)
