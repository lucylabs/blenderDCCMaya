"""Visualize > Time Slider Bookmarks > Delete All Bookmarks (DeleteAllBookmarks)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Visualize/Time Slider Bookmarks/Delete All Bookmarks']}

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
mel.eval("DeleteAllBookmarks")
out_bm = sorted(cmds.ls(type="timeSliderBookmark"))
