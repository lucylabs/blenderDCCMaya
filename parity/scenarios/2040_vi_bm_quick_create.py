"""Visualize > Time Slider Bookmarks > Create (QuickCreateTimeSliderBookmark) over the playback range 5-15."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Visualize/Time Slider Bookmarks/Create']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("timeSliderBookmark", quiet=True)
cmds.playbackOptions(min=5, max=15)
mel.eval("QuickCreateTimeSliderBookmark")
bms = cmds.ls(type="timeSliderBookmark")
out_r = [[cmds.getAttr(n + ".timeRangeStart"), cmds.getAttr(n + ".timeRangeStop")] for n in bms]
