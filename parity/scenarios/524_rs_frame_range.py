"""Render Settings: animation on, start 10 / end 50 / by frame 2; playbackOptions stay at the scene range."""
PARITY = {"issues": [101], "tol": {}}

import maya.cmds as cmds

cmds.setAttr("defaultRenderGlobals.animation", 1)
cmds.setAttr("defaultRenderGlobals.startFrame", 10)
cmds.setAttr("defaultRenderGlobals.endFrame", 50)
cmds.setAttr("defaultRenderGlobals.byFrameStep", 2)
out_rg = [cmds.getAttr("defaultRenderGlobals." + a) for a in ("animation", "startFrame", "endFrame", "byFrameStep")]
out_pb = [cmds.playbackOptions(q=True, minTime=True), cmds.playbackOptions(q=True, maxTime=True)]
