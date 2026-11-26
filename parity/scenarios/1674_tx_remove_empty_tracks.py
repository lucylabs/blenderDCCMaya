"""Trax Editor > Modify > Remove Empty Tracks (clipSchedule -removeEmptyTracks) after a clip on track 3."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Modify/Remove Empty Tracks']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
ch = cmds.character(c + ".translateX", n="char1")
cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
sched = cmds.character(ch, q=True, scheduler=True)
cmds.clipSchedule(sched, e=True, ci=0, track=3)
cmds.clipSchedule(sched, removeEmptyTracks=True)
out_track = cmds.clipSchedule(sched, q=True, ci=0, track=True)
