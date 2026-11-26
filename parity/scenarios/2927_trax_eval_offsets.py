"""Trax clip evaluation: clipA all absolute, clipB at 10 all relative (scale 3), then a second clipA instance at 60 with default offsets."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Create/Animation Clip']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.addAttr(c, ln="foo", k=True)
for a, kv in {"translateX": ((1, 3), (24, 10)), "rotateY": ((1, 10), (24, 50)), "scaleX": ((1, 2), (24, 4)),
              "foo": ((1, 5), (12, 4), (24, 7))}.items():
    for t, v in kv:
        cmds.setKeyframe(c, attribute=a, t=t, v=v)
ch = cmds.character(c + ".translateX", c + ".rotateY", c + ".scaleX", c + ".foo", n="char1")
cmds.clip(ch, startTime=1, endTime=24, name="clipA", scheduleClip=True)
for a, kv in {"translateX": ((1, 20), (11, 25)), "rotateY": ((1, 100), (11, 110)), "scaleX": ((1, 7), (11, 8)),
              "foo": ((1, 30), (11, 31))}.items():
    for t, v in kv:
        cmds.setKeyframe(c, attribute=a, t=t, v=v)
cmds.clip(ch, startTime=1, endTime=11, name="clipB", scheduleClip=False)
sched = cmds.character(ch, q=True, scheduler=True)
cmds.clipSchedule(sched, instance="clipBSource", start=10, track=1)
cmds.clipSchedule(sched, clipIndex=0, allAbsolute=True)
cmds.clipSchedule(sched, clipIndex=1, allRelative=True)
cmds.clipSchedule(sched, clipIndex=1, scale=3)
cmds.clipSchedule(sched, instance="clipASource", start=60, track=1)
out_sched = sorted(cmds.clipSchedule(sched, q=True) or [])
T = (-5, 1, 5, 10, 12, 16, 20, 24, 25, 29, 30, 34, 36, 40, 44, 45, 50, 53, 60, 70, 80)
out_x = [round(cmds.getAttr(c + ".translateX", time=t), 4) for t in T]
out_ry = [round(cmds.getAttr(c + ".rotateY", time=t), 4) for t in T]
out_sx = [round(cmds.getAttr(c + ".scaleX", time=t), 4) for t in T]
out_foo = [round(cmds.getAttr(c + ".foo", time=t), 4) for t in T]
