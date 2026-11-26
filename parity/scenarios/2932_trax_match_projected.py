"""Trax clipMatching -mt 2 -mr 2 at 20 % / 90 %: projected translation (no Y) and rotation (yaw = twist about Y) on a tilted clip."""
PARITY = {"tol": {"out": 1e-3}, "skip": ["uvs"], "menu": ["Trax Editor/Modify/Match Clips"]}

import maya.cmds as cmds
import maya.mel as mel


def build(rx=0, rz=0):
    """box keyed 1-24 (translate, rotateY 0 -> 90; optional rotateX / rotateZ tilt), character char1 with clip1 at 1
    and its second instance clip2 at 30, the box as clip ghost root (Set Clip Ghost Root: clips absolute)."""
    cmds.playbackOptions(min=1, max=60, ast=1, aet=60)
    c = cmds.polyCube(n="box")[0]
    for a, v0, v1 in (("translateX", 0, 10), ("translateY", 1, 2), ("translateZ", 0, 5), ("rotateX", 0, rx),
                      ("rotateY", 0, 90), ("rotateZ", 0, rz)):
        cmds.setKeyframe(c, attribute=a, t=1, v=v0)
        cmds.setKeyframe(c, attribute=a, t=24, v=v1)
    ch = cmds.character(c, n="char1")
    cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
    sched = cmds.character(ch, q=True, scheduler=True)
    cmds.clipSchedule(sched, instance="clip1Source", start=30, track=1)
    mel.eval('setCurrentCharacters {"char1"}')
    cmds.select(c)
    mel.eval('performSetOffsetObject;')
    return c, ch


def samples(c):
    return {a: [round(cmds.getAttr(c + "." + a, time=t), 4) for t in (1, 12, 24, 27, 30, 35, 40, 47, 53, 58)]
            for a in ("tx", "ty", "tz", "rx", "ry", "rz")}

c, ch = build(rx=30, rz=20)
cmds.select(ch, c)
cmds.clipMatching(mt=2, mr=2, cs=("clip2", 0.2), cd=("clip1", 0.9))
out_xform = [round(x, 4) for x in cmds.getAttr("clip2.offsetXform")]
out_xform1 = [round(x, 4) for x in cmds.getAttr("clip1.offsetXform")]
out_samples = samples(c)
cmds.select(clear=True)
