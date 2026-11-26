"""Trax Editor > Modify > Match Clips (performMatchClip 0): the box set as clip ghost root, clip1 and clip2 picked."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Modify/Match Clips'], 'unverified': 'hangs in headless and GUI Maya when run from a script (likely a modal dialog); needs a recording driven through the UI'}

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
cmds.clipSchedule(sched, instance="clip1Source", start=30, track=1)
mel.eval('setCurrentCharacters {"char1"}')
cmds.select(c)
mel.eval('performSetOffsetObject; performSetHierarchyRoot; ')
cmds.select("clip1", "clip2")
try:
    mel.eval('performMatchClip 0')
    out_err = False
except RuntimeError:
    out_err = True
out_sched = sorted(cmds.clipSchedule(sched, q=True) or [])
out_clips = sorted(cmds.clip(q=True, allClips=True) or [])
out_x = [round(cmds.getAttr(c + ".translateX", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]
out_y = [round(cmds.getAttr(c + ".translateY", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]
out_sel = cmds.ls(sl=True)
