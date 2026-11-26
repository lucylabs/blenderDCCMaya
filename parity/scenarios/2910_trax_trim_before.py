"""Trax Editor > Edit > Trim Before (traxTrim 0 {}): clip1 picked, trimmed at the current time 12."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Edit/Trim Before']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (12, 6), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
for t, v in ((1, 0), (24, 5)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
ch = cmds.character(c + ".translateX", c + ".translateY", n="char1")
cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
sched = cmds.character(ch, q=True, scheduler=True)
cmds.currentTime(12)
cmds.select(cl)
try:
    mel.eval('traxTrim 0 {}')
    out_err = False
except RuntimeError:
    out_err = True
out_sched = sorted(cmds.clipSchedule(sched, q=True) or [])
out_clips = sorted(cmds.clip(q=True, allClips=True) or [])
out_x = [round(cmds.getAttr(c + ".translateX", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]
out_y = [round(cmds.getAttr(c + ".translateY", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]
out_sel = cmds.ls(sl=True)
