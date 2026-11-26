"""playbackOptions defaults (-min -max -ast -aet -by) and currentTime in a new scene."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

out_min = cmds.playbackOptions(q=True, minTime=True)
out_max = cmds.playbackOptions(q=True, maxTime=True)
out_ast = cmds.playbackOptions(q=True, animationStartTime=True)
out_aet = cmds.playbackOptions(q=True, animationEndTime=True)
out_by = cmds.playbackOptions(q=True, by=True)
out_time = cmds.currentTime(q=True)
out_fps = cmds.currentUnit(q=True, time=True)
