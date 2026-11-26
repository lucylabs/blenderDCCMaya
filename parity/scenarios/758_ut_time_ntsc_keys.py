"""Keys at 1 / 24 / 48 (film), currentUnit -time ntsc: keys keep their seconds (1.25 / 30 / 60), time 24 -> 30, ranges scaled."""
PARITY = {"issues": [308], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 5), (48, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.currentTime(24)
out_set = cmds.currentUnit(time="ntsc")
out_unit = cmds.currentUnit(q=True, time=True)
out_keys = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
out_time = cmds.currentTime(q=True)
out_range = [cmds.playbackOptions(q=True, **{k: True}) for k in ("minTime", "maxTime", "animationStartTime",
                                                                  "animationEndTime")]
