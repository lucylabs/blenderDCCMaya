"""playbackOptions -min 10 -max 50 -ast 0 -aet 100, currentTime 20: the queries back."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

cmds.playbackOptions(minTime=10, maxTime=50, animationStartTime=0, animationEndTime=100)
cmds.currentTime(20)
out_range = [cmds.playbackOptions(q=True, **{k: True}) for k in ("minTime", "maxTime", "animationStartTime",
                                                                  "animationEndTime")]
out_time = cmds.currentTime(q=True)
