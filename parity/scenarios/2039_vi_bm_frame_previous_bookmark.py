"""Visualize > Time Slider Bookmarks > Frame Previous Bookmark (FramePreviousTimeSliderBookmark) from frame 50 with bookmarks 10-20 and 40-60."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Visualize/Time Slider Bookmarks/Frame Previous Bookmark']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("timeSliderBookmark", quiet=True)
cmds.playbackOptions(min=1, max=100, animationStartTime=1, animationEndTime=100)
for nm, s, e in (("bmA", 10, 20), ("bmB", 40, 60)):
    n = cmds.createNode("timeSliderBookmark", n=nm)
    cmds.setAttr(n + ".name", nm, type="string")
    cmds.setAttr(n + ".timeRangeStart", s)
    cmds.setAttr(n + ".timeRangeStop", e)
cmds.select(clear=True)
cmds.currentTime(50)
mel.eval("FramePreviousTimeSliderBookmark")
out_time = cmds.currentTime(q=True)
out_range = [cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True)]
