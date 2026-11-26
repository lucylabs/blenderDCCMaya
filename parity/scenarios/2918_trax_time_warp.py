"""Trax Editor > Create > Time Warp (performCreateClipTimeWarp 0 clipEditorPanel1ClipEditor): clip1 picked: a clip1_timeWarp curve (identity, ease in / out)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Create/Time Warp']}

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
cmds.select(cl)
mel.eval('performCreateClipTimeWarp 0 clipEditorPanel1ClipEditor')
out_sched = sorted(cmds.clipSchedule(sched, q=True) or [])
out_clips = sorted(cmds.clip(q=True, allClips=True) or [])
out_x = [round(cmds.getAttr(c + ".translateX", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]
out_y = [round(cmds.getAttr(c + ".translateY", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]
out_sel = cmds.ls(sl=True)
out_curves = sorted(cmds.ls(type="animCurve"))
out_tw = [(cmds.keyframe(n, q=True, timeChange=True), cmds.keyframe(n, q=True, valueChange=True)) for n in out_curves if "timeWarp" in n]
